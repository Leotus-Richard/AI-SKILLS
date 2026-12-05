// understand-anything bundles a script that draws a view of a knowledge graph as Mermaid text or
// as a draw.io file. These tests run it on an invented graph (tests/fixtures/knowledge-graph.json).
// They check the structure of what it writes. They do not open draw.io, so they do not show how a
// diagram looks.
// They run a bundled Python script, so they need python3.
import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const SCRIPT = fileURLToPath(new URL('../skills/understand-anything/scripts/graph_diagram.py', import.meta.url));
const GRAPH = fileURLToPath(new URL('./fixtures/knowledge-graph.json', import.meta.url));

// Without python3 the tests are skipped on a contributor's machine. CI has to run them.
const hasPython = spawnSync('python3', ['--version']).status === 0;
const skip = !hasPython && !process.env.CI ? 'python3 is not installed' : false;

// -I ignores the environment and the user's site-packages; -B writes no __pycache__ into a skill folder.
function draw(...args) {
  const result = spawnSync('python3', ['-I', '-B', SCRIPT, ...args], { encoding: 'utf8' });
  assert.equal(result.error, undefined, 'python3 is needed to run the script the skill bundles');
  return result;
}

// Reads a draw.io file the way draw.io does: XML first, then each label as HTML text.
const READ_DRAWIO = `
import html, json, re, sys
import xml.etree.ElementTree as ET
root = ET.parse(sys.argv[1]).getroot()
cells = []
for cell in root.iter('mxCell'):
    geometry = cell.find('mxGeometry')
    box = None if geometry is None or geometry.get('x') is None else [float(geometry.get(k)) for k in ('x', 'y', 'width', 'height')]
    cells.append({
        'id': cell.get('id'), 'vertex': cell.get('vertex') == '1', 'edge': cell.get('edge') == '1',
        'source': cell.get('source'), 'target': cell.get('target'), 'style': cell.get('style') or '',
        'text': html.unescape(re.sub(r'<br>', '\\n', cell.get('value') or '')), 'tags': re.findall(r'<(?!br>)[^>]*>', cell.get('value') or ''),
        'box': box, 'points': [[float(p.get('x')), float(p.get('y'))] for p in cell.findall('.//mxPoint')],
    })
print(json.dumps({'root': root.tag, 'pages': [d.get('name') for d in root.iter('diagram')], 'cells': cells}))
`;

function readDrawio(xml) {
  const folder = mkdtempSync(join(tmpdir(), 'graph-diagram-'));
  try {
    const file = join(folder, 'view.drawio');
    writeFileSync(file, xml);
    const result = spawnSync('python3', ['-I', '-B', '-c', READ_DRAWIO, file], { encoding: 'utf8' });
    assert.equal(result.status, 0, result.stderr);
    return JSON.parse(result.stdout);
  } finally {
    rmSync(folder, { recursive: true, force: true });
  }
}

const overlap = (a, b) => a[0] < b[0] + b[2] && b[0] < a[0] + a[2] && a[1] < b[1] + b[3] && b[1] < a[1] + a[3];

test('the layers view counts the links that cross between layers', { skip }, () => {
  const result = draw(GRAPH, '--view', 'layers');
  assert.equal(result.status, 0, result.stderr);
  const lines = result.stdout.split('\n');
  assert.equal(lines[0], 'flowchart TB');
  assert.ok(lines.includes('  n1["API<br/>3 nodes<br/>routes.ts<br/>createOrder<br/>auth.ts"]'), result.stdout);
  assert.ok(lines.includes('  n1 -->|"2 links"| n2'), 'two forward edges run from the API layer to the Domain layer');
  assert.ok(lines.includes('  n1 -->|"1 link"| n3'));
  assert.ok(lines.includes('  n2 -.-|"1 link"| n3'), 'an edge not recorded as forward is drawn without an arrow');
  assert.match(result.stderr, /^layers: 3 boxes, 4 links\.$/m);
  assert.match(result.stderr, /^2 nodes in no layer: not drawn\.$/m);
});

test('the tour view follows the order field, not the order in the file', { skip }, () => {
  const result = draw(GRAPH, '--view', 'tour', '--members', '1');
  assert.equal(result.status, 0, result.stderr);
  const lines = result.stdout.split('\n');
  assert.ok(lines.includes('  n1["1. Start at the API<br/>routes.ts<br/>and 1 more"]'), result.stdout);
  assert.ok(lines.includes('  n2["2. Follow an order<br/>routes.ts<br/>and 2 more"]'));
  assert.ok(lines.includes('  n1 --> n2') && lines.includes('  n2 --> n3'));
  assert.match(result.stderr, /^1 tour entry names a node the graph does not have\.$/m);
});

test('the impact view puts what depends on a change on one side and what it depends on on the other', { skip }, () => {
  const result = draw(GRAPH, '--view', 'impact', '--changed', './src/domain/order.ts', 'src/new-file.ts');
  assert.equal(result.status, 0, result.stderr);
  const text = result.stdout;
  const group = heading => text.split(`["${heading}"]\n`)[1].split('  end')[0];
  // A function and its file are one box, so two edges from routes.ts become one link with both types.
  assert.match(group('Depends on the selection'), /n1\["src\/api\/routes\.ts"\]\n\s+n2\["src\/domain\/events\.ts"\]/);
  assert.match(group('Selection'), /n3\["src\/domain\/order\.ts"\]/);
  assert.match(group('The selection depends on'), /service"\]\n\s+n5\["src\/data\/order-repo\.ts"\]\n\s+n6\["src\/domain\/pricing\.ts"\]/);
  assert.ok(text.includes('  n1 -->|"calls, imports"| n3'), text);
  assert.ok(text.includes('  n2 -.-|"related"| n3'), 'a bidirectional edge has no arrow');
  assert.ok(text.includes('  class n3 selected'));
  for (const note of ['Layers touched: Domain.', 'Not in the graph: src/new-file.ts.', 'Direct links only. This is a lower bound.']) {
    assert.ok(text.includes(`["${note}"]`), note);
    assert.ok(result.stderr.includes(note), `${note} is also reported to the caller`);
  }
});

test('the impact view draws no more boxes than asked and says how many it left out', { skip }, () => {
  const result = draw(GRAPH, '--view', 'impact', '--changed', 'src/domain/order.ts', '--max-boxes', '3');
  assert.equal(result.status, 0, result.stderr);
  assert.match(result.stderr, /^impact: 3 boxes, 2 links\.$/m);
  assert.match(result.stderr, /^Not shown: 3 more connected files or components\.$/m);
  assert.ok(result.stdout.includes('n1["src/api/routes.ts"]'), 'the file with the most links to the change is kept');
});

test('a node id selects a component that has no file', { skip }, () => {
  const result = draw(GRAPH, '--view', 'impact', '--node', 'table:orders');
  assert.equal(result.status, 0, result.stderr);
  assert.ok(result.stdout.includes('["orders<br/>table"]'));
  assert.ok(result.stdout.includes('|"reads_from, writes_to"|'), result.stdout);
});

test('text from the graph cannot end a Mermaid label or start markup', { skip }, () => {
  const result = draw(GRAPH, '--view', 'impact', '--changed', 'src/domain/order.ts');
  assert.ok(result.stdout.includes('Payments #60;gateway#62; #38; #34;co#34;<br/>service'), result.stdout);
  assert.ok(!result.stdout.includes('<gateway>') && !result.stdout.includes('"co"'));
});

test('a draw.io file has one cell per box and link, joined to boxes that exist', { skip }, () => {
  const result = draw(GRAPH, '--view', 'impact', '--changed', 'src/domain/order.ts', '--format', 'drawio');
  assert.equal(result.status, 0, result.stderr);
  const file = readDrawio(result.stdout);
  assert.equal(file.root, 'mxfile');
  assert.deepEqual(file.pages, ['Impact of the selection']);
  const ids = file.cells.map(cell => cell.id);
  assert.equal(new Set(ids).size, ids.length, 'every cell id is used once');
  const boxes = file.cells.filter(cell => cell.vertex);
  const links = file.cells.filter(cell => cell.edge);
  assert.equal(boxes.filter(cell => /^n\d+$/.test(cell.id)).length, 6);
  assert.equal(boxes.filter(cell => /^h\d+$/.test(cell.id)).length, 3, 'one heading for each column');
  assert.equal(links.length, 5);
  for (const link of links) {
    assert.ok(ids.includes(link.source) && ids.includes(link.target), `${link.id} joins two cells in the file`);
  }
  for (const [index, a] of boxes.entries()) {
    for (const b of boxes.slice(index + 1)) assert.ok(!overlap(a.box, b.box), `${a.id} and ${b.id} do not overlap`);
  }
  const selected = boxes.find(cell => cell.text === 'src/domain/order.ts');
  assert.match(selected.style, /strokeWidth=3/);
  const loose = links.find(link => link.text === 'related');
  assert.match(loose.style, /dashed=1/);
  assert.match(loose.style, /endArrow=none/);
  // Labels are HTML in draw.io. Graph text has to arrive as text, with no tag of its own.
  const payments = boxes.find(cell => cell.text.startsWith('Payments'));
  assert.equal(payments.text, 'Payments <gateway> & "co"\nservice');
  assert.deepEqual(file.cells.flatMap(cell => cell.tags), []);
});

test('a draw.io link that skips a layer runs outside the stack of boxes', { skip }, () => {
  const file = readDrawio(draw(GRAPH, '--view', 'layers', '--format', 'drawio').stdout);
  const boxes = file.cells.filter(cell => /^n\d+$/.test(cell.id));
  const right = Math.max(...boxes.map(cell => cell.box[0] + cell.box[2]));
  const skipping = file.cells.filter(cell => cell.edge && cell.source === 'n1' && cell.target === 'n3');
  assert.equal(skipping.length, 1);
  assert.equal(skipping[0].points.length, 2, 'it has two waypoints');
  for (const [x] of skipping[0].points) assert.ok(x > right, 'each waypoint is to the right of every box');
  const [from, to] = [boxes.find(cell => cell.id === 'n1'), boxes.find(cell => cell.id === 'n3')];
  assert.equal(skipping[0].points[0][1], from.box[1] + from.box[3] / 2, 'it leaves level with the middle of the first box');
  assert.equal(skipping[0].points[1][1], to.box[1] + to.box[3] / 2, 'and arrives level with the middle of the last');
  const stacked = boxes.map(cell => cell.box[1]);
  assert.deepEqual(stacked, [...stacked].sort((a, b) => a - b), 'layers are stacked in the order the graph lists them');
});

test('the same graph gives the same diagram every time', { skip }, () => {
  for (const format of ['mermaid', 'drawio']) {
    const first = draw(GRAPH, '--view', 'layers', '--format', format).stdout;
    assert.equal(draw(GRAPH, '--view', 'layers', '--format', format).stdout, first);
    assert.ok(first.length > 0);
  }
});

test('it writes a file only when asked and does not replace one unless told to', { skip }, () => {
  const folder = mkdtempSync(join(tmpdir(), 'graph-diagram-'));
  try {
    const file = join(folder, 'layers.drawio');
    const first = draw(GRAPH, '--view', 'layers', '--format', 'drawio', '--output', file);
    assert.equal(first.status, 0, first.stderr);
    assert.equal(first.stdout, '', 'nothing is printed when a file is written');
    assert.ok(existsSync(file));
    writeFileSync(file, 'the user edited this');
    const second = draw(GRAPH, '--view', 'layers', '--format', 'drawio', '--output', file);
    assert.equal(second.status, 2);
    assert.match(second.stderr, /exists\. Choose another name, or pass --force/);
    assert.equal(readFileSync(file, 'utf8'), 'the user edited this');
    assert.equal(draw(GRAPH, '--view', 'layers', '--format', 'drawio', '--output', file, '--force').status, 0);
    assert.match(readFileSync(file, 'utf8'), /^<\?xml/);
  } finally {
    rmSync(folder, { recursive: true, force: true });
  }
});

test('it stops with a reason when there is nothing to draw or the input is not a graph', { skip }, () => {
  const folder = mkdtempSync(join(tmpdir(), 'graph-diagram-'));
  try {
    const nothingSelected = draw(GRAPH, '--view', 'impact', '--changed', 'src/not-in-the-graph.ts');
    assert.equal(nothingSelected.status, 3);
    assert.match(nothingSelected.stderr, /nothing selected is in the graph: src\/not-in-the-graph\.ts/);
    assert.equal(nothingSelected.stdout, '');

    assert.equal(draw(GRAPH, '--view', 'impact').status, 2, 'impact needs a selection');
    assert.equal(draw(GRAPH, '--view', 'layers', '--changed', 'src/domain/order.ts').status, 2);

    const notAGraph = join(folder, 'package.json');
    writeFileSync(notAGraph, '{"name": "x"}');
    const wrong = draw(notAGraph, '--view', 'layers');
    assert.equal(wrong.status, 2);
    assert.match(wrong.stderr, /is not a knowledge graph/);

    const bare = join(folder, 'bare.json');
    writeFileSync(bare, '{"nodes": [], "edges": []}');
    assert.equal(draw(bare, '--view', 'layers').status, 3);
    assert.equal(draw(bare, '--view', 'tour').status, 3);
    assert.equal(draw(join(folder, 'missing.json'), '--view', 'layers').status, 2);
  } finally {
    rmSync(folder, { recursive: true, force: true });
  }
});
