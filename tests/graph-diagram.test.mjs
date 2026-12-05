// deep-learning bundles a script that draws a view of a knowledge graph as a draw.io file or as
// Mermaid text. These tests run it on three invented graphs in tests/fixtures: a codebase, a wiki
// and a Figma file. They check the structure of what it writes. They do not open draw.io, so they
// do not show how a diagram looks.
// They run a bundled Python script, so they need python3.
import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { copyFileSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const SCRIPT = fileURLToPath(new URL('../skills/deep-learning/scripts/graph_diagram.py', import.meta.url));
const fixture = name => fileURLToPath(new URL(`./fixtures/${name}`, import.meta.url));
const GRAPH = fixture('knowledge-graph.json');
const WIKI = fixture('wiki-graph.json');
const DESIGN = fixture('design-graph.json');

// Without python3 the tests are skipped on a contributor's machine. CI has to run them.
const hasPython = spawnSync('python3', ['--version']).status === 0;
const skip = !hasPython && !process.env.CI ? 'python3 is not installed' : false;

// -I ignores the environment and the user's site-packages; -B writes no __pycache__ into a skill folder.
function draw(...args) {
  const result = spawnSync('python3', ['-I', '-B', SCRIPT, ...args], { encoding: 'utf8' });
  assert.equal(result.error, undefined, 'python3 is needed to run the script the skill bundles');
  return result;
}

const mermaid = (...args) => draw(...args, '--format', 'mermaid');
// "-" prints the draw.io file instead of writing it beside the graph.
const drawio = (...args) => draw(...args, '--output', '-');

// Reads a draw.io file the way draw.io does: XML first, then each label as HTML text.
const READ_DRAWIO = `
import html, json, re, sys
import xml.etree.ElementTree as ET
root = ET.parse(sys.argv[1]).getroot()
cells = []
for cell in root.iter('mxCell'):
    geometry = cell.find('mxGeometry')
    value = cell.get('value') or ''
    box = None if geometry is None or geometry.get('width') is None else [float(geometry.get(k)) for k in ('x', 'y', 'width', 'height')]
    cells.append({
        'id': cell.get('id'), 'vertex': cell.get('vertex') == '1', 'edge': cell.get('edge') == '1',
        'source': cell.get('source'), 'target': cell.get('target'), 'style': cell.get('style') or '',
        'text': html.unescape(re.sub(r'</?b>', '', re.sub(r'<br>', '\\n', value))),
        'bold': re.findall(r'<b>(.*?)</b>', value),
        'tags': re.findall(r'<(?!br>|b>|/b>)[^>]*>', value),
        'box': box, 'points': [[float(p.get('x')), float(p.get('y'))] for p in cell.findall('.//mxPoint')],
        'along': None if geometry is None or cell.get('edge') != '1' else geometry.get('x'),
    })
print(json.dumps({'root': root.tag, 'agent': root.get('agent'), 'etag': root.get('etag'), 'pages': [d.get('name') for d in root.iter('diagram')], 'cells': cells}))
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

// A project folder with a graph in its data directory, as the plugin leaves one.
function project(graph) {
  const folder = mkdtempSync(join(tmpdir(), 'graph-project-'));
  mkdirSync(join(folder, '.ua'));
  const copy = join(folder, '.ua', 'knowledge-graph.json');
  copyFileSync(graph, copy);
  return { folder, graph: copy, diagrams: join(folder, '.ua', 'diagrams') };
}

const overlap = (a, b) => a[0] < b[0] + b[2] && b[0] < a[0] + a[2] && a[1] < b[1] + b[3] && b[1] < a[1] + a[3];
const boxesOf = file => file.cells.filter(cell => cell.vertex);
const linksOf = file => file.cells.filter(cell => cell.edge);
const named = (file, firstLine) => boxesOf(file).find(cell => cell.text.split('\n')[0] === firstLine);

function assertSound(file) {
  const ids = file.cells.map(cell => cell.id);
  assert.equal(new Set(ids).size, ids.length, 'every cell id is used once');
  for (const link of linksOf(file)) {
    assert.ok(ids.includes(link.source) && ids.includes(link.target), `${link.id} joins two cells in the file`);
  }
  const boxes = boxesOf(file);
  for (const [index, a] of boxes.entries()) {
    for (const b of boxes.slice(index + 1)) assert.ok(!overlap(a.box, b.box), `${a.id} and ${b.id} do not overlap`);
  }
  assert.deepEqual(file.cells.flatMap(cell => cell.tags), [], 'the only markup in a label is the script\'s own');
}

test('the layers view counts the links that cross between layers', { skip }, () => {
  const result = mermaid(GRAPH, '--view', 'layers');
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
  const result = mermaid(GRAPH, '--view', 'tour', '--members', '1');
  assert.equal(result.status, 0, result.stderr);
  const lines = result.stdout.split('\n');
  assert.ok(lines.includes('  n1["1. Start at the API<br/>routes.ts<br/>and 1 more"]'), result.stdout);
  assert.ok(lines.includes('  n2["2. Follow an order<br/>routes.ts<br/>and 2 more"]'));
  assert.ok(lines.includes('  n1 --> n2') && lines.includes('  n2 --> n3'));
  assert.match(result.stderr, /^1 tour entry names a node the graph does not have\.$/m);
});

test('the impact view puts what depends on a change on one side and what it depends on on the other', { skip }, () => {
  const result = mermaid(GRAPH, '--view', 'impact', '--changed', './src/domain/order.ts', 'src/new-file.ts');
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
  assert.ok(text.includes('Read the code.'));
});

test('the impact view draws no more boxes than asked and says how many it left out', { skip }, () => {
  const result = mermaid(GRAPH, '--view', 'impact', '--changed', 'src/domain/order.ts', '--max-boxes', '3');
  assert.equal(result.status, 0, result.stderr);
  assert.match(result.stderr, /^impact: 3 boxes, 2 links\.$/m);
  assert.match(result.stderr, /^Not shown: 3 more connected files or components\.$/m);
  assert.ok(result.stdout.includes('n1["src/api/routes.ts"]'), 'the file with the most links to the change is kept');
});

test('a node id selects a component that has no file', { skip }, () => {
  const result = mermaid(GRAPH, '--view', 'impact', '--node', 'table:orders');
  assert.equal(result.status, 0, result.stderr);
  assert.ok(result.stdout.includes('["orders<br/>table"]'));
  assert.ok(result.stdout.includes('|"reads_from, writes_to"|'), result.stdout);
});

test('text from the graph cannot end a Mermaid label or start markup', { skip }, () => {
  const result = mermaid(GRAPH, '--view', 'impact', '--changed', 'src/domain/order.ts');
  assert.ok(result.stdout.includes('Payments #60;gateway#62; #38; #34;co#34;<br/>service'), result.stdout);
  assert.ok(!result.stdout.includes('<gateway>') && !result.stdout.includes('"co"'));
});

test('a draw.io file has one cell per box and link, joined to boxes that exist', { skip }, () => {
  const result = drawio(GRAPH, '--view', 'impact', '--changed', 'src/domain/order.ts');
  assert.equal(result.status, 0, result.stderr);
  const file = readDrawio(result.stdout);
  assert.equal(file.root, 'mxfile');
  assert.deepEqual(file.pages, ['Impact of the selection']);
  assertSound(file);
  const boxes = boxesOf(file);
  const links = linksOf(file);
  assert.equal(boxes.filter(cell => /^n\d+$/.test(cell.id)).length, 6);
  assert.equal(boxes.filter(cell => /^h\d+$/.test(cell.id)).length, 3, 'one heading for each column');
  assert.equal(links.length, 5);
  const selected = named(file, 'src/domain/order.ts');
  assert.match(selected.style, /strokeWidth=3/);
  const loose = links.find(link => link.text === 'related');
  assert.match(loose.style, /dashed=1/);
  assert.match(loose.style, /endArrow=none/);
  // Labels are HTML in draw.io. Graph text has to arrive as text, with no tag of its own.
  const payments = boxes.find(cell => cell.text.startsWith('Payments'));
  assert.equal(payments.text, 'Payments <gateway> & "co"\nservice');
  assert.deepEqual(payments.bold, ['Payments &lt;gateway&gt; &amp; &quot;co&quot;'], 'the name is bold and still escaped');
});

test('a draw.io impact view uses straight lines with each label beside its own box', { skip }, () => {
  const file = readDrawio(drawio(GRAPH, '--view', 'impact', '--changed', 'src/domain/order.ts').stdout);
  const selected = named(file, 'src/domain/order.ts').id;
  for (const link of linksOf(file)) {
    assert.doesNotMatch(link.style, /edgeStyle=/, 'a line between columns has no elbows to share with another line');
    assert.equal(link.along, link.source === selected ? '0.5' : '-0.5', 'the label sits toward the box that is not the selection');
    assert.match(link.style, /labelBackgroundColor=#FFFFFF/);
  }
});

test('two boxes joined more than once get a line and a label for each link', { skip }, () => {
  // Two wiki articles that link to each other: one link each way between the same two boxes.
  const file = readDrawio(drawio(WIKI, '--view', 'impact', '--changed', 'runbooks/incident-response.md').stdout);
  assertSound(file);
  const [selected, other] = [named(file, 'Incident response').id, named(file, 'On-call rota').id];
  const there = linksOf(file).find(link => link.source === other && link.target === selected);
  const back = linksOf(file).find(link => link.source === selected && link.target === other);
  assert.equal(there.text, 'contradicts, related');
  assert.equal(back.text, 'related');
  const height = link => [/exitY=([\d.]+);/.exec(link.style)[1], /entryY=([\d.]+);/.exec(link.style)[1]];
  assert.deepEqual(new Set([...height(there), ...height(back)]), new Set(['0.25', '0.75']), 'one line runs above the other');
  assert.deepEqual(height(there)[0], height(there)[1], 'each line is level');
  assert.notEqual(height(there)[0], height(back)[0]);
  // A pair joined once is left to find its own way between the boxes.
  const single = linksOf(file).find(link => link.target === named(file, 'Runbooks').id);
  assert.doesNotMatch(single.style, /exitY=/);
});

test('selected boxes that link to each other are joined inside their column', { skip }, () => {
  const file = readDrawio(drawio(WIKI, '--view', 'impact', '--changed',
    'runbooks/incident-response.md', 'runbooks/on-call.md', 'concepts/severity-levels.md').stdout);
  assertSound(file);
  const box = name => named(file, name);
  const [first, second, third] = [box('Incident response'), box('On-call rota'), box('Severity levels')];
  assert.ok(first.box[0] === second.box[0] && second.box[0] === third.box[0], 'the three are one column');
  assert.ok(second.box[1] - (first.box[1] + first.box[3]) >= 60, 'with room for a label between them');
  const link = (from, to) => linksOf(file).find(cell => cell.source === from.id && cell.target === to.id);

  // Next to each other: straight down from one and straight up from the other, side by side.
  const down = link(first, second);
  const up = link(second, first);
  assert.match(down.style, /exitX=0\.25;exitY=1;.*entryX=0\.25;entryY=0;/);
  assert.match(up.style, /exitX=0\.75;exitY=0;.*entryX=0\.75;entryY=1;/);
  assert.equal(down.points.length + up.points.length, 0);

  // One box apart: round the box between, on the left, with the label beside the box it starts from.
  const round = link(first, third);
  assert.equal(round.points.length, 2);
  for (const [x] of round.points) assert.ok(x < first.box[0], 'the lane is to the left of the column');
  assert.match(round.style, /exitX=0;exitY=0\.75;.*entryX=0;entryY=0\.75;/, 'it keeps below the middle, where lines from the next column arrive');
  assert.equal(round.along, '-0.4');

  // Links to the other columns are still straight.
  for (const cell of linksOf(file).filter(cell => ![first.id, second.id, third.id].includes(cell.source) || ![first.id, second.id, third.id].includes(cell.target))) {
    assert.doesNotMatch(cell.style, /edgeStyle=/);
  }
});

test('a draw.io link that skips a layer runs outside the stack, on a line of its own', { skip }, () => {
  const file = readDrawio(drawio(GRAPH, '--view', 'layers').stdout);
  assertSound(file);
  const boxes = boxesOf(file).filter(cell => /^n\d+$/.test(cell.id));
  const right = Math.max(...boxes.map(cell => cell.box[0] + cell.box[2]));
  const skipping = linksOf(file).filter(cell => cell.source === 'n1' && cell.target === 'n3');
  assert.equal(skipping.length, 1);
  assert.equal(skipping[0].points.length, 2, 'it has two waypoints');
  for (const [x] of skipping[0].points) assert.ok(x > right, 'each waypoint is to the right of every box');
  const [from, to] = [boxes.find(cell => cell.id === 'n1'), boxes.find(cell => cell.id === 'n3')];
  assert.equal(skipping[0].points[0][1], from.box[1] + from.box[3] / 2, 'it leaves level with the middle of the first box');
  assert.equal(skipping[0].points[1][1], to.box[1] + to.box[3] / 2, 'and arrives level with the middle of the last');
  const stacked = boxes.map(cell => cell.box[1]);
  assert.deepEqual(stacked, [...stacked].sort((a, b) => a - b), 'layers are stacked in the order the graph lists them');

  // The wiki graph has three links that skip a layer. No two leave or arrive at the same point.
  const wiki = readDrawio(drawio(WIKI, '--view', 'layers').stdout);
  assertSound(wiki);
  const lanes = linksOf(wiki).filter(link => link.points.length === 2);
  assert.equal(lanes.length, 3);
  const ends = lanes.flatMap(link => link.points.map(([, y]) => y));
  assert.equal(new Set(ends).size, ends.length);
  assert.equal(new Set(lanes.map(link => link.points[0][0])).size, 3, 'each has its own lane');
});

test('the same graph gives the same diagram every time', { skip }, () => {
  for (const run of [mermaid, drawio]) {
    const first = run(GRAPH, '--view', 'layers').stdout;
    assert.equal(run(GRAPH, '--view', 'layers').stdout, first);
    assert.ok(first.length > 0);
  }
});

test('by default it writes a draw.io file beside the graph and prints the path', { skip }, () => {
  const { folder, graph, diagrams } = project(GRAPH);
  try {
    const result = draw(graph, '--view', 'layers');
    assert.equal(result.status, 0, result.stderr);
    const file = join(diagrams, 'layers.drawio');
    assert.equal(result.stdout, `${file}\n`);
    const written = readDrawio(readFileSync(file, 'utf8'));
    assert.equal(written.root, 'mxfile');
    assert.equal(written.agent, 'graph_diagram.py');
    assert.match(written.etag, /^[0-9a-f]{24}$/);
    assert.deepEqual(written.pages, ['Architectural layers']);

    const tour = draw(graph, '--view', 'tour');
    assert.equal(tour.stdout, `${join(diagrams, 'tour.drawio')}\n`);

    // Mermaid is printed and writes nothing.
    const text = mermaid(graph, '--view', 'impact', '--node', 'table:orders');
    assert.match(text.stdout, /^flowchart LR\n/);
    assert.ok(!existsSync(join(diagrams, 'impact.drawio')));
  } finally {
    rmSync(folder, { recursive: true, force: true });
  }
});

test('it replaces a diagram it wrote, and never one that somebody changed', { skip }, () => {
  const { folder, graph, diagrams } = project(GRAPH);
  try {
    const file = join(diagrams, 'layers.drawio');
    assert.equal(draw(graph, '--view', 'layers').status, 0);
    const original = readFileSync(file, 'utf8');

    // Untouched: a second run may replace it, here with a view that lists fewer names.
    const again = draw(graph, '--view', 'layers', '--members', '1');
    assert.equal(again.status, 0, again.stderr);
    assert.notEqual(readFileSync(file, 'utf8'), original);

    // Edited by hand.
    const edited = readFileSync(file, 'utf8').replace('Domain', 'Domain (reviewed)');
    writeFileSync(file, edited);
    const refused = draw(graph, '--view', 'layers');
    assert.equal(refused.status, 2);
    assert.match(refused.stderr, /exists and is not a diagram this script wrote and nobody has changed/);
    assert.equal(refused.stdout, '');
    assert.equal(readFileSync(file, 'utf8'), edited);

    // Saved from draw.io, which puts its own name in the agent attribute.
    writeFileSync(file, original.replace('agent="graph_diagram.py"', 'agent="Mozilla/5.0 draw.io"'));
    assert.equal(draw(graph, '--view', 'layers').status, 2);

    // A file that declares an entity is never treated as the script's own.
    writeFileSync(file, original.replace('<mxfile', '<!DOCTYPE mxfile [<!ENTITY a "b">]>\n<mxfile'));
    assert.equal(draw(graph, '--view', 'layers').status, 2);

    // Anything else in the way, and a link to somewhere else.
    writeFileSync(file, 'notes the user keeps here');
    assert.equal(draw(graph, '--view', 'layers').status, 2);
    assert.equal(readFileSync(file, 'utf8'), 'notes the user keeps here');
    const elsewhere = join(folder, 'elsewhere.txt');
    writeFileSync(elsewhere, 'not a diagram');
    symlinkSync(elsewhere, join(diagrams, 'tour.drawio'));
    assert.equal(draw(graph, '--view', 'tour').status, 2);
    assert.equal(readFileSync(elsewhere, 'utf8'), 'not a diagram');

    // --force is the user's say-so.
    const forced = draw(graph, '--view', 'layers', '--force');
    assert.equal(forced.status, 0, forced.stderr);
    assert.match(readFileSync(file, 'utf8'), /^<\?xml/);
  } finally {
    rmSync(folder, { recursive: true, force: true });
  }
});

test('--output names another place, for either format', { skip }, () => {
  const folder = mkdtempSync(join(tmpdir(), 'graph-diagram-'));
  try {
    const file = join(folder, 'structure.drawio');
    const first = draw(GRAPH, '--view', 'layers', '--output', file);
    assert.equal(first.status, 0, first.stderr);
    assert.equal(first.stdout, `${file}\n`);
    assert.match(readFileSync(file, 'utf8'), /^<\?xml/);
    assert.ok(!existsSync(fixture('diagrams')), 'nothing is written beside the graph when another place is named');

    const text = join(folder, 'structure.mmd');
    assert.equal(mermaid(GRAPH, '--view', 'layers', '--output', text).status, 0);
    assert.match(readFileSync(text, 'utf8'), /^flowchart TB\n/);
    // A Mermaid file carries no mark of who wrote it, so it is never replaced without --force.
    assert.equal(mermaid(GRAPH, '--view', 'layers', '--output', text).status, 2);
    assert.equal(mermaid(GRAPH, '--view', 'layers', '--output', text, '--force').status, 0);

    assert.equal(draw(GRAPH, '--view', 'layers', '--output', join(folder, 'no-such-folder', 'x.drawio')).status, 2);
  } finally {
    rmSync(folder, { recursive: true, force: true });
  }
});

test('it stops with a reason when there is nothing to draw or the input is not a graph', { skip }, () => {
  const folder = mkdtempSync(join(tmpdir(), 'graph-diagram-'));
  try {
    const nothingSelected = mermaid(GRAPH, '--view', 'impact', '--changed', 'src/not-in-the-graph.ts');
    assert.equal(nothingSelected.status, 3);
    assert.match(nothingSelected.stderr, /nothing selected is in the graph: src\/not-in-the-graph\.ts/);
    assert.equal(nothingSelected.stdout, '');

    assert.equal(mermaid(GRAPH, '--view', 'impact').status, 2, 'impact needs a selection');
    assert.equal(mermaid(GRAPH, '--view', 'layers', '--changed', 'src/domain/order.ts').status, 2);

    const notAGraph = join(folder, 'package.json');
    writeFileSync(notAGraph, '{"name": "x"}');
    const wrong = draw(notAGraph, '--view', 'layers');
    assert.equal(wrong.status, 2);
    assert.match(wrong.stderr, /is not a knowledge graph/);
    assert.ok(!existsSync(join(folder, 'diagrams')), 'no folder is made for a file that is not a graph');

    const bare = join(folder, 'bare.json');
    writeFileSync(bare, '{"nodes": [], "edges": []}');
    assert.equal(draw(bare, '--view', 'layers').status, 3);
    assert.equal(draw(bare, '--view', 'tour').status, 3);
    assert.ok(!existsSync(join(folder, 'diagrams')), 'no folder is made when there is nothing to draw');
    assert.equal(draw(join(folder, 'missing.json'), '--view', 'layers').status, 2);
  } finally {
    rmSync(folder, { recursive: true, force: true });
  }
});

test('a wiki graph is drawn in a wiki\'s terms', { skip }, () => {
  const impact = mermaid(WIKI, '--view', 'impact', '--changed', 'runbooks/incident-response.md');
  assert.equal(impact.status, 0, impact.stderr);
  const text = impact.stdout;
  const group = heading => text.split(`["${heading}"]\n`)[1].split('  end')[0];
  // An article is known by its title, so the title is drawn above the path.
  assert.match(group('Links to the selection'), /n1\["On-call rota<br\/>runbooks\/on-call\.md"\]\n\s+n2\["Writing postmortems<br\/>practices\/postmortems\.md"\]/);
  assert.match(group('Selection'), /n3\["Incident response<br\/>runbooks\/incident-response\.md"\]/);
  assert.match(group('The selection links to'), /n4\["Runbooks<br\/>topic"\]\n\s+n5\["Severity levels<br\/>concepts\/severity-levels\.md"\]/);
  assert.ok(text.includes('  n1 -->|"contradicts, related"| n3'), 'both kinds of link from one article are named on one line');

  // A link with no recorded direction is dashed, and the note sends the reader to the articles.
  const loose = mermaid(WIKI, '--view', 'impact', '--node', 'article:blameless-culture');
  assert.ok(loose.stdout.includes('-.-|"similar_to"|'), loose.stdout);
  assert.ok(loose.stdout.includes('Read the articles.'));
  assert.match(mermaid(WIKI, '--view', 'impact', '--node', 'article:incident-response', '--max-boxes', '2').stderr, /^Not shown: 3 more connected articles or entries\.$/m);

  // A topic has the name of its category, so it is counted in the layer but not listed again.
  const layers = mermaid(WIKI, '--view', 'layers');
  assert.ok(layers.stdout.includes('n1["Runbooks<br/>4 nodes<br/>Incident response<br/>On-call rota<br/>A sev2 pages the primary only"]'), layers.stdout);
  assert.deepEqual(readDrawio(drawio(WIKI, '--view', 'layers').stdout).pages, ['Wiki categories']);
  assert.ok(mermaid(WIKI, '--view', 'tour').stdout.includes('n1["1. Runbooks<br/>Incident response<br/>On-call rota"]'));
});

test('a design graph is drawn in a design file\'s terms', { skip }, () => {
  // An instance is drawn as the screen that contains it, so a component shows the screens that use it.
  const component = mermaid(DESIGN, '--view', 'impact', '--node', 'component:2:2');
  assert.equal(component.status, 0, component.stderr);
  const text = component.stdout;
  const group = heading => text.split(`["${heading}"]\n`)[1].split('  end')[0];
  assert.match(group('Uses the selection'), /n1\["Cart<br\/>screen"\]\n\s+n2\["Payment<br\/>screen"\]/);
  assert.match(group('Selection'), /n3\["Kind=Primary<br\/>component"\]/);
  assert.match(group('The selection uses'), /n4\["Brand\/Primary<br\/>token"\]\n\s+n5\["Button<br\/>componentSet"\]/);
  assert.ok(text.includes('  n1 -->|"instance_of"| n3') && text.includes('  n2 -->|"instance_of"| n3'));
  assert.ok(text.includes('  n3 -->|"variant_of"| n5'));
  assert.ok(!text.includes('instance"]'), 'no instance has a box of its own');

  // Selecting an instance selects its screen.
  const instance = mermaid(DESIGN, '--view', 'impact', '--node', 'instance:3:4');
  assert.match(instance.stdout, /subgraph g2\["Selection"\]\n\s+n\d+\["Payment<br\/>screen"\]/);

  // What uses a token.
  const token = mermaid(DESIGN, '--view', 'impact', '--node', 'token:type:body');
  assert.match(token.stdout, /n1\["Cart<br\/>screen"\]\n\s+n2\["Price row<br\/>component"\]/);
  assert.match(mermaid(DESIGN, '--view', 'impact', '--node', 'component:2:2', '--max-boxes', '2').stderr, /^Not shown: 3 more connected screens, components or tokens\.$/m);

  // Instances repeat their component's name and a page repeats its layer's, so neither is listed.
  const layers = mermaid(DESIGN, '--view', 'layers');
  assert.ok(layers.stdout.includes('n1["Checkout<br/>8 nodes<br/>Payment<br/>Cart"]'), layers.stdout);
  assert.ok(layers.stdout.includes('n2["Components<br/>1 node"]'));
  assert.ok(layers.stdout.includes('  n1 -->|"7 links"| n3'), 'instances and screens on a page link to the design system');
  const file = readDrawio(drawio(DESIGN, '--view', 'layers').stdout);
  assertSound(file);
  assert.deepEqual(file.pages, ['Figma pages and design system']);
});
