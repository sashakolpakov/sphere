"""Check both numerical reads and the residual handlebody in a two-window packet."""

import argparse
from collections import defaultdict
from itertools import combinations

from verify_coidentifying_cohort_tips import between
from verify_folding_an_embedded_bigon import R, fold_bigon
from verify_matching_writes_along_two_face_bridges import cap, triangle_flag
from verify_two_active_rails_with_named_stations import angular_faces


class Stock:
    def __init__(self, permutation):
        size = len(permutation)
        assert size >= 2 and sorted(permutation) == list(range(size))
        sequence = []
        for i in range(size):
            sequence.extend([("b", i, 0), ("a", i, 0), ("b", i, 1)])
        sequence.extend(("a", permutation.index(j), 1) for j in range(size))
        slot = {label: j for j, label in enumerate(sequence)}
        self.tri = R.Triangulation3()
        self.panels = defaultdict(list)
        self.corners = {}
        boundary = {}

        def glue(first, second):
            a, f = first
            b, g = second
            aa, bb = self.corners[a], self.corners[b]
            perm = R.Perm4(*(g if j == f else bb.index(aa[j]) for j in range(4)))
            self.tri.tetrahedron(a).join(f, self.tri.tetrahedron(b), perm)

        for kind in "ab":
            for i in range(size):
                unmatched = {}
                for w in range(2):
                    pos = slot[kind, i, w]
                    for sign in (-1, 1):
                        left = sequence[(pos - (sign < 0)) % len(sequence)]
                        halves = ("QVD", "VUD") if left[2] == 0 else ("QVU", "QUD")
                        for corner in halves:
                            c = self.tri.newTetrahedron().index()
                            self.corners[c] = corner + "x"
                            self.panels[kind, i, w, sign].append(c)
                            boundary[pos, sign, corner] = (c, 3)
                            for f in range(3):
                                edge = "".join(sorted(corner[:f] + corner[f + 1:]))
                                if edge == "DQ":
                                    address = (edge, (w, sign) in ((0, 1), (1, -1)))
                                elif edge in ("QV", "UV", "DU"):
                                    address = (edge, w)
                                else:
                                    address = (edge, w, sign)
                                if address in unmatched:
                                    glue(unmatched.pop(address), (c, f))
                                else:
                                    unmatched[address] = (c, f)
                assert not unmatched
        for (j, sign, corner), face in boundary.items():
            if sign == 1:
                glue(face, boundary[(j + 1) % len(sequence), -1, corner])
        assert self.tri.isValid() and self.tri.isOrientable()
        for i in range(size):
            panels = [self.flag("a", i, 0, sign, "DVU") for sign in (-1, 1)]
            fold_bigon(self.tri, panels, self.pole("D"), self.pole("V"))
            assert self.edge("b", i, 0, 1, "DV") == self.edge("b", i, 1, -1, "DV")
        assert self.tri.size() == 24 * size

    def flag(self, kind, i, w, sign, names):
        for c in self.panels[kind, i, w, sign]:
            s = self.corners[c]
            if set(names) <= set(s):
                if len(names) == 3:
                    return c, next(j for j in range(4) if s[j] not in names)
                return c, tuple(s.index(v) for v in names)
        raise ValueError((kind, i, w, sign, names))

    def edge(self, kind, i, w, sign, names):
        c, ab = self.flag(kind, i, w, sign, names)
        return self.tri.tetrahedron(c).edge(*ab)

    def tip(self, kind, i, w, names):
        c, _ = self.flag(kind, i, w, 1, names)
        return self.tri.tetrahedron(c).vertex(3).index()

    def pole(self, name):
        c = next(c for c, names in self.corners.items() if name in names)
        return self.tri.tetrahedron(c).vertex(self.corners[c].index(name)).index()

    def arm(self, kind, i, w, sign, pole):
        c, f = self.flag(kind, i, w, sign, pole + "Vx")
        tet = self.tri.tetrahedron(c)
        points = [tet.vertex(self.corners[c].index(z)).index() for z in ("V", "x", pole)]
        return triangle_flag(tet.triangle(f), points)


def qv_faces(stock):
    """Rows are (QV direction, Qtip direction, Vtip edge, original face id)."""
    groups = defaultdict(list)
    q, v = stock.pole("Q"), stock.pole("V")
    for face in stock.tri.triangles():
        corners = [face.vertex(j).index() for j in range(3)]
        if len(set(corners)) != 3 or {q, v} - set(corners):
            continue
        iq, iv = corners.index(q), corners.index(v)
        i = 3 - iq - iv
        groups[corners[i]].append((face.edge(i).index(), face.edge(iv).index(),
                                   face.edge(iq).index(), face.index()))
    return groups


def bridge(stock, group, src, dst, centres):
    """Match the Qtip direction. Its two compact Vtip edges may differ."""
    best = None
    for centre, rows in group.items():
        if centre not in centres:
            continue
        by_q = defaultdict(list)
        for row in rows:
            by_q[row[1]].append(row)
        for candidates in by_q.values():
            for a, b in combinations(candidates, 2):
                if a[0] == dst:
                    a, b = b, a
                if (a[0], b[0]) == (src, dst):
                    best = centre, a[3], b[3]
    if best is None:
        return []
    centre, f0, f1 = best
    poles = stock.pole("V"), centre, stock.pole("Q")
    return [triangle_flag(stock.tri.triangle(f), poles) for f in (f0, f1)]


def wheel_faces(edge):
    return [em.simplex().triangle(em.vertices()[3]).index() for em in edge.embeddings()]


def meridian_pocket(stock, i, receipt, group):
    """Find the real two-face meridian whose protected interval has 9 sectors."""
    source = stock.edge("a", i, 0, 1, "QV").index()
    target = stock.edge("a", i, 1, 1, "QV").index()
    rows = group[stock.tip("a", i, 0, "QVx")]
    receive = {q for v, q, _, _ in rows if v == target}
    candidates = {f for v, q, _, f in rows if v == source and q in receive}
    assert candidates and source != target
    banks = [r for r in group[receipt] if r[0] == source]
    wheel = wheel_faces(stock.tri.edge(source))
    for a, b in combinations(banks, 2):
        if a[1:3] != b[1:3]:
            continue
        ia, ib = wheel.index(a[3]), wheel.index(b[3])
        for start, end in ((ia, ib), (ib, ia)):
            inside = {wheel[(start + j) % len(wheel)]
                      for j in range(1, (end - start) % len(wheel))}
            if len(inside) == 9 and candidates <= inside:
                return source, inside
    raise AssertionError(("missing nine-sector meridian", i))


def cyclic(order):
    versions = [w[i:] + w[:i] for w in (order, order[::-1]) for i in range(len(w))]
    return min(versions)


def verify(permutation, one_hop, recognise):
    n = len(permutation)
    stock = Stock(permutation)
    t = stock.tri
    logged, stamps, missed = [], [], []
    for i in range(n):
        src, dst = [stock.edge("a", i, w, 1, "QV").index() for w in (0, 1)]
        extra = []
        if src != dst and one_hop:
            centres = {t.tetrahedron(c).vertex(3).index() for c in logged}
            extra = bridge(stock, qv_faces(stock), src, dst, centres)
        if src != dst and not extra:
            missed.append(i)
        polar = [stock.arm("a", i, w, 1, "Q") for w in (0, 1)]
        polar.append(stock.arm("b", i, 0, 1, "Q"))
        a = cap(t, polar + extra, require_sphere=False)
        b = cap(t, [stock.arm("b", i, 0, 1, "D"), stock.arm("b", i, 1, -1, "D")],
                require_sphere=False)
        disk = [(a[2][0], 3), stock.flag("b", i, 1, 1, "QVx")] + [(c, 2) for c, _ in b]
        fold_bigon(t, disk, stock.pole("Q"), stock.pole("V"))
        logged.append(a[0][0])
        z = t.tetrahedron(a[0][0]).vertex(3).index()
        target_edge = stock.edge("a", i, 1, 1, "Vx")
        rail = stock.edge("a", i, 1, 1, "VU")
        u = next(rail.vertex(k).index() for k in (0, 1) if rail.vertex(k).index() != stock.pole("V"))
        first = angular_faces(target_edge, u)[0]
        second = angular_faces(target_edge, z)[0]
        stamps.append(t.size())
        assert t.zeroTwoMove(*first, *second)
    centres = [t.tetrahedron(c).vertex(3).index() for c in logged]
    assert len(set(centres)) == n
    rail = stock.edge("a", 0, 1, 1, "VU")
    cells = [em.simplex().index() for em in rail.embeddings()]
    source_order, target_order = {}, {}
    for i, z in enumerate(centres):
        source_tip = stock.tip("b", i, 0, "VUx")
        assert [zz for zz in centres if between(t, source_tip, zz)] == [z]
        src, _ = stock.flag("b", i, 0, 1, "VUx")
        assert stock.edge("b", i, 0, 1, "VU") == rail and src in cells
        assert stamps[i] in cells and z in [t.tetrahedron(stamps[i]).vertex(k).index()
                                             for k in range(4)]
        source_order[src] = i
        target_order[stamps[i]] = i
    assert cyclic([source_order[c] for c in cells if c in source_order]) == cyclic(list(range(n)))
    assert cyclic([target_order[c] for c in cells if c in target_order]) == cyclic(
        [permutation.index(j) for j in range(n)])
    genera = sorted((2 - v.linkEulerChar()) // 2 for v in t.vertices() if v.isIdeal())
    assert genera == ([len(missed)] if missed else [])
    if not one_hop:
        seen = defaultdict(set)
        faces = qv_faces(stock)
        for i in missed:
            v, inside = meridian_pocket(stock, i, centres[i], faces)
            assert seen[v].isdisjoint(inside)
            seen[v].update(inside)
    if recognise:
        reduced = R.Triangulation3(t)
        reduced.simplify()
        if missed:
            assert reduced.recogniseHandlebody() == len(missed)
        else:
            assert reduced.isSphere()
    return t.size(), len(missed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int, nargs="*", default=[3, 0, 6, 1, 7, 4, 5, 2])
    parser.add_argument("--recognise", action="store_true")
    args = parser.parse_args()
    for with_bridge in (False, True):
        size, genus = verify(args.order, with_bridge, args.recognise)
        print(f"one-hop={with_bridge}, tetrahedra={size}, recorded={len(args.order)}, genus={genus}")
