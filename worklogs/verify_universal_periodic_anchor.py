"""Encode and decode periodic strip masks on the fixed three-colour cone anchor."""

from collections import defaultdict
from dataclasses import dataclass
from itertools import permutations, product

import regina

from verify_simultaneous_expanding_anchor import regina_table


def face(vertices):
    return tuple(sorted(vertices))


@dataclass(frozen=True)
class Macro:
    entry: tuple
    turn: int
    new: int

    @property
    def corners(self):
        return self.entry + (self.new,)

    @property
    def exit(self):
        return tuple(self.new if i == self.turn else v for i, v in enumerate(self.entry))

    @property
    def sides(self):
        return tuple(face(self.corners[:i] + self.corners[i+1:])
                     for i in range(3) if i != self.turn)


def strip(turns):
    entry = (0, 1, 2)
    result = []
    for i, turn in enumerate(turns):
        macro = Macro(entry, turn, 3 + i)
        result.append(macro)
        entry = macro.exit
    return result


def exposed(macros):
    return [face(macros[0].entry), *(s for m in macros for s in m.sides),
            face(macros[-1].exit)]


def cut_native_path(tri, order, initial_order):
    """Read the actual Regina facet permutations across every uncut face."""
    assert set(order) == set(range(tri.size())) and len(order) == tri.size()
    exits = []
    for a, b in zip(order, order[1:]):
        tetra = tri.tetrahedron(a)
        exits.append(next(c for c in range(4) if tetra.adjacentTetrahedron(c).index() == b))
    entry_side = next(c for c in range(4) if not exits or c != exits[0])
    entry = tuple(c for c in range(4) if c != entry_side)
    entry = tuple(entry[i] for i in initial_order)
    turns = []
    native_corners = {}
    for j, index in enumerate(order):
        tetra = tri.tetrahedron(index)
        out = exits[j] if j < len(exits) else entry[0]
        turns.append(entry.index(out))
        native_corners[index] = entry + (entry_side,)
        gluing = tetra.adjacentGluing(out)
        entry = tuple(gluing[entry_side if c == out else c] for c in entry)
        entry_side = gluing[out]

    macros = strip(turns)
    names = {i: dict(zip(native_corners[i], macro.corners)) for i, macro in zip(order, macros)}
    boundary = set(exposed(macros))
    maps = {}
    for i in order:
        tetra = tri.tetrahedron(i)
        for c in range(4):
            others = [v for v in range(4) if v != c]
            source = face(names[i][v] for v in others)
            if source not in boundary:
                continue
            target = names[tetra.adjacentTetrahedron(c).index()]
            gluing = tetra.adjacentGluing(c)
            image = {names[i][v]: target[gluing[v]] for v in others}
            maps[source] = tuple(image[v] for v in source)
    assert set(maps) == boundary
    return tuple(turns), maps


def source_port_maps(macros, active):
    """Each retained boundary face gets an ordered map from the small strip."""
    small = strip([macros[j].turn for j in active])
    ports = {face(small[0].entry): macros[0].entry}
    for src, j in zip(small, active):
        corner_map = dict(zip(src.corners, macros[j].corners))
        for side in src.sides:
            ports[side] = tuple(corner_map[v] for v in side)
    exit_map = dict(zip(small[-1].exit, macros[-1].exit))
    cap = face(small[-1].exit)
    ports[cap] = tuple(exit_map[v] for v in cap)
    return ports


def encode(macros, active, original):
    ports = source_port_maps(macros, active)
    rules = {}
    for source, images in original.items():
        target = face(images)
        target_map = dict(zip(target, ports[target]))
        rule = dict(zip(ports[source], (target_map[v] for v in images)))
        big_face = face(ports[source])
        rules[big_face] = tuple(rule[v] for v in big_face)
    for j, macro in enumerate(macros):
        if j not in active:
            old = macro.entry[macro.turn]
            reflection = {old: macro.new, macro.new: old}
            for side in macro.sides:
                rules[side] = tuple(reflection.get(v, v) for v in side)
    assert set(rules) == set(exposed(macros))
    return rules


class ConeAnchor:
    def __init__(self, macros):
        boundary = exposed(macros)
        self.flags = [p for s in boundary for p in permutations(s)]
        self.index = {p: i for i, p in enumerate(self.flags)}
        opposite = defaultdict(list)
        for a, b, c in self.flags:
            opposite[a, b].append(c)
        assert all(len(x) == 2 for x in opposite.values())
        self.anchor = []
        for a, b, c in self.flags:
            other, = (d for d in opposite[a, b] if d != c)
            self.anchor.append((self.index[b, a, c], self.index[a, c, b],
                                self.index[a, b, other]))

    def complete(self, rules):
        fourth = []
        for flag in self.flags:
            raw = face(flag)
            image = dict(zip(raw, rules[raw]))
            fourth.append(self.index[tuple(image[v] for v in flag)])
        assert all(j != i and fourth[j] == i for i, j in enumerate(fourth))
        return tuple(fourth)

    def face_rules(self, fourth):
        rules = {}
        for flag, paired in zip(self.flags, fourth):
            raw = face(flag)
            mate = self.flags[paired]
            if raw not in rules:
                image = dict(zip(flag, mate))
                assert len(set(mate)) == 3
                rules[raw] = tuple(image[v] for v in raw)
            image = dict(zip(raw, rules[raw]))
            assert tuple(image[v] for v in flag) == mate
        return rules


def decode(macros, repeats, anchor, fourth):
    rules = anchor.face_rules(fourth)
    active = []
    for j, macro in enumerate(macros):
        old = macro.entry[macro.turn]
        reflection = {old: macro.new, macro.new: old}
        folded = [face(rules[s]) == s for s in macro.sides]
        assert folded[0] == folded[1]
        if folded[0]:
            for s in macro.sides:
                assert rules[s] == tuple(reflection.get(v, v) for v in s)
        else:
            active.append(j)
    stride = 3 * repeats
    assert [j // stride for j in active] == list(range(len(macros) // stride))
    ports = source_port_maps(macros, active)
    inverse = {face(large): dict(zip(large, small)) for small, large in ports.items()}
    original = {}
    for small, large in ports.items():
        s = face(large)
        images = dict(zip(s, rules[s]))
        to_small = inverse[face(rules[s])]
        original[small] = tuple(to_small[images[v]] for v in large)
    return tuple(macros[j].turn for j in active), tuple(active), original


def regina_strip(turns, rules):
    macros = strip(turns)
    tri = regina.Triangulation3()
    tetrahedra = [tri.newTetrahedron() for _ in macros]
    slots = defaultdict(list)
    for j, m in enumerate(macros):
        for c in range(4):
            s = face(m.corners[:c] + m.corners[c+1:])
            slots[s].append((j, c))

    def join(a, b, image):
        j, c = a
        k, d = b
        permutation = [d if i == c else macros[k].corners.index(image[v])
                       for i, v in enumerate(macros[j].corners)]
        tetrahedra[j].join(c, tetrahedra[k], regina.Perm4(*permutation))

    for s, sides in slots.items():
        if len(sides) == 2:
            join(*sides, {v: v for v in s})
        else:
            target = face(rules[s])
            if s < target:
                join(sides[0], slots[target][0], dict(zip(s, rules[s])))
    assert tri.isClosed()
    return tri


def check_case(native, order, entry_orders, repeats, masks):
    t = native.size()
    baseline = regina.Triangulation3(native)
    baseline.simplify()
    expected = regina.StandardTriangulation.recognise(baseline).manifold().name()
    macros = strip((0, 1, 2) * (t * repeats))
    anchor = ConeAnchor(macros)
    assert len(anchor.flags) == 36 * t * repeats + 12
    cone_ball = regina_table([row + (i,) for i, row in enumerate(anchor.anchor)])
    assert cone_ball.isBall() and cone_ball.countBoundaryTriangles() == len(anchor.flags)
    signatures = {}
    seen_turns = set()
    checks = 0
    for first in entry_orders:
        turns, original = cut_native_path(native, order, first)
        seen_turns.add(turns)
        for mask in masks:
            active = tuple(3 * (repeats*i + copy) + turn
                           for i, (copy, turn) in enumerate(zip(mask, turns)))
            fourth = anchor.complete(encode(macros, active, original))
            result_turns, result_active, result = decode(macros, repeats, anchor, fourth)
            assert (result_turns, result_active, result) == (turns, active, original)
            assert regina_strip(result_turns, result).isoSig() == native.isoSig()
            if fourth in signatures:
                assert signatures[fourth] == active
                continue
            signatures[fourth] = active
            actual = regina_table([adj + (partner,) for adj, partner in zip(anchor.anchor, fourth)])
            assert actual.isValid() and actual.isClosed() and actual.isOrientable()
            actual.simplify()
            assert actual.homology() == native.homology()
            assert actual.isSphere() == native.isSphere()
            recognised = regina.StandardTriangulation.recognise(actual)
            assert recognised and recognised.manifold().name() == expected
            checks += 1
    assert len(set(signatures.values())) == len(seen_turns) * len(masks)
    return checks


if __name__ == "__main__":
    entries = tuple(permutations(range(3)))
    cases = [(regina.Example3.threeSphere(), [0]),
             (regina.Example3.lens(5, 2), [0]),
             (regina.Example3.sphereBundle(), [0, 1]),
             (regina.Example3.lens(3, 1), [0, 1])]
    for repeats in (1, 2):
        total = 0
        for native, order in cases:
            masks = tuple(product(range(repeats), repeat=native.size()))
            total += check_case(native, order, entries, repeats, masks)
        native = regina.Example3.simplicialSphere()
        masks = ((0,) * 5,) if repeats == 1 else ((0,) * 5, (1,) * 5, (0, 1, 0, 1, 0))
        total += check_case(native, range(5), entries[:2], repeats, masks)
        print(f"{repeats=}: {total} distinct numbered cones checked")
