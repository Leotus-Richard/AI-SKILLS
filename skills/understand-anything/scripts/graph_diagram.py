#!/usr/bin/env python3
"""Draw a small view of an Understand-Anything knowledge graph as Mermaid text or a draw.io file.

Views:
  layers  one box per architectural layer, with the links that cross between layers
  tour    the guided tour as a chain of steps
  impact  the files a change touches, what depends on them and what they depend on

Standard library only. It reads one graph file, opens no network connection and runs no other
program. It writes a file only when --output names one, and does not replace an existing file
unless --force is given. Names and titles in a graph are data: they are escaped before they
reach either format.

Exit status: 0 drawn, 2 wrong arguments or an unreadable graph, 3 nothing to draw.
"""
from __future__ import annotations

import argparse
import html
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter

EXIT_USAGE = 2
EXIT_NOTHING = 3
LINE_LIMIT = 56


class Stop(Exception):
    def __init__(self, code: int, message: str):
        super().__init__(message)
        self.code = code


class Box:
    def __init__(self, key, lines, kind='box', group=None):
        self.key = key
        self.lines = lines
        self.kind = kind  # box, selected
        self.group = group


class Link:
    def __init__(self, source, target, label='', directed=True):
        self.source = source
        self.target = target
        self.label = label
        self.directed = directed


class Diagram:
    def __init__(self, title, flow):
        self.title = title
        self.flow = flow  # TB: a stack of boxes. LR: columns, one per group.
        self.boxes = []
        self.links = []
        self.groups = []  # (group id, heading), left to right
        self.notes = []


# Reading the graph


def clean(value) -> str:
    """One line of text from a graph value. Control characters and line breaks become spaces."""
    if not isinstance(value, (str, int, float)) or isinstance(value, bool):
        return ''
    return ' '.join(''.join(ch if ch.isprintable() else ' ' for ch in str(value)).split())


def shorten(text: str, limit: int = LINE_LIMIT) -> str:
    """Keep the end of a long path or name, which is the part that tells files apart."""
    if len(text) <= limit:
        return text
    return '…' + text[-(limit - 1):]


def plural(count: int, word: str) -> str:
    return f'{count} {word}' if count == 1 else f'{count} {word}s'


def load_graph(path: str):
    try:
        with open(path, encoding='utf-8') as handle:
            data = json.load(handle)
    except OSError as error:
        raise Stop(EXIT_USAGE, f'cannot read {path}: {error.strerror}')
    except (ValueError, RecursionError) as error:
        raise Stop(EXIT_USAGE, f'{path} is not valid JSON: {error}')
    if not isinstance(data, dict) or not isinstance(data.get('nodes'), list) or not isinstance(data.get('edges'), list):
        raise Stop(EXIT_USAGE, f'{path} is not a knowledge graph: it needs "nodes" and "edges" lists')
    nodes = {}
    for node in data['nodes']:
        if isinstance(node, dict) and isinstance(node.get('id'), str) and node['id'] not in nodes:
            nodes[node['id']] = node
    edges = [
        edge for edge in data['edges']
        if isinstance(edge, dict) and edge.get('source') in nodes and edge.get('target') in nodes
        and isinstance(edge.get('source'), str) and isinstance(edge.get('target'), str)
    ]
    return data, nodes, edges


def node_name(node) -> str:
    return clean(node.get('name')) or clean(node.get('id'))


def is_forward(edge) -> bool:
    """Only an edge recorded as forward says which end depends on which."""
    return edge.get('direction', 'forward') == 'forward'


def layer_index(data, nodes):
    layers = [layer for layer in (data.get('layers') or []) if isinstance(layer, dict)]
    index_of = {}
    members = []
    for index, layer in enumerate(layers):
        ids = [i for i in (layer.get('nodeIds') or []) if isinstance(i, str) and i in nodes]
        members.append(ids)
        for node_id in ids:
            index_of.setdefault(node_id, index)
    return layers, members, index_of


# The three views


def layers_view(data, nodes, edges, members_shown: int) -> Diagram:
    layers, members, index_of = layer_index(data, nodes)
    if not layers:
        raise Stop(EXIT_NOTHING, 'the graph has no layers to draw')
    degree = Counter()
    for edge in edges:
        degree[edge['source']] += 1
        degree[edge['target']] += 1
    diagram = Diagram('Architectural layers', 'TB')
    for index, layer in enumerate(layers):
        lines = [shorten(clean(layer.get('name')) or f'Layer {index + 1}'), plural(len(members[index]), 'node')]
        ranked = sorted(members[index], key=lambda node_id: (-degree[node_id], node_name(nodes[node_id]), node_id))
        lines += [shorten(node_name(nodes[node_id])) for node_id in ranked[:members_shown]]
        if members_shown and len(ranked) > members_shown:
            lines.append(f'and {len(ranked) - members_shown} more')
        diagram.boxes.append(Box(index, lines))
    directed, undirected = Counter(), Counter()
    for edge in edges:
        source, target = index_of.get(edge['source']), index_of.get(edge['target'])
        if source is None or target is None or source == target:
            continue
        if is_forward(edge):
            directed[(source, target)] += 1
        else:
            undirected[(min(source, target), max(source, target))] += 1
    for (source, target), count in sorted(directed.items()):
        diagram.links.append(Link(source, target, plural(count, 'link')))
    for (source, target), count in sorted(undirected.items()):
        diagram.links.append(Link(source, target, plural(count, 'link'), directed=False))
    outside = sum(1 for node_id in nodes if node_id not in index_of)
    if outside:
        diagram.notes.append(f'{plural(outside, "node")} in no layer: not drawn.')
    return diagram


def tour_view(data, nodes, members_shown: int) -> Diagram:
    steps = [step for step in (data.get('tour') or []) if isinstance(step, dict)]
    if not steps:
        raise Stop(EXIT_NOTHING, 'the graph has no tour to draw')

    def position(item):
        index, step = item
        order = step.get('order')
        return (order if isinstance(order, (int, float)) and not isinstance(order, bool) else float('inf'), index)

    diagram = Diagram('Guided tour', 'TB')
    unknown = 0
    ordered = [step for _, step in sorted(enumerate(steps), key=position)]
    for number, step in enumerate(ordered, 1):
        ids = [i for i in (step.get('nodeIds') or []) if isinstance(i, str)]
        known = [i for i in ids if i in nodes]
        unknown += len(ids) - len(known)
        lines = [shorten(f'{number}. {clean(step.get("title")) or "Untitled step"}')]
        lines += [shorten(node_name(nodes[node_id])) for node_id in known[:members_shown]]
        if members_shown and len(known) > members_shown:
            lines.append(f'and {len(known) - members_shown} more')
        diagram.boxes.append(Box(number, lines))
        if number > 1:
            diagram.links.append(Link(number - 1, number))
    if unknown == 1:
        diagram.notes.append('1 tour entry names a node the graph does not have.')
    elif unknown:
        diagram.notes.append(f'{unknown} tour entries name nodes the graph does not have.')
    return diagram


def normal_path(path: str) -> str:
    path = path.strip().replace('\\', '/')
    while path.startswith('./'):
        path = path[2:]
    return path


def unit_of(node):
    """Impact is drawn per file. A node with no file, such as a service or a table, is its own unit."""
    path = node.get('filePath')
    if isinstance(path, str) and path.strip():
        return ('file', normal_path(path))
    return ('node', node['id'])


def unit_lines(unit, nodes):
    kind, value = unit
    if kind == 'file':
        return [shorten(clean(value))]
    node = nodes[value]
    return [shorten(node_name(node)), clean(node.get('type')) or 'node']


def impact_view(data, nodes, edges, changed, node_ids, max_boxes: int) -> Diagram:
    wanted_paths = [normal_path(path) for path in changed]
    selected = set()
    missing = []
    files_in_graph = {unit_of(node)[1] for node in nodes.values() if unit_of(node)[0] == 'file'}
    for path in wanted_paths:
        if path in files_in_graph:
            selected.add(('file', path))
        elif path not in missing:
            missing.append(path)
    for node_id in node_ids:
        if node_id in nodes:
            selected.add(unit_of(nodes[node_id]))
        elif node_id not in missing:
            missing.append(node_id)
    if not selected:
        raise Stop(EXIT_NOTHING, 'nothing selected is in the graph: ' + ', '.join(clean(item) for item in missing))

    # What touches the selection. For a forward edge the source depends on the target.
    role = {}
    touches = Counter()
    pairs = {}
    for edge in edges:
        source, target = unit_of(nodes[edge['source']]), unit_of(nodes[edge['target']])
        if source == target or (source not in selected and target not in selected):
            continue
        forward = is_forward(edge)
        for unit, depends_on_selection in ((source, True), (target, False)):
            if unit in selected:
                continue
            touches[unit] += 1
            # A unit on both sides is drawn with what depends on the selection: it is the one at risk.
            if depends_on_selection or not forward:
                role[unit] = 'dependents'
            else:
                role.setdefault(unit, 'dependencies')
        pairs.setdefault((source, target, forward), set()).add(clean(edge.get('type')) or 'linked')

    def label(unit):
        return unit_lines(unit, nodes)[0]

    neighbours = sorted(touches, key=lambda unit: (-touches[unit], label(unit), unit))
    kept = set(neighbours[:max(0, max_boxes - len(selected))])
    omitted = len(neighbours) - len(kept)

    diagram = Diagram('Impact of the selection', 'LR')
    diagram.groups = [('dependents', 'Depends on the selection'), ('selection', 'Selection'), ('dependencies', 'The selection depends on')]
    for unit in sorted((unit for unit in kept if role[unit] == 'dependents'), key=lambda unit: (label(unit), unit)):
        diagram.boxes.append(Box(unit, unit_lines(unit, nodes), group='dependents'))
    for unit in sorted(selected, key=lambda unit: (label(unit), unit)):
        diagram.boxes.append(Box(unit, unit_lines(unit, nodes), kind='selected', group='selection'))
    for unit in sorted((unit for unit in kept if role[unit] == 'dependencies'), key=lambda unit: (label(unit), unit)):
        diagram.boxes.append(Box(unit, unit_lines(unit, nodes), group='dependencies'))
    drawn = selected | kept
    for (source, target, forward), types in sorted(pairs.items(), key=lambda item: (label(item[0][0]), label(item[0][1]), item[0])):
        if source in drawn and target in drawn:
            names = sorted(types)
            text = ', '.join(names[:3]) + (', …' if len(names) > 3 else '')
            diagram.links.append(Link(source, target, text, directed=forward))

    layers, members, _ = layer_index(data, nodes)
    touched = [
        clean(layer.get('name')) or f'Layer {index + 1}' for index, layer in enumerate(layers)
        if any(unit_of(nodes[node_id]) in selected for node_id in members[index])
    ]
    if touched:
        diagram.notes.append('Layers touched: ' + ', '.join(touched) + '.')
    if omitted == 1:
        diagram.notes.append('Not shown: 1 more connected file or component.')
    elif omitted:
        diagram.notes.append(f'Not shown: {omitted} more connected files or components.')
    if missing:
        diagram.notes.append('Not in the graph: ' + ', '.join(shorten(clean(item)) for item in missing) + '.')
    if any(not link.directed for link in diagram.links):
        diagram.notes.append('A dashed line is a link whose direction the graph does not record. Read the code.')
    diagram.notes.append('Direct links only. This is a lower bound.')
    return diagram


# Mermaid


def mermaid_text(text: str) -> str:
    """Mermaid reads #NN; as a character code, so nothing in a label can end the label or start markup."""
    out = []
    for ch in text:
        out.append(f'#{ord(ch)};' if ch in '#&"<>`|[]{}()\\' else ch)
    return ''.join(out)


def to_mermaid(diagram: Diagram) -> str:
    ids = {box.key: f'n{number}' for number, box in enumerate(diagram.boxes, 1)}

    def node(box):
        return f'{ids[box.key]}["{"<br/>".join(mermaid_text(line) for line in box.lines)}"]'

    out = [f'flowchart {diagram.flow}']
    if diagram.groups:
        for number, (group, heading) in enumerate(diagram.groups, 1):
            inside = [box for box in diagram.boxes if box.group == group]
            if not inside:
                continue
            out.append(f'  subgraph g{number}["{mermaid_text(heading)}"]')
            out += [f'    {node(box)}' for box in inside]
            out.append('  end')
    else:
        out += [f'  {node(box)}' for box in diagram.boxes]
    for link in diagram.links:
        arrow = '-->' if link.directed else '-.-'
        label = f'|"{mermaid_text(link.label)}"|' if link.label else ''
        out.append(f'  {ids[link.source]} {arrow}{label} {ids[link.target]}')
    for number, note in enumerate(diagram.notes, 1):
        out.append(f'  note{number}["{mermaid_text(note)}"]')
    chosen = [ids[box.key] for box in diagram.boxes if box.kind == 'selected']
    if chosen:
        out.append('  classDef selected stroke-width:3px')
        out.append(f'  class {",".join(chosen)} selected')
    if diagram.notes:
        out.append('  classDef note stroke-dasharray:4 4')
        out.append(f'  class {",".join(f"note{number}" for number in range(1, len(diagram.notes) + 1))} note')
    return '\n'.join(out) + '\n'


# draw.io

BOX_STYLE = 'rounded=1;whiteSpace=wrap;html=1;align=center;verticalAlign=middle;fillColor=#FFFFFF;strokeColor=#1F2937;fontColor=#111827;'
SELECTED_STYLE = 'rounded=1;whiteSpace=wrap;html=1;align=center;verticalAlign=middle;fillColor=#FEF3C7;strokeColor=#92400E;strokeWidth=3;fontColor=#111827;'
HEADING_STYLE = 'text;whiteSpace=wrap;html=1;align=center;verticalAlign=middle;fontStyle=1;strokeColor=none;fillColor=none;fontColor=#111827;'
NOTE_STYLE = 'rounded=0;whiteSpace=wrap;html=1;align=left;verticalAlign=middle;spacingLeft=8;dashed=1;fillColor=#F3F4F6;strokeColor=#6B7280;fontColor=#374151;'
LINK_STYLE = 'edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=block;endFill=1;strokeColor=#374151;fontColor=#374151;'
LOOSE_LINK_STYLE = 'edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=none;dashed=1;strokeColor=#374151;fontColor=#374151;'
MARGIN, GAP, COLUMN_GAP, LINE_HEIGHT = 40, 50, 160, 18


def label_html(lines) -> str:
    """Labels are HTML in draw.io. Escaping here, and again by the XML writer, keeps graph text as text."""
    return '<br>'.join(html.escape(line, quote=True) for line in lines)


def box_width(boxes) -> int:
    longest = max((len(line) for box in boxes for line in box.lines), default=0)
    return max(180, min(460, longest * 7 + 36))


def box_height(box) -> int:
    return max(44, len(box.lines) * LINE_HEIGHT + 20)


def pin(style: str, exit_x, exit_y, entry_x, entry_y) -> str:
    return f'{style}exitX={exit_x};exitY={exit_y};exitDx=0;exitDy=0;entryX={entry_x};entryY={entry_y};entryDx=0;entryDy=0;'


def to_drawio(diagram: Diagram) -> str:
    ids = {box.key: f'n{number}' for number, box in enumerate(diagram.boxes, 1)}
    place = {}
    cells = []  # (id, label, style, x, y, width, height)
    width = box_width(diagram.boxes)
    bottom = MARGIN

    if diagram.groups:
        x = MARGIN
        for number, (group, heading) in enumerate(diagram.groups, 1):
            inside = [box for box in diagram.boxes if box.group == group]
            cells.append((f'h{number}', label_html([heading]), HEADING_STYLE, x, MARGIN, width, 30))
            y = MARGIN + 30 + 20
            for box in inside:
                place[box.key] = (x, y, width, box_height(box))
                y += box_height(box) + 30
            bottom = max(bottom, y)
            x += width + COLUMN_GAP
    else:
        y = MARGIN
        for box in diagram.boxes:
            place[box.key] = (MARGIN, y, width, box_height(box))
            y += box_height(box) + GAP
        bottom = y
    for box in diagram.boxes:
        x, y, w, h = place[box.key]
        cells.append((ids[box.key], label_html(box.lines), SELECTED_STYLE if box.kind == 'selected' else BOX_STYLE, x, y, w, h))

    links = []  # (id, label, style, source id, target id, points)
    order = {box.key: number for number, box in enumerate(diagram.boxes)}
    lane = 0
    for number, link in enumerate(diagram.links, 1):
        style = LINK_STYLE if link.directed else LOOSE_LINK_STYLE
        points = []
        sx, sy, sw, sh = place[link.source]
        tx, ty, tw, th = place[link.target]
        if diagram.groups:
            if sx < tx:
                style = pin(style, 1, 0.5, 0, 0.5)
            elif sx > tx:
                style = pin(style, 0, 0.5, 1, 0.5)
            else:  # two boxes in one column: loop out to the left of the column
                style = pin(style, 0, 0.3, 0, 0.7)
        else:
            step = order[link.target] - order[link.source]
            if not link.directed:
                side = 0.5
            else:
                side = 0.35 if step > 0 else 0.65
            if abs(step) == 1:
                style = pin(style, side, 1, side, 0) if step > 0 else pin(style, side, 0, side, 1)
            else:  # skip over the boxes between: run down a lane to the right of the stack
                lane += 1
                lane_x = MARGIN + width + 30 * lane
                style = pin(style, 1, 0.5, 1, 0.5)
                points = [(lane_x, sy + sh // 2), (lane_x, ty + th // 2)]
        links.append((f'e{number}', html.escape(link.label, quote=True), style, ids[link.source], ids[link.target], points))

    note_width = max(width, 420)
    y = bottom + 10
    for number, note in enumerate(diagram.notes, 1):
        height = max(36, (len(note) * 7 // (note_width - 24) + 1) * LINE_HEIGHT + 16)
        cells.append((f't{number}', label_html([note]), NOTE_STYLE, MARGIN, y, note_width, height))
        y += height + 12

    seen = {'0', '1'}
    for cell_id, *_ in cells:
        assert cell_id not in seen, cell_id
        seen.add(cell_id)
    for link_id, _, _, source, target, _ in links:
        assert link_id not in seen and source in seen and target in seen, link_id
        seen.add(link_id)

    root_file = ET.Element('mxfile', {'host': 'understand-anything', 'agent': 'graph_diagram.py', 'version': '1'})
    page = ET.SubElement(root_file, 'diagram', {'id': 'graph-view', 'name': diagram.title})
    model = ET.SubElement(page, 'mxGraphModel', {
        'dx': '1200', 'dy': '800', 'grid': '1', 'gridSize': '10', 'guides': '1', 'tooltips': '1', 'connect': '1',
        'arrows': '1', 'fold': '1', 'page': '0', 'pageScale': '1', 'math': '0', 'shadow': '0',
    })
    root = ET.SubElement(model, 'root')
    ET.SubElement(root, 'mxCell', {'id': '0'})
    ET.SubElement(root, 'mxCell', {'id': '1', 'parent': '0'})
    for cell_id, label, style, x, y, w, h in cells:
        cell = ET.SubElement(root, 'mxCell', {'id': cell_id, 'value': label, 'style': style, 'vertex': '1', 'parent': '1'})
        ET.SubElement(cell, 'mxGeometry', {'x': str(x), 'y': str(y), 'width': str(w), 'height': str(h), 'as': 'geometry'})
    for link_id, label, style, source, target, points in links:
        cell = ET.SubElement(root, 'mxCell', {'id': link_id, 'value': label, 'style': style, 'edge': '1', 'parent': '1', 'source': source, 'target': target})
        geometry = ET.SubElement(cell, 'mxGeometry', {'relative': '1', 'as': 'geometry'})
        if points:
            array = ET.SubElement(geometry, 'Array', {'as': 'points'})
            for x, y in points:
                ET.SubElement(array, 'mxPoint', {'x': str(x), 'y': str(y)})
    if hasattr(ET, 'indent'):  # Python 3.9 and newer
        ET.indent(root_file, space='  ')
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root_file, encoding='unicode') + '\n'


# Command line


def positive(text: str) -> int:
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError('must be 0 or more')
    return value


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description='Draw a small view of an Understand-Anything knowledge graph as Mermaid text or a draw.io file.',
        epilog='Exit status: 0 drawn, 2 wrong arguments or an unreadable graph, 3 nothing to draw.',
    )
    parser.add_argument('graph', help='path to knowledge-graph.json')
    parser.add_argument('--view', required=True, choices=['layers', 'tour', 'impact'])
    parser.add_argument('--format', default='mermaid', choices=['mermaid', 'drawio'], help='default: mermaid')
    parser.add_argument('--changed', nargs='+', default=[], metavar='PATH', help='impact: changed file paths, as git prints them')
    parser.add_argument('--node', nargs='+', default=[], metavar='ID', help='impact: node ids to put in the selection')
    parser.add_argument('--members', type=positive, default=5, metavar='N', help='layers, tour: node names listed in each box (default 5)')
    parser.add_argument('--max-boxes', type=positive, default=30, metavar='N', help='impact: most boxes to draw (default 30)')
    parser.add_argument('--output', metavar='FILE', help='write here instead of printing')
    parser.add_argument('--force', action='store_true', help='replace FILE when it exists')
    args = parser.parse_args(argv)

    try:
        if args.view == 'impact' and not (args.changed or args.node):
            raise Stop(EXIT_USAGE, '--view impact needs --changed PATH or --node ID')
        if args.view != 'impact' and (args.changed or args.node):
            raise Stop(EXIT_USAGE, '--changed and --node belong to --view impact')
        data, nodes, edges = load_graph(args.graph)
        if args.view == 'layers':
            diagram = layers_view(data, nodes, edges, args.members)
        elif args.view == 'tour':
            diagram = tour_view(data, nodes, args.members)
        else:
            diagram = impact_view(data, nodes, edges, args.changed, args.node, args.max_boxes)
        text = to_drawio(diagram) if args.format == 'drawio' else to_mermaid(diagram)
        if args.output:
            try:
                with open(args.output, 'w' if args.force else 'x', encoding='utf-8') as handle:
                    handle.write(text)
            except FileExistsError:
                raise Stop(EXIT_USAGE, f'{args.output} exists. Choose another name, or pass --force to replace it')
            except OSError as error:
                raise Stop(EXIT_USAGE, f'cannot write {args.output}: {error.strerror}')
        else:
            sys.stdout.write(text)
    except Stop as stop:
        print(f'graph_diagram: {stop}', file=sys.stderr)
        return stop.code

    boxes = len(diagram.boxes)
    print(f'{args.view}: {boxes} {"box" if boxes == 1 else "boxes"}, {plural(len(diagram.links), "link")}.', file=sys.stderr)
    for note in diagram.notes:
        print(note, file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
