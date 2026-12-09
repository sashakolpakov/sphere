"""Read the oriented switch ports of both polar hub links from a Regina face table.

Ports are traversed around the boundary of a small disk about the polar star.
A positive port is the start of the switch arc carrying the positive letter;
the latter uses the smaller owner seed before the station. The switch name is
(page, station, smaller seed, larger seed). Cyclic words are defined up to
rotation and reversal. Run with --words for full JSON output.
"""

import argparse
import json
import random
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass

from verify_terminal_slit_links import N, S, build_pairing, chart, history


@dataclass(frozen=True)
class Port:
    page: str
    station: int
    seeds: tuple
    sign: int
    upper: int

    def name(self):
        return self.page, self.station, self.seeds


def node_choices(argument):
    """Parse a JSON object from binary heap node IDs to synchronized station lists."""
    if argument is None:
        return None
    return {int(node): choices for node, choices in json.loads(argument).items()}


def port_on_sheet(owners, block, station, side, p0, sheets):
    before = owners[block, station - 1, side]
    after = owners[block, station, side]
    if before == after:
        return None
    page = "E" if block % p0 == p0 - 1 else "R"
    seeds = tuple(sorted((before, after)))
    return Port(page, station, seeds, 1 if before == seeds[0] else -1,
                ((block + side) // p0) % sheets)


def cycle(mapping, start):
    route = []
    item = start
    while not route or item != start:
        assert len(route) < len(mapping), "rotation has a second component or fails to close"
        route.append(item)
        item = mapping[item]
    assert len(route) == len(mapping)
    return route


def from_link(tri, hub_id, north, faces, owners, p0, k, sheets):
    """Read rotations on the true polar hub link, keeping edge occurrences."""
    hub = tri.vertex(hub_id)
    link = hub.buildLink()
    inclusion = hub.buildLinkInclusion()
    assert link.isOrientable() and link.isConnected() and link.isClosed()
    rotations = defaultdict(dict)
    spokes, centres, polar_vertices, marked_edges = {}, {}, set(), {}
    switch_directions = defaultdict(set)
    for triangle in link.triangles():
        tid = triangle.index()
        for i in range(3):
            # In an oriented triangle these are consecutive incident edge germs.
            ori = triangle.orientation()
            first = triangle.edge((i - ori) % 3).index()
            second = triangle.edge((i + ori) % 3).index()
            rotation = rotations[triangle.vertex(i).index()]
            assert rotation.setdefault(first, second) == second
        tet_id = inclusion.tetImage(tid)
        if tet_id >= len(faces):
            continue
        f, verts = faces[tet_id]
        block, gap, side = f
        labels = inclusion.facePerm(tid)
        assert labels[3] == 0  # each diamond tetrahedron has its hub in slot 0
        local = {labels[i]: i for i in range(3)}
        c = local[3]
        u = ((block + side) // p0) % sheets
        cid = triangle.vertex(c).index()
        assert centres.setdefault(u, cid) == cid
        for i in (1, 2):
            v = verts[i]
            corner = local[i]
            eid = triangle.edge(3 - c - corner).index()
            if v == (N if north else S):
                polar_vertices.add(triangle.vertex(corner).index())
                assert spokes.setdefault(eid, u) == u
            if v[0] != "u":
                continue
            mark = port_on_sheet(owners, block, v[2], side, p0, sheets)
            if mark is not None:
                assert marked_edges.setdefault(eid, mark) == mark
                switch_directions[mark.name()].add(triangle.vertex(corner).index())

    assert len(polar_vertices) == 1 and len(spokes) == sheets
    assert len(centres) == len(set(centres.values())) == sheets
    assert all(len(v) == 1 for v in switch_directions.values())
    assert len({next(iter(v)) for v in switch_directions.values()}) == len(switch_directions)
    pole, = polar_vertices
    spoke_order = [e for e in cycle(rotations[pole], min(spokes)) if e in spokes]
    word, used = [], set()
    for spoke in spoke_order:
        t = spokes[spoke]
        # The entire fan at the leaf of the star is exposed on the disk frontier.
        for e in cycle(rotations[centres[t]], spoke)[1:]:
            if e in marked_edges:
                assert e not in used and marked_edges[e].upper == t
                used.add(e)
                word.append(marked_edges[e])
    assert used == set(marked_edges)
    return word, [spokes[e] for e in spoke_order]


def check_angular(word, sheets_in_order, owners, p0, k, sheets, north):
    """Independent coordinate prediction from top fan rotations and polar transport."""
    assert sorted(sheets_in_order) == list(range(sheets))
    step = (sheets_in_order[1] - sheets_in_order[0]) % sheets
    assert step in (1, sheets - 1)
    assert all(t == (sheets_in_order[0] + i * step) % sheets
               for i, t in enumerate(sheets_in_order))
    hub = 0 if north else p0 - 1
    expected_words = []
    for first_side in (0, 1):
        predicted = []
        for sheet in sheets_in_order:
            for side in (first_side, 1 - first_side):
                block = (sheet * p0 + hub - side) % (p0 * sheets)
                forward = (side == first_side) == north
                stations = range(1, k + 1) if forward else range(k, 0, -1)
                for j in stations:
                    port = port_on_sheet(owners, block, j, side, p0, sheets)
                    if port is not None:
                        predicted.append(port)
        expected_words.append(predicted)
    assert word in expected_words, "true star and angular fan orders disagree"


def extract(p0, k, depth, owners):
    sheets = 2**depth
    tri, ids = build_pairing(p0, k, depth, owners)
    faces = list(chart(p0 * sheets, k).faces.items())
    answer = {}
    for hub, north in ((0, True), (p0 - 1, False)):
        word, order = from_link(tri, ids[0, ("h", hub)], north, faces, owners, p0, k, sheets)
        check_angular(word, order, owners, p0, k, sheets, north)
        counts = Counter((p.name(), p.sign) for p in word)
        assert all(n == 1 and counts[name, -sign] == 1 for (name, sign), n in counts.items())
        answer["north" if north else "south"] = word
    assert Counter(p.name() for p in answer["north"]) == Counter(p.name() for p in answer["south"])
    # The exceptional fan on the north side of upper t belongs to block
    # sheet t-1; shifting the cyclic cut past that fan gives the south word.
    north = [(p.name(), p.sign) for p in answer["north"]]
    south = [(p.name(), p.sign) for p in answer["south"]]
    start = north.index(south[0])
    forward = north[start:] + north[:start]
    assert forward == south or [forward[0], *reversed(forward[1:])] == south
    return answer


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--period", type=int, default=4)
    parser.add_argument("--stations", type=int, default=9)
    parser.add_argument("--depth", type=int, default=3)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--bypass-rate", type=float, default=0.15)
    parser.add_argument("--words", action="store_true")
    parser.add_argument("--node-choices", help="JSON object of explicit station lists by heap node")
    args = parser.parse_args()
    if args.period < 3 or not 1 <= args.depth <= args.stations or not 0 <= args.bypass_rate <= 1:
        parser.error("use period >= 3, 1 <= depth <= stations, and 0 <= bypass-rate <= 1")
    owners, _, _ = history(args.period, args.stations, args.depth, random.Random(args.seed),
                           args.bypass_rate, synchronized=True, prescribed=node_choices(args.node_choices))
    words = extract(args.period, args.stations, args.depth, owners)
    if args.words:
        print(json.dumps({key: [asdict(port) for port in word] for key, word in words.items()}))
    else:
        for key, word in words.items():
            print(key, len(word), "ports", dict(Counter(p.page for p in word)))
