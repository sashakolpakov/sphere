"""Write a word in a three-sphere using one material source vertex per position."""

from argparse import ArgumentParser
from itertools import groupby
from random import Random

from verify_interleaved_two_hub_reset import R, ring
from verify_matching_writes_through_receipt_links import slot_faces, split_lookup
from verify_nested_pair_register_reset import ed, getface, hub_at, new_pair, point, split, transfer


def prepare(n, g):
    names = [(role, i) for i in range(n) for role in ("left", "source", "right")]
    names.extend(("letter", j) for j in range(g))
    tri = ring(len(names))
    ports = {name: (2*i + 1, 0, 1) for i, name in enumerate(names)}
    active, passive = (0, 2), (0, 3)
    public = ports["letter", 0][:2]
    sources = []
    for i in range(n):
        ends = [(ports["left", i][0] - 1, 2, 3), (ports["right", i][0] + 1, 2, 3)]
        middle, _, _ = split(tri, ends, public)
        material = ports["source", i][:2]
        edges = connecting_edges(tri, middle, active)
        assert len(edges) == 1
        new_pair(tri, edges[0], public, material)
        sources.append(material)
    assert tri.size() == 12*n + 2*g
    return tri, ports, sources, public, active, passive


def connecting_edges(tri, a, b):
    endpoints = {point(tri, *a), point(tri, *b)}
    return [edge for edge in tri.edges()
            if {edge.vertex(i).index() for i in (0, 1)} == endpoints]


def read_sources(tri, ports, sources):
    # A directed flag and choice of start remove the dihedral ambiguity.
    public_cell = ports["letter", 0][0]
    axis = ed(tri, public_cell, 1, 3)
    positions = {point(tri, *src): i for i, src in enumerate(sources)}
    assert len(positions) == len(sources)
    rotation = [point(tri, e.simplex().index(), e.vertices()[2]) for e in axis.embeddings()]
    selected = [positions[v] for v in rotation if v in positions]
    order = [v for v, _ in groupby(selected)]
    if len(order) > 1 and order[0] == order[-1]:
        order.pop()
    assert len(order) == len(sources)
    start = order.index(0)
    n = len(sources)
    assert any(all(order[(start + sign*i) % n] == i for i in range(n)) for sign in (-1, 1))


def read_word(tri, ports, sources, letters, records):
    read_sources(tri, ports, sources)
    axes = {ed(tri, *ports["letter", a]).index() for a in range(letters)}
    assert len(axes) == letters
    connectors = []
    for a in range(letters - 1):
        left = ports["letter", a][0] + 1
        right = left + 1
        connector = ed(tri, left, 2, 3).index()
        assert connector == ed(tri, right, 2, 3).index()
        assert ed(tri, left, 0, 1) == ed(tri, *ports["letter", a])
        assert ed(tri, right, 0, 1) == ed(tri, *ports["letter", a + 1])
        connectors.append(connector)
    assert len(set(connectors)) == len(connectors)
    for receipt, i, symbol in records:
        assert connecting_edges(tri, receipt, sources[i])
        assert getface(tri, ports["letter", symbol], receipt)


def build(word, letters, schedule):
    n = len(word)
    assert n and letters >= 1 and all(0 <= x < letters for x in word)
    assert sorted(schedule) == list(range(n))
    tri, ports, sources, public, active, passive = prepare(n, letters)
    permitted = [public]
    lengths, records = [], []
    for i in schedule:
        symbol = word[i]
        permitted.append(sources[i])
        source = getface(tri, ports["source", i], active)
        left, right = ports["left", i], ports["right", i]
        best = None
        for target in slot_faces(tri, ports["letter", symbol], active):
            trial = R.Triangulation3(tri)
            receipt, shores, length = split_lookup(trial, active, source, target, permitted)
            if best is None or length < best[0]:
                best = length, trial, receipt, shores
        length, tri, receipt, shores = best
        first, second = (hub_at(tri, port, shores) for port in (left, right))
        assert point(tri, *first) != point(tri, *second)
        active, daughters, _ = split(tri, [left, right], passive)
        passive = hub_at(tri, ports["letter", 0], daughters)
        transfer(tri, left, active, first)
        transfer(tri, right, active, second)
        permitted.append(receipt)
        lengths.append(length)
        records.append((receipt, i, symbol))
        read_word(tri, ports, sources, letters, records)
    assert tri.size() == 20*n + 2*letters + 2*sum(lengths)
    assert tri.isSphere()
    return tri.size(), lengths


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("word", nargs="*", type=int, default=[1, 0, 2, 1, 2, 1, 0])
    parser.add_argument("--seed", type=int, help="shuffle the order of the writes")
    args = parser.parse_args()
    if not args.word or min(args.word) < 0:
        parser.error("specify a nonempty word of nonnegative integers")
    jobs = list(range(len(args.word)))
    if args.seed is not None:
        Random(args.seed).shuffle(jobs)
    size, lengths = build(args.word, max(args.word) + 1, jobs)
    print(f"Recovered {args.word} in a sphere of {size} tetrahedra, lookup lengths {lengths}")
