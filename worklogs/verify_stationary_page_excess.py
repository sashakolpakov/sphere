#!/usr/bin/env python3
"""Exhaust stationary ribbon-page excesses; no manifold recognition.

Uses the literal endpoint tables from verify_paired_four_cycle_banks,
and checks their faces again by walking the two sides of every edge.
"""

import argparse
from collections import Counter
import hashlib
import itertools
import json
import math
from pathlib import Path

import verify_paired_four_cycle_banks as bank


def literal_ribbon(a, b):
    """Walk corners and components of the actual bipartite ribbon graph."""
    n = len(a)
    aa, bb = bank.cycles(a), bank.cycles(b)
    ends = [{}, {}]
    for side, cc in enumerate((aa, bb)):
        offset = 0 if side == 0 else len(aa)
        for j, cycle in enumerate(cc):
            for edge in cycle:
                ends[side][edge] = offset + j
    parent = list(range(len(aa) + len(bb)))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for edge in range(n):
        parent[root(ends[0][edge])] = root(ends[1][edge])
    vertices = Counter(root(x) for x in range(len(parent)))
    edges = Counter(root(ends[0][x]) for x in range(n))
    faces = Counter()
    unseen = set(range(2 * n))
    while unseen:
        start = min(unseen)
        corner = start
        while corner in unseen:
            unseen.remove(corner)
            edge, side = divmod(corner, 2)
            # Cross the edge, then rotate at the vertex reached.
            corner = (2 * b[edge] + 1 if side == 0 else 2 * a[edge])
        assert corner == start
        faces[root(ends[0][start // 2])] += 1
    data = []
    for component, edge_count in edges.items():
        twice_genus = 2 - vertices[component] + edge_count - faces[component]
        assert twice_genus >= 0 and twice_genus % 2 == 0
        data.append({"edges": edge_count, "vertices": vertices[component],
                     "boundary_circles": faces[component],
                     "genus": twice_genus // 2})
    key = lambda item: tuple(item[k] for k in
                             ("edges", "vertices", "boundary_circles", "genus"))
    assert sorted(data, key=key) == sorted(bank.ribbon_data(a, b), key=key)
    return data


def length(p):
    return len(p) - len(bank.cycles(p))


def catalan(n):
    return math.comb(2 * n, n) // (n + 1)


def verify(max_k):
    helper = Path(bank.__file__)
    result = {
        "scope": "Exhaustive permutation and literal ribbon-corner checks; "
                 "no 3-manifold or sphere recognition.",
        "canonical_Y": "Y(x)=x+1 mod k; powers a=0,...,k-1",
        "helper": helper.name,
        "helper_sha256": hashlib.sha256(helper.read_bytes()).hexdigest(),
        "max_k": max_k, "cases": 0, "literal_end_pages": 0,
        "zero_excess_cases": 0, "sizes": [],
    }
    for k in range(1, max_k + 1):
        permutations = list(itertools.permutations(range(k)))
        y = tuple((x + 1) % k for x in range(k))
        yx, we = bank.lifted_x(y), bank.lifted_e(y)
        yi, wi = bank.inverse(yx), bank.inverse(we)
        stationary = {p: bank.stationary(p) for p in permutations}
        atop = {p: bank.compose(yi, bank.compose(stationary[p], yx))
                for p in permutations}
        btop = {p: bank.compose(we, bank.compose(stationary[p], wi))
                for p in permutations}
        size = {"k": k, "permutations": len(permutations), "powers": []}
        for exponent in range(k):
            p = bank.power(y, exponent)
            pi = bank.inverse(p)
            pc = bank.cycles(p)
            d, ell = len(pc), len(pc[0])
            assert all(len(c) == ell for c in pc) and d * ell == k
            sigma = bank.lifted_e(p)
            si = bank.inverse(sigma)
            da = {a: length(a) + length(bank.compose(a, p)) - length(p)
                  for a in permutations}
            db = {b: length(b) + length(bank.compose(pi, b)) - length(p)
                  for b in permutations}
            assert all(x >= 0 and x % 2 == 0 for x in (*da.values(), *db.values()))
            row = {"exponent": exponent, "P": list(p), "d": d,
                   "ell": ell, "cases": 0, "zero_bottom": 0, "zero_top": 0,
                   "catalan_expected": catalan(ell) ** (2 * d),
                   "zero_delta_A": sum(v == 0 for v in da.values()),
                   "zero_delta_B": sum(v == 0 for v in db.values())}
            assert row["zero_delta_A"] == row["zero_delta_B"] == catalan(ell) ** d
            transitions = Counter()
            for beta in permutations:
                bb = bank.compose(si, bank.compose(stationary[beta], sigma))
                bt = bank.compose(si, bank.compose(btop[beta], sigma))
                for alpha in permutations:
                    ab, at = stationary[alpha], atop[alpha]
                    expected_product = bank.compose(pi, beta) + tuple(
                        k + x for x in bank.compose(alpha, p))
                    assert bank.compose(ab, bb) == expected_product
                    assert bank.compose(at, bt) == expected_product
                    bottom, top = literal_ribbon(ab, bb), literal_ribbon(at, bt)
                    hb, ht = len(bottom), len(top)
                    gb = sum(c["genus"] for c in bottom)
                    gt = sum(c["genus"] for c in top)
                    rb, rt = d - hb, d - ht
                    assert rb >= 0 and rt >= 0
                    excess = (da[alpha] + db[beta]) // 2
                    assert rb + gb == rt + gt == excess
                    az = bank.compose(bank.inverse(y), bank.compose(alpha, y))
                    assert hb == len(bank.orbit_partition(alpha, beta, p))
                    assert ht == len(bank.orbit_partition(az, beta, p))
                    zero_b, zero_t = hb == d and gb == 0, ht == d and gt == 0
                    assert zero_b == zero_t == (excess == 0)
                    row["cases"] += 1
                    row["zero_bottom"] += zero_b
                    row["zero_top"] += zero_t
                    transitions[(hb, gb, ht, gt)] += 1
            assert row["cases"] == math.factorial(k) ** 2
            assert row["zero_bottom"] == row["zero_top"] == row["catalan_expected"]
            row["component_genus_transitions"] = [
                {"bottom_h": h, "bottom_g": g, "top_h": hh,
                 "top_g": gg, "count": count}
                for (h, g, hh, gg), count in sorted(transitions.items())]
            result["cases"] += row["cases"]
            result["literal_end_pages"] += 2 * row["cases"]
            result["zero_excess_cases"] += row["zero_bottom"]
            size["powers"].append(row)
        result["sizes"].append(size)
    result["passed"] = True
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-k", type=int, default=4)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    assert args.max_k >= 1
    result = verify(args.max_k)
    payload = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(payload)
    print(json.dumps({key: result[key] for key in
                      ("max_k", "cases", "literal_end_pages",
                       "zero_excess_cases", "passed")}, indent=2))


if __name__ == "__main__":
    main()
