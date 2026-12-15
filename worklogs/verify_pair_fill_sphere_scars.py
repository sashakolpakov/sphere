"""Construct paired finite resets and check the small cut spheres and both register reads."""

from argparse import ArgumentParser
from collections import defaultdict
from itertools import combinations, product
from random import Random

from verify_bulk_meridian_transfer import R, at, between, graph_cap, pages, reading, reference_bulk
from verify_matching_writes_along_two_face_bridges import attach, cut, ed, point


def common_cells(tri, permutation, hub, remaining):
    q, h, d, _, data = reading(tri, permutation)
    x = at(tri, hub)
    left, right = list(pages(tri, q, x, h)), list(pages(tri, q, x, d))
    portals = {rim: (a, b) for a, b, rim, _ in pages(tri, q, h, d)}
    cells = defaultdict(set)
    for i in remaining:
        a, b = portals[data[i]]
        for (port, aa, xh, _), (port2, bb, xd, _) in product(left, right):
            if (port, a, b) == (port2, aa, bb):
                cells[port, xh, xd].add(i)
    return cells


def collapse_hubs(tri, x, y):
    edge, = between(tri, x, y)
    if not tri.hasCollapseEdge(edge):
        return None
    removed = {emb.simplex().index() for emb in edge.embeddings()}
    tip = next(emb for emb in tri.vertex(y).embeddings() if emb.simplex().index() not in removed)
    new = (tip.simplex().index() - sum(i < tip.simplex().index() for i in removed), tip.vertex())
    assert tri.collapseEdge(edge)
    return new


def theta_transfers(tri, permutation, hub, label, cell):
    q, h, d, _, data = reading(tri, permutation)
    x = at(tri, hub)
    first, second = [z for z in pages(tri, q, h, d) if z[2] == data[label]]
    assert first[:2] == second[:2]
    port, xh, xd = cell
    arms = []
    for endpoint, direction, compact in ((h, first[0], xh), (d, first[1], xd)):
        arms.append([f for a, b, rim, f in pages(tri, q, x, endpoint)
                     if (a, b, rim) == (port, direction, compact)])
    for left, right in product(*arms):
        trial = R.Triangulation3(tri)
        cells = graph_cap(trial, [first[3], second[3], left, right])
        y = at(trial, (cells[0][0], 3))
        if trial.vertex(y).buildLink().eulerChar() == 0:
            yield trial, x, y


def six_face_transfer(tri, flags):
    """Cut two theta graphs on the opposite tips of a common true QX edge."""
    start = tri.size()
    shores = cut(tri, flags)
    sectors = defaultdict(list)
    for j, banks in enumerate(shores):
        for side, ((cell, _), perm) in enumerate(banks):
            for opposite in range(3):
                if j < 4 and opposite == 2:
                    continue  # Each separate compact-rim page joins its two banks.
                b, c = [v for v in range(3) if v != opposite]
                edge = ed(tri, cell, perm[b], perm[c]).index()
                corners = {point(tri, cell, perm[k]): k for k in (b, c)}
                sectors[edge].append((start + 2 * j + side, opposite, corners))
    tri.newTetrahedra(12)
    for j, banks in enumerate(shores):
        for side, (old, perm) in enumerate(banks):
            attach(tri, (start + 2 * j + side, 3), old, perm)
        if j < 4:
            attach(tri, (start + 2 * j, 2), (start + 2 * j + 1, 2), range(4))
    for flags_at_edge in sectors.values():
        (a, u, first), (b, v, second) = flags_at_edge
        perm = {3: 3, u: v, **{first[name]: second[name] for name in first}}
        attach(tri, (a, u), (b, v), [perm[k] for k in range(4)])
    assert tri.isValid() and tri.isOrientable()
    return at(tri, (start, 3))


def pair_charts(tri, permutation, hub, i, j):
    q, h, d, _, data = reading(tri, permutation)
    x = at(tri, hub)
    old = [f for f in pages(tri, x, h, d) if f[2] == data[i]]
    fresh = [f for f in pages(tri, q, h, d) if f[2] == data[j]]
    a, b = fresh[0][:2]
    for left, right in combinations(old, 2):
        if left[:2] != right[:2]:
            continue
        for hs, ds in product(pages(tri, q, x, h), pages(tri, q, x, d)):
            if (hs[0], hs[1], ds[1], hs[2], ds[2]) != (ds[0], a, b, *left[:2]):
                continue
            trial = R.Triangulation3(tri)
            y = six_face_transfer(trial, [left[3], right[3], fresh[0][3], fresh[1][3], hs[3], ds[3]])
            if trial.vertex(x).buildLink().eulerChar() == 2 and trial.vertex(y).buildLink().eulerChar() == -2:
                yield trial, x, y


def lower_pair(tri, permutation, hub, i, j, cell):
    for lifted, x, y in theta_transfers(tri, permutation, hub, i, cell):
        toral_hub = collapse_hubs(lifted, x, y)
        if toral_hub is None:
            continue
        for chart, old, new in pair_charts(lifted, permutation, toral_hub, i, j):
            _, h, d, _, _ = reading(chart, permutation)
            def choices(state):
                rims = {state.tetrahedron(12 * k + 1).edge(2, 3).index() for k in (i, j)}
                bank = [f for f in pages(state, new, h, d) if f[2] in rims]
                return [(f[3], g[3]) for f, g in combinations(bank, 2)
                        if f[2] != g[2] and f[:2] == g[:2]]
            for first in choices(chart):
                torus = R.Triangulation3(chart)
                graph_cap(torus, first)
                if torus.vertex(new).buildLink().eulerChar() != 0:
                    continue
                for second in choices(torus):
                    result = R.Triangulation3(torus)
                    graph_cap(result, second)
                    if result.vertex(new).buildLink().eulerChar() != 2:
                        continue
                    hub_flag = collapse_hubs(result, old, new)
                    if hub_flag is not None:
                        return result, hub_flag
    return None


def lower_single(tri, permutation, hub, i, cell):
    for trial, x, y in theta_transfers(tri, permutation, hub, i, cell):
        _, h, d, _, data = reading(trial, permutation)
        faces = [f for _, _, rim, f in pages(trial, y, h, d) if rim == data[i]]
        assert len(faces) == 2
        graph_cap(trial, faces)
        if trial.vertex(y).buildLink().eulerChar() != 2:
            continue
        flag = collapse_hubs(trial, x, y)
        if flag is not None:
            return trial, flag
    raise AssertionError("singleton had no finite reset")


def verify_scars(tri, permutation, hub, jobs):
    q, h, d, _, data = reading(tri, permutation)
    x = at(tri, hub)
    labels = {rim: i for i, rim in enumerate(data)}
    found = defaultdict(list)
    assert len(between(tri, q, x)) == 1
    for tip in tri.vertices():
        z = tip.index()
        if z in (q, x, h, d) or tip.degree() != 4:
            continue
        petals = between(tri, z, x)
        if not petals:
            continue
        assert len(petals) == 2
        faces = [g for g in pages(tri, z, h, d) if g[2] in labels]
        assert len(faces) == 2 and faces[0][:2] == faces[1][:2]
        tag = tuple(sorted(set(labels[g[2]] for g in faces)))
        found[tag].append(z)
        # Each incident tetrahedron is one side of the surface disk. Its
        # pole direction is one of the two petals; each side has both pages.
        sides = defaultdict(set)
        for emb in tip.embeddings():
            tet = emb.simplex()
            corners = {tet.vertex(c).index(): c for c in range(4)}
            assert set(corners) == {x, z, h, d}
            side = tet.edge(corners[x], corners[z]).index()
            face = tet.triangle(corners[x]).index()
            sides[side].add(face)
        assert set(sides) == {edge.index() for edge in petals}
        assert len(sides) == 2 and all(len(ls) == 2 for ls in sides.values())
        assert len(set.intersection(*sides.values())) == 2
    assert set(found) == set(jobs)
    assert all(len(tips) == len(job) for job, tips in found.items())

    # The final generating-subcomplex proof uses single-occurrence Q and X.
    # Every new cell has a marked hub or pole or is part of one private cap.
    n = len(permutation)
    tips = {z for zs in found.values() for z in zs}
    for cell in tri.tetrahedra():
        vertices = [cell.vertex(i).index() for i in range(4)]
        assert vertices.count(q) <= 1 and vertices.count(x) <= 1
        if cell.index() >= 24 * n:
            assert q in vertices or x in vertices
            assert set(vertices) <= {q, x, h, d} | tips
            assert len(set(vertices) & tips) <= 1
    assert tri.isClosed() and not tri.isIdeal() and tri.isValid() and tri.isOrientable()
    assert tri.homology().rank() == len(jobs) and tri.homology().countInvariantFactors() == 0


def verify(n, seed, recognise):
    permutation = list(range(n))
    Random(seed).shuffle(permutation)
    tri = reference_bulk(permutation)
    q, h, d, ref, _ = reading(tri, permutation)
    first = next(f for _, _, rim, f in pages(tri, q, h, d) if rim == ref)
    cells = graph_cap(tri, [first])
    hub = cells[0][0], 3
    remaining, jobs = set(range(n)), []
    while remaining:
        common = common_cells(tri, permutation, hub, remaining)
        assert set.union(*common.values()) == remaining
        result = None
        for cell, members in sorted(common.items(), key=lambda item: -len(item[1])):
            for i, j in combinations(sorted(members), 2):
                result = lower_pair(tri, permutation, hub, i, j, cell)
                if result is not None:
                    job = (i, j)
                    break
            if result is not None:
                break
        if result is None:
            i = min(remaining)
            cell = next(key for key, members in common.items() if i in members)
            result = lower_single(tri, permutation, hub, i, cell)
            job = (i,)
        tri, hub = result
        jobs.append(job)
        remaining.difference_update(job)
        q, _, _, _, _ = reading(tri, permutation)
        assert tri.vertex(q).buildLink().eulerChar() == 2 - 2 * len(remaining)
        assert tri.size() == 24 * n + 2 + 8 * (n - len(remaining))
    verify_scars(tri, permutation, hub, jobs)
    if recognise:
        test = R.Triangulation3(tri)
        test.simplify()
        terms = test.summands()
        assert len(terms) == len(jobs)
        assert all(m.isOrientable() and m.homology().rank() == 1 and not m.isIrreducible() for m in terms)
    return jobs, tri.size()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=5)
    parser.add_argument("--seed", type=int, default=23)
    parser.add_argument("--recognise", action="store_true")
    args = parser.parse_args()
    if args.width < 3:
        parser.error("width must be at least three")
    jobs, size = verify(args.width, args.seed, args.recognise)
    print(f"{jobs} in {size} tetrahedra; verified {len(jobs)} cut spheres")
