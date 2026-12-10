#!/usr/bin/env python3
"""Exact permutation checks for the different-pairing cheap-bank note.

This does not recognize a 3-manifold. It independently calculates the
two literal end permutation tables and the components/Euler data of
their ribbon maps. No random sampling is used.
"""

import argparse
import itertools
import json
import math
from pathlib import Path


def compose(a, b):
    """a after b."""
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a):
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def power(a, e):
    out = tuple(range(len(a)))
    while e:
        if e & 1:
            out = compose(out, a)
        a = compose(a, a)
        e //= 2
    return out


def cycles(a):
    unseen = set(range(len(a)))
    out = []
    while unseen:
        start = min(unseen)
        cycle = []
        x = start
        while x in unseen:
            unseen.remove(x)
            cycle.append(x)
            x = a[x]
        assert x == start
        out.append(cycle)
    return out


def orbit_partition(*permutations):
    unseen = set(range(len(permutations[0])))
    result = []
    while unseen:
        component = {min(unseen)}
        todo = list(component)
        while todo:
            x = todo.pop()
            for a in permutations:
                if a[x] not in component:
                    component.add(a[x])
                    todo.append(a[x])
        unseen.difference_update(component)
        result.append(component)
    return result


def ribbon_data(a, b):
    """Use rotations a,b and edges their shared labels; faces are ab."""
    ca, cb, cf = cycles(a), cycles(b), cycles(compose(a, b))
    result = []
    for component in orbit_partition(a, b):
        vertices = sum(c[0] in component for c in ca + cb)
        faces = sum(c[0] in component for c in cf)
        edges = len(component)
        numerator = 2 - vertices + edges - faces
        assert numerator >= 0 and numerator % 2 == 0
        result.append({"edges": edges, "vertices": vertices,
                       "boundary_circles": faces,
                       "genus": numerator // 2})
    return result


def full_cycles(k):
    for tail in itertools.permutations(range(1, k)):
        order = (0,) + tail
        result = [0] * k
        for x, y in zip(order, order[1:] + order[:1]):
            result[x] = y
        yield tuple(result)


def stationary(pairing):
    k = len(pairing)
    return tuple(k + pairing[x] for x in range(k)) + tuple(range(k))


def lifted_x(y):
    k = len(y)
    return y + tuple(range(k, 2 * k))


def lifted_e(y):
    k = len(y)
    return tuple(range(k)) + tuple(k + y[x] for x in range(k))


def check_quotient_propagation(p):
    """Check the normal forms u_x=root_j*t^position modulo all t^l_j.

    The proof of presentation equivalence is elimination around each
    cycle in the accompanying note. This checks every displayed
    relation in the resulting normal form and all orbit lengths.
    """
    cc = cycles(p)
    d = math.gcd(*(len(c) for c in cc))
    forms = {}
    for j, cycle in enumerate(cc):
        # cycles() roots the orbit containing 0 at 0.
        root = None if 0 in cycle else j
        for position, x in enumerate(cycle):
            forms[x] = (root, position % d)
    assert forms[0] == (None, 0)
    for x in range(len(p)):
        root, exponent = forms[x]
        assert forms[p[x]] == (root, (exponent + 1) % d)
    return {"free_rank": len(cc) - 1, "cyclic_order": d}


def verify(max_k):
    report = {"scope": "Exact permutation/ribbon arithmetic only; no census",
              "sizes": []}
    for k in range(2, max_k + 1, 2):
        n = k // 2
        alpha = tuple(x ^ 1 for x in range(k))
        beta = tuple((x + 1) % k if x % 2 else (x - 1) % k
                     for x in range(k))
        assert len(orbit_partition(alpha, beta)) == 1
        ca, cb = stationary(alpha), stationary(beta)
        identity = tuple(range(k))
        stats = {"k": k, "full_cycles_checked": 0,
                 "connected_unrotated_top": 0, "root_count": 0,
                 "root_count_formula": 2 ** (n - 1) * math.factorial(n - 1)}
        original_product = compose(ca, cb)
        assert original_product == beta + tuple(k + alpha[x] for x in range(k))
        incoming = ribbon_data(ca, cb)
        assert incoming == [{"edges": 2 * k, "vertices": k,
                             "boundary_circles": k, "genus": 1}]
        for y in full_cycles(k):
            stats["full_cycles_checked"] += 1
            yx, we = lifted_x(y), lifted_e(y)
            assert compose(ca, we) == compose(yx, ca)
            assert compose(cb, we) == compose(yx, cb)
            ap = compose(inverse(yx), compose(ca, yx))
            bp = compose(we, compose(cb, inverse(we)))
            assert compose(ap, bp) == original_product
            top = ribbon_data(ap, bp)
            transformed_pairing = compose(inverse(y), compose(alpha, y))
            assert len(top) == len(orbit_partition(transformed_pairing, beta))
            assert all(component["genus"] == 1 for component in top)
            if len(top) == 1:
                stats["connected_unrotated_top"] += 1
            if power(y, n) != alpha:
                continue
            stats["root_count"] += 1
            assert compose(y, alpha) == compose(alpha, y)
            assert len(top) == 1
            sigma = lifted_e(alpha)
            rotated_b = compose(inverse(sigma), compose(cb, sigma))
            rotated_bp = compose(inverse(sigma), compose(bp, sigma))
            expected = compose(alpha, beta) + tuple(range(k, 2 * k))
            assert compose(ca, rotated_b) == expected
            assert compose(ap, rotated_bp) == expected
            expected_page = [{"edges": 2 * k, "vertices": k,
                              "boundary_circles": k + 2, "genus": 0}]
            assert ribbon_data(ca, rotated_b) == expected_page
            assert ribbon_data(ap, rotated_bp) == expected_page
        assert stats["full_cycles_checked"] == math.factorial(k - 1)
        assert stats["root_count"] == stats["root_count_formula"]
        stats["unrotated_quotient"] = check_quotient_propagation(identity)
        stats["planar_cap_quotient"] = check_quotient_propagation(alpha)
        assert stats["planar_cap_quotient"] == {"free_rank": n - 1,
                                                "cyclic_order": 2}
        report["sizes"].append(stats)
    # Independently test every cycle-size pattern and every root position
    # on up to six sites, not only the paired specializations.
    checked = 0
    for k in range(1, 7):
        for p in itertools.permutations(range(k)):
            check_quotient_propagation(p)
            checked += 1
    report["all_permutation_quotient_checks_through_six"] = checked
    report["passed"] = True
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-k", type=int, default=8)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    assert args.max_k >= 2
    report = verify(args.max_k)
    payload = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(payload)
    print(payload, end="")


if __name__ == "__main__":
    main()
