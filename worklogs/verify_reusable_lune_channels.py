"""Certify repeated use of loop-free tetrahedra and opposite high-degree edges."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction

from verify_multivertex_native_sphere_rate import load_profiles, profile_mass, two_vertex_floor
from verify_slit_word_census_rate import read_rows
from verify_unrestricted_child_sphere_rate import native_mass_bound, one_vertex_stock


def tail_weight(k, degree):
    # Count high daughters only, leaving all degree-one through three marks free.
    if k == 1:
        return 0

    def interval(t):
        return Fraction((t - k) * (t + 1 - k), t + 1) if t > k else 0
    return degree * (interval(degree) + sum(interval(t) for t in range(1, degree - 2)))


def stock_counts(census, cutoff, input_floors=None):
    counts = one_vertex_stock(census, cutoff, with_native_moves=True, with_marked_moments=True)
    if input_floors is not None:
        for size, floor in input_floors.items():
            counts[size] = max(counts[size], floor)
    centres, pachners, free_cells = {}, {}, {}
    moment_orders = range(1, 13)
    tangents = {}
    for k in moment_orders:
        supports = []
        for b in range(1, 22):
            y = tail_weight(k, b)
            slope = tail_weight(k, b + 1) - y
            intercept = y - b * slope
            surplus = [tail_weight(k, d) - slope * d - intercept for d in (1, 2, 3)]
            assert min(surplus) >= 0
            supports.append((slope, intercept, surplus))
        tangents[k] = supports

    def low_marks(n):
        return 6 * counts.get(n - 2, 0), centres.get(n, 0), pachners.get(n, 0)

    def old_tail(n, k):
        if n < 1:
            return 0
        best = 0
        marked = low_marks(n)
        for slope, intercept, surplus in tangents[k]:
            base = slope * 6 * n + intercept * (n + 1)
            if base >= 0:
                best = max(best, base * Fraction(counts[n], n)
                           + sum(x * y for x, y in zip(surplus, marked)))
        return best

    for total in range(2, cutoff + 1):
        n = total - 2
        pachners[total] = counts[total - 1] + free_cells.get(total - 1, 0) if total >= 3 else 0
        if n < 1:
            continue
        marked = low_marks(n)
        mass = Fraction(counts[n], n)
        centre_bound = free_bound = 0
        for k in moment_orders:
            base = (2 * k + 1) * 6 * n - k * (k + 1) * (n + 1)
            used = sum((d - k) * (d - k - 1) * val for d, val in zip((1, 2, 3), marked))
            used += old_tail(n - 2, k)
            # Apart from the two ordinary loop-free credits, every clean
            # directed old interval supplies an extra half tetrahedron.
            for long_bonus in (False, True):
                linear = base + (base - 9 * 6 * n if long_bonus else 0)
                if linear >= 0:
                    bonus = used if long_bonus else 0
                    free_bound = max(free_bound, (linear * mass + used + bonus) / 2)
            if base + 6 * n >= 0:
                centre_bound = max(centre_bound, ((base + 6 * n) * mass + used) / 2)
        centre_bound += 2 * marked[0]
        centres[total] = centre_bound
        free_cells[total] = free_bound
        if n >= 2:
            free_cells[total] += Fraction(3, 2) * (counts[n] + free_cells.get(n, 0))
        new = 6 * counts[n] + centre_bound + pachners[total]
        counts[total] = max(counts[total], -(-new.numerator // new.denominator))
    return counts


def library():
    census = {(int(r["n"]), r["scope"]): r for r in read_rows("sphere_census_counts.csv", ",")}
    return stock_counts(census, 75), load_profiles(), two_vertex_floor(census)


def difference(q, u, data, upper=False):
    stock, profiles, coarse = data
    z = 1 / q
    return (native_mass_bound(z, u, stock, 8, True, upper)
            + profile_mass(z, u, profiles, upper, coarse) - u)


def certify(q_text, centre_text, spacing_text, data=None):
    q, centre, h = map(Fraction, (q_text, centre_text, spacing_text))
    if data is None:
        data = library()
    points = [centre + j * h for j in (-2, -1, 1, 2)]
    lo = [difference(q, x, data) for x in points]
    hi = [difference(q, x, data, True) for x in points]
    if not all(a <= b for a, b in zip(lo, hi)):
        raise ArithmeticError("invalid rational enclosure")
    if not (hi[1] < lo[0] and lo[3] > hi[2]):
        raise ArithmeticError("secants do not enclose the minimum")
    left = (lo[1] - hi[0]) / h
    right = (hi[3] - lo[2]) / h
    margin = min(lo[0], lo[3], lo[1] + left * 3 * h, lo[2] - right * 3 * h)
    if margin <= 0:
        raise ArithmeticError("global convex lower bound is nonpositive")
    print(f"Unrestricted growth rate > {q_text}, rigorous margin > {float(margin):.5g}")
    print("One-vertex flagged counts at sizes 11 to 14:", [data[0][j] for j in range(11, 15)])


def census_check():
    from verify_all_vertex_preserving_move_counts import R, opposite, peel_lune
    sizes = Counter()
    moments, cells, folds, small, nonloop = (Counter() for _ in range(5))
    side_weights, covered_high = Counter(), Counter()
    for n in range(1, 6):
        def gluing(perms):
            t = perms.triangulate()
            if t.countVertices() != 1 or not t.isSphere():
                return
            sizes[n] += 1
            mass = Fraction(1, len(t.findAllIsomorphisms(t)))
            fold_pairs = 0
            for f in t.triangles():
                mult = Counter(f.edge(j).index() for j in range(3))
                fold_pairs += sum(v * (v - 1) // 2 for v in mult.values())
            good = sum(all(cell.adjacentTetrahedron(f) != cell for f in range(4))
                       for cell in t.tetrahedra())
            legal_leaves = sum(e.degree() == 1 and opposite(e).degree() == 2
                               and t.has20(opposite(e)) for e in t.edges())
            assert fold_pairs >= 2 * legal_leaves
            cells[n] += good * mass
            folds[n] += fold_pairs * mass
            small[n] += legal_leaves * mass
            nonloop[n] += sum(f.front().simplex() != f.back().simplex() for f in t.triangles()) * mass
            ds = [e.degree() for e in t.edges()]
            moments[n] += mass * sum(d * d + d * max(0, d - 9) for d in ds) / 2
            for k in range(2, 13):
                side_weights[n, k] += mass * sum(tail_weight(k, d) for d in ds)
                covered_high[n, k] += mass * sum((d-k)*(d-k-1) for d in ds if d >= 4)
            for e in t.edges():
                if e.degree() != 2 or not t.has20(e):
                    continue
                born = {x.simplex().index() for x in e.embeddings()}
                assert len(born) == 2
                ends = []
                for x in e.embeddings():
                    p = x.vertices()
                    end = x.simplex().edge(R.Edge3.edgeNumber[p[2]][p[3]])
                    ends.append(sum(y.simplex().index() not in born for y in end.embeddings()))
                src = R.Triangulation3(t)
                pair = peel_lune(src, src.edge(e.index()))
                if pair[0] == pair[1] or pair[0][0] != pair[1][0]:
                    f, j = pair[0]
                    assert sum(ends) == src.triangle(f).edge(j).degree()
                    assert (min(ends) == 0) == (pair[0] == pair[1])

        def pairing(facets, automorphisms):
            R.GluingPermSearcher3.findAllPerms(
                facets, automorphisms, True, True, R.Flags_CensusPurge(), gluing)
        R.FacetPairing3.findAllPairings(n, R.BoolSet(False), 0, pairing)
        if n >= 3:
            assert cells[n] >= moments[n-2] + Fraction(3, 2) * nonloop[n-2]
            for k in range(2, 13):
                assert covered_high[n, k] >= side_weights[n-2, k]
    print("All one-vertex sphere types checked through five tetrahedra:", dict(sizes))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--census", action="store_true")
    if parser.parse_args().census:
        census_check()
    certify("9.40015720", "0.47346911", "0.0000015")
