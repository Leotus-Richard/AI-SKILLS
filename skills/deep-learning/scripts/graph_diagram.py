#!/usr/bin/env python3
"""Draw a small view of an Understand-Anything knowledge graph as a draw.io file or Mermaid text.

Views:
  layers  one box per layer, with the links that cross between layers
  tour    the guided tour as a chain of steps
  impact  the selected files or nodes, what links to them and what they link to

The graph can be of a codebase, of a wiki (kind "knowledge") or of a Figma file (kind "design").

Standard library only. It reads one graph file, opens no network connection and runs no other
program. A draw.io file goes to diagrams/<view>.drawio beside the graph unless --output names
another place. An existing file is replaced only when this script wrote it and nobody has
changed it since, or when --force is given. Mermaid is printed. Names and titles in a graph are
data: they are escaped before they reach either format.

Exit status: 0 drawn, 2 wrong arguments, an unreadable graph or a file in the way, 3 nothing to draw.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter

EXIT_USAGE = 2
EXIT_NOTHING = 3
LINE_LIMIT = 56
AGENT = 'graph_diagram.py'
LARGEST_OWN_FILE = 5_000_000

# The words a diagram uses depend on what the graph describes.
WORDING = {
    'codebase': {
        'layers': 'Architectural layers',
        'groups': ('Depends on the selection', 'Selection', 'The selection depends on'),
        'more': ('connected file or component', 'connected files or components'),
        'check': 'Read the code.',
    },
    'knowledge': {
        'layers': 'Wiki categories',
        'groups': ('Links to the selection', 'Selection', 'The selection links to'),
        'more': ('connected article or entry', 'connected articles or entries'),
        'check': 'Read the articles.',
    },
    'design': {
        'layers': 'Figma pages and design system',
        'groups': ('Uses the selection', 'Selection', 'The selection uses'),
        'more': ('connected screen, component or token', 'connected screens, components or tokens'),
        'check': 'Check the file in Figma.',
    },
}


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
        if isinstance(edge, dict) and isinstance(edge.get('source'), str) and isinstance(edge.get('target'), str)
        and edge['source'] in nodes and edge['target'] in nodes
    ]
    return data, nodes, edges


def graph_kind(data) -> str:
    """A graph with no kind is a codebase graph."""
    kind = data.get('kind')
    return kind if kind in ('knowledge', 'design') else 'codebase'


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


def member_lines(ids, nodes, title: str, shown: int):
    """The names listed inside a layer or tour box.

    A Figma instance repeats its component's name, and a wiki topic or a Figma page repeats the
    box's own title, so neither is listed. They still count as nodes.
    """
    listed = [i for i in ids if nodes[i].get('type') != 'instance' and node_name(nodes[i]) != title]
    lines = [shorten(node_name(nodes[node_id])) for node_id in listed[:shown]]
    if shown and len(listed) > shown:
        lines.append(f'and {len(listed) - shown} more')
    return lines


def layers_view(data, nodes, edges, members_shown: int) -> Diagram:
    layers, members, index_of = layer_index(data, nodes)
    if not layers:
        raise Stop(EXIT_NOTHING, 'the graph has no layers to draw')
    degree = Counter()
    for edge in edges:
        degree[edge['source']] += 1
        degree[edge['target']] += 1
    diagram = Diagram(WORDING[graph_kind(data)]['layers'], 'TB')
    for index, layer in enumerate(layers):
        title = clean(layer.get('name')) or f'Layer {index + 1}'
        ranked = sorted(members[index], key=lambda node_id: (-degree[node_id], node_name(nodes[node_id]), node_id))
        lines = [shorten(title), plural(len(members[index]), 'node')] + member_lines(ranked, nodes, title, members_shown)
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
        title = clean(step.get('title')) or 'Untitled step'
        lines = [shorten(f'{number}. {title}')] + member_lines(known, nodes, title, members_shown)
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


def unit_index(nodes, edges):
    """The box each node is drawn in.

    A node with a file is drawn as that file, so a function and its file are one box. An instance
    in a Figma file is drawn as the screen that contains it, so a component links to the screens
    that use it. Any other node is its own box.
    """
    screen_of = {}
    for edge in edges:
        if edge.get('type') == 'contains' and is_forward(edge):
            if nodes[edge['target']].get('type') == 'instance' and nodes[edge['source']].get('type') == 'screen':
                screen_of.setdefault(edge['target'], edge['source'])
    units = {}
    for node_id, node in nodes.items():
        path = node.get('filePath')
        if isinstance(path, str) and path.strip():
            units[node_id] = ('file', normal_path(path))
        else:
            units[node_id] = ('node', screen_of.get(node_id, node_id))
    return units


def unit_lines(unit, nodes, titles):
    kind, value = unit
    if kind == 'file':
        path = shorten(clean(value))
        return [shorten(titles[value]), path] if value in titles else [path]
    node = nodes[value]
    return [shorten(node_name(node)), clean(node.get('type')) or 'node']


def impact_view(data, nodes, edges, changed, node_ids, max_boxes: int) -> Diagram:
    words = WORDING[graph_kind(data)]
    units = unit_index(nodes, edges)
    # A wiki article is known by its title, so its box shows the title above the path.
    titles = {}
    for node_id, node in nodes.items():
        if node.get('type') == 'article' and units[node_id][0] == 'file' and node_name(node):
            titles.setdefault(units[node_id][1], node_name(node))

    wanted_paths = [normal_path(path) for path in changed]
    selected = set()
    missing = []
    files_in_graph = {unit[1] for unit in units.values() if unit[0] == 'file'}
    for path in wanted_paths:
        if path in files_in_graph:
            selected.add(('file', path))
        elif path not in missing:
            missing.append(path)
    for node_id in node_ids:
        if node_id in nodes:
            selected.add(units[node_id])
        elif node_id not in missing:
            missing.append(node_id)
    if not selected:
        raise Stop(EXIT_NOTHING, 'nothing selected is in the graph: ' + ', '.join(clean(item) for item in missing))

    # What touches the selection. For a forward edge the source depends on the target.
    role = {}
    touches = Counter()
    pairs = {}
    for edge in edges:
        source, target = units[edge['source']], units[edge['target']]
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

    def lines(unit):
        return unit_lines(unit, nodes, titles)

    def label(unit):
        return lines(unit)[0]

    neighbours = sorted(touches, key=lambda unit: (-touches[unit], label(unit), unit))
    kept = set(neighbours[:max(0, max_boxes - len(selected))])
    omitted = len(neighbours) - len(kept)

    diagram = Diagram('Impact of the selection', 'LR')
    diagram.groups = list(zip(('dependents', 'selection', 'dependencies'), words['groups']))
    for unit in sorted((unit for unit in kept if role[unit] == 'dependents'), key=lambda unit: (label(unit), unit)):
        diagram.boxes.append(Box(unit, lines(unit), group='dependents'))
    for unit in sorted(selected, key=lambda unit: (label(unit), unit)):
        diagram.boxes.append(Box(unit, lines(unit), kind='selected', group='selection'))
    for unit in sorted((unit for unit in kept if role[unit] == 'dependencies'), key=lambda unit: (label(unit), unit)):
        diagram.boxes.append(Box(unit, lines(unit), group='dependencies'))
    drawn = selected | kept
    for (source, target, forward), types in sorted(pairs.items(), key=lambda item: (label(item[0][0]), label(item[0][1]), item[0])):
        if source in drawn and target in drawn:
            names = sorted(types)
            text = ', '.join(names[:3]) + (', …' if len(names) > 3 else '')
            diagram.links.append(Link(source, target, text, directed=forward))

    layers, members, _ = layer_index(data, nodes)
    touched = [
        clean(layer.get('name')) or f'Layer {index + 1}' for index, layer in enumerate(layers)
        if any(units[node_id] in selected for node_id in members[index])
    ]
    if touched:
        diagram.notes.append('Layers touched: ' + ', '.join(touched) + '.')
    if omitted:
        diagram.notes.append(f'Not shown: {omitted} more {words["more"][0 if omitted == 1 else 1]}.')
    if missing:
        diagram.notes.append('Not in the graph: ' + ', '.join(shorten(clean(item)) for item in missing) + '.')
    if any(not link.directed for link in diagram.links):
        diagram.notes.append('A dashed line is a link whose direction the graph does not record. ' + words['check'])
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
LINK_STYLE = 'html=1;rounded=1;endArrow=block;endFill=1;strokeColor=#374151;fontColor=#374151;labelBackgroundColor=#FFFFFF;'
LOOSE_LINK_STYLE = 'html=1;rounded=1;endArrow=none;dashed=1;strokeColor=#374151;fontColor=#374151;labelBackgroundColor=#FFFFFF;'
ELBOWS = 'edgeStyle=orthogonalEdgeStyle;'
MARGIN, GAP, ROW_GAP, COLUMN_GAP, LANE_GAP, LOOP_GAP, LINE_HEIGHT = 40, 60, 30, 280, 60, 36, 18


def label_html(lines) -> str:
    """Labels are HTML in draw.io. Escaping here, and again by the XML writer, keeps graph text as text.

    The only markup is this script's own: a line break, and bold for the first of several lines.
    """
    escaped = [html.escape(line, quote=True) for line in lines]
    if len(escaped) > 1:
        escaped[0] = f'<b>{escaped[0]}</b>'
    return '<br>'.join(escaped)


def box_width(boxes, least: int) -> int:
    longest = max((len(line) for box in boxes for line in box.lines), default=0)
    return max(least, min(460, longest * 7 + 36))


def box_height(box) -> int:
    return max(44, len(box.lines) * LINE_HEIGHT + 20)


def pin(style: str, exit_x, exit_y, entry_x, entry_y) -> str:
    return f'{style}exitX={exit_x};exitY={exit_y};exitDx=0;exitDy=0;entryX={entry_x};entryY={entry_y};entryDx=0;entryDy=0;'


# The first lines of a draw.io file this script wrote, with the digest it stored there.
OWN_FILE = re.compile(
    r'<\?xml version="1\.0" encoding="UTF-8"\?>\n<mxfile host="deep-learning" agent="graph_diagram\.py" version="1" etag="([0-9a-f]{24})"'
)
EMPTY_ETAG = 'etag=""'


def text_digest(text: str) -> str:
    """A digest of a draw.io file's text, taken while the attribute that stores it is empty."""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:24]


def to_drawio(diagram: Diagram) -> str:
    ids = {box.key: f'n{number}' for number, box in enumerate(diagram.boxes, 1)}
    selected = {box.key for box in diagram.boxes if box.kind == 'selected'}
    place = {}
    cells = []  # (id, label, style, x, y, width, height)
    width = box_width(diagram.boxes, 200 if diagram.groups else 240)
    bottom = MARGIN

    if diagram.groups:
        # Selected boxes that link to each other are joined inside their column, which needs room
        # for a label between one box and the next.
        column = {box.key: box.group for box in diagram.boxes}
        row_gap = GAP if any(column[link.source] == column[link.target] for link in diagram.links) else ROW_GAP
        x = MARGIN
        for number, (group, heading) in enumerate(diagram.groups, 1):
            inside = [box for box in diagram.boxes if box.group == group]
            cells.append((f'h{number}', label_html([heading]), HEADING_STYLE, x, MARGIN, width, 30))
            y = MARGIN + 30 + 20
            for box in inside:
                place[box.key] = (x, y, width, box_height(box))
                y += box_height(box) + row_gap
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

    links = []  # (id, label, style, source id, target id, waypoints, label position)
    order = {box.key: number for number, box in enumerate(diagram.boxes)}
    lane = 0

    def in_line(link):
        """True when the two boxes are one above the other: always in a stack, and in one column of three."""
        return not diagram.groups or place[link.source][0] == place[link.target][0]

    # A link between two boxes in a line that skips a box leaves and arrives on the side. Each such
    # link gets its own point on a box's side, so two of them never share a line or an arrowhead.
    on_side = Counter()
    for link in diagram.links:
        if in_line(link) and abs(order[link.target] - order[link.source]) > 1:
            on_side[link.source] += 1
            on_side[link.target] += 1
    used = Counter()

    def side_point(key):
        used[key] += 1
        if diagram.groups:
            # Lines from the next column arrive near the middle of a box's side, so these keep below it.
            spread = 0.15 if on_side[key] == 1 else 0.3 * (used[key] - 1) / (on_side[key] - 1)
            return round(0.6 + spread, 3)
        return round(used[key] / (on_side[key] + 1), 3)

    # In the three columns, two boxes can be joined more than once: a link each way, or one more
    # with no recorded direction. Each of those lines gets its own height on the two boxes, so no
    # line or label hides another.
    shared = Counter(frozenset((link.source, link.target)) for link in diagram.links) if diagram.groups else Counter()
    taken = Counter()

    for number, link in enumerate(diagram.links, 1):
        style = LINK_STYLE if link.directed else LOOSE_LINK_STYLE
        points = []
        along = None
        sx, sy, sw, sh = place[link.source]
        tx, ty, tw, th = place[link.target]
        if not in_line(link):
            # A straight line between columns. Its label sits a quarter of the way from the box
            # beside the selection, where no other line passes.
            along = 0.5 if link.source in selected else -0.5
            pair = frozenset((link.source, link.target))
            if shared[pair] > 1:
                taken[pair] += 1
                height = round((2 * taken[pair] - 1) / (2 * shared[pair]), 3)
                style = pin(style, 1, height, 0, height) if sx < tx else pin(style, 0, height, 1, height)
        else:
            style = ELBOWS + style
            step = order[link.target] - order[link.source]
            if not link.directed:
                side = 0.5
            else:
                side = 0.25 if step > 0 else 0.75
            if abs(step) == 1:
                style = pin(style, side, 1, side, 0) if step > 0 else pin(style, side, 0, side, 1)
            else:  # skip over the boxes between, down a lane beside them
                lane += 1
                leave, arrive = side_point(link.source), side_point(link.target)
                if diagram.groups:
                    # The selection column: its right side is for links to the next column, so the
                    # lanes run on its left, and each label sits beside the box its link starts from.
                    lane_x = sx - LOOP_GAP * (1 + (lane - 1) % 4)
                    style = pin(style, 0, leave, 0, arrive)
                    along = -0.4
                else:
                    lane_x = MARGIN + width + LANE_GAP * lane
                    style = pin(style, 1, leave, 1, arrive)
                points = [(lane_x, round(sy + sh * leave, 1)), (lane_x, round(ty + th * arrive, 1))]
        links.append((f'e{number}', html.escape(link.label, quote=True), style, ids[link.source], ids[link.target], points, along))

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
    for link_id, _, _, source, target, _, _ in links:
        assert link_id not in seen and source in seen and target in seen, link_id
        seen.add(link_id)

    root_file = ET.Element('mxfile', {'host': 'deep-learning', 'agent': AGENT, 'version': '1', 'etag': ''})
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
    for link_id, label, style, source, target, points, along in links:
        cell = ET.SubElement(root, 'mxCell', {'id': link_id, 'value': label, 'style': style, 'edge': '1', 'parent': '1', 'source': source, 'target': target})
        geometry = ET.SubElement(cell, 'mxGeometry', {'relative': '1', 'as': 'geometry'})
        if along is not None:
            geometry.set('x', str(along))
        if points:
            array = ET.SubElement(geometry, 'Array', {'as': 'points'})
            for x, y in points:
                ET.SubElement(array, 'mxPoint', {'x': str(x), 'y': str(y)})
    if hasattr(ET, 'indent'):  # Python 3.9 and newer
        ET.indent(root_file, space='  ')
    text = '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root_file, encoding='unicode') + '\n'
    # The digest lets a later run tell a file it wrote from one somebody has edited since. A quote
    # inside a label is written as an entity, so the first empty etag is the one on the first tag.
    return text.replace(EMPTY_ETAG, f'etag="{text_digest(text)}"', 1)


# Writing a file


def is_own_untouched(path: str) -> bool:
    """True when the file at path is one this script wrote and nobody has changed since.

    The file is compared as text and is never parsed. draw.io rewrites the first tag when it
    saves, and any other edit changes the text, so an edited diagram never passes. Anything
    unexpected counts as not ours.
    """
    try:
        if os.path.islink(path) or not os.path.isfile(path) or os.path.getsize(path) > LARGEST_OWN_FILE:
            return False
        with open(path, encoding='utf-8') as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError):
        return False
    own = OWN_FILE.match(text)
    if not own:
        return False
    as_written = text[:own.start(1)] + text[own.end(1):]
    return text_digest(as_written) == own.group(1)


def write_file(path: str, text: str, force: bool) -> None:
    if not force and os.path.lexists(path) and not is_own_untouched(path):
        raise Stop(EXIT_USAGE, f'{path} exists and is not a diagram this script wrote and nobody has changed. Choose another --output name, or pass --force to replace it')
    try:
        with open(path, 'w', encoding='utf-8') as handle:
            handle.write(text)
    except OSError as error:
        raise Stop(EXIT_USAGE, f'cannot write {path}: {error.strerror}')


# Command line


def positive(text: str) -> int:
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError('must be 0 or more')
    return value


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description='Draw a small view of an Understand-Anything knowledge graph as a draw.io file or Mermaid text.',
        epilog='Exit status: 0 drawn, 2 wrong arguments, an unreadable graph or a file in the way, 3 nothing to draw.',
    )
    parser.add_argument('graph', help='path to knowledge-graph.json')
    parser.add_argument('--view', required=True, choices=['layers', 'tour', 'impact'])
    parser.add_argument('--format', default='drawio', choices=['drawio', 'mermaid'], help='default: drawio')
    parser.add_argument('--changed', nargs='+', default=[], metavar='PATH', help='impact: changed file paths, as git prints them')
    parser.add_argument('--node', nargs='+', default=[], metavar='ID', help='impact: node ids to put in the selection')
    parser.add_argument('--members', type=positive, default=5, metavar='N', help='layers, tour: node names listed in each box (default 5)')
    parser.add_argument('--max-boxes', type=positive, default=30, metavar='N', help='impact: most boxes to draw (default 30)')
    parser.add_argument('--output', metavar='FILE', help='where to write. "-" prints. Default: diagrams/VIEW.drawio beside the graph for drawio, print for mermaid')
    parser.add_argument('--force', action='store_true', help='replace FILE even when it was edited or was not written by this script')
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

        output = args.output
        if output is None and args.format == 'drawio':
            folder = os.path.join(os.path.dirname(os.path.abspath(args.graph)), 'diagrams')
            try:
                os.makedirs(folder, exist_ok=True)
            except OSError as error:
                raise Stop(EXIT_USAGE, f'cannot create {folder}: {error.strerror}')
            output = os.path.join(folder, f'{args.view}.drawio')
        if output is None or output == '-':
            sys.stdout.write(text)
        else:
            write_file(output, text, args.force)
            print(output)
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
