#!/usr/bin/env python3
"""Exact finite checks for the full-cycle weld and three-site symmetric tag.

The all-size construction/proof is separate. This standard-library checker
exhausts full second cycles with the first cycle normalized to (0,...,m-1).
It checks common padding, cycle joining, the subset inverse, bounded rim
load, the isolated consecutive 3-cycle, and recovery after sheet renaming.
For a few small outputs it also enumerates the generated group literally.

Run: python3 -B worklogs/verify_full_cycle_monodromy_weld.py
There are no external fixtures, native-recognition claims, or git actions.
"""

from __future__ import annotations

import argparse
from collections import Counter, deque
from itertools import permutations
import json
from math import factorial
import random


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def compose(p, q):
    """p*q, with q acting first."""
    check(len(p) == len(q), "degree mismatch")
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    out = [0] * len(p)
    check(set(p) == set(range(len(p))), "not a permutation")
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def power(p, exponent):
    check(exponent >= 0, "negative exponent")
    ans = tuple(range(len(p)))
    while exponent:
        if exponent & 1:
            ans = compose(ans, p)
        p = compose(p, p)
        exponent //= 2
    return ans


def cycles(p):
    unseen = set(range(len(p)))
    out = []
    while unseen:
        start = min(unseen)
        row = []
        x = start
        while x in unseen:
            unseen.remove(x)
            row.append(x)
            x = p[x]
        check(x == start, "cycle did not close")
        out.append(tuple(row))
    return tuple(out)


def from_cycle(row, degree=None):
    if degree is None:
        degree = len(row)
    check(bool(row) and len(set(row)) == len(row), "bad cycle row")
    out = list(range(degree))
    for x, y in zip(row, row[1:] + row[:1]):
        out[x] = y
    return tuple(out)


def first_return(p, subset):
    subset = set(subset)
    check(bool(subset), "empty first-return set")
    out = {}
    for x in subset:
        y = p[x]
        steps = 1
        while y not in subset:
            y = p[y]
            steps += 1
            check(steps <= len(p), "orbit misses first-return set")
        out[x] = y
    check(set(out.values()) == subset, "bad first-return permutation")
    return out


def extend_partial(mapping, degree):
    out = list(range(degree))
    for x, y in mapping.items():
        out[x] = y
    inverse(tuple(out))
    return tuple(out)


def cycle_order(p, root):
    row = [root]
    x = p[root]
    while x != root:
        row.append(x)
        check(len(row) <= len(p), "cycle order did not close")
        x = p[x]
    check(len(row) == len(p), "expected a full cycle")
    return tuple(row)


def left_swap(p, x, y):
    """(x y)*p without altering its domain labels."""
    return tuple(y if z == x else x if z == y else z for z in p)


def pad_common(gamma, beta, root=0):
    """Insert fixed-relative sites before root until L is odd and 3∤L."""
    original = len(gamma)
    while len(gamma) % 2 == 0 or len(gamma) % 3 == 0:
        z = len(gamma)
        old_delta = compose(inverse(gamma), beta)
        gamma = left_swap(gamma + (z,), root, z)
        beta = left_swap(beta + (z,), root, z)
        check(compose(inverse(gamma), beta) == old_delta + (z,),
              "common splice changed the old relative permutation")
        check(len(cycles(gamma)) == len(cycles(beta)) == 1,
              "common splice broke fullness")
    check(len(gamma) - original <= 3, "padding exceeded three sites")
    return gamma, beta


def weld(gamma, beta, root=0):
    """Return beta'=C*beta and the selected output set needed by the inverse."""
    n = len(gamma)
    delta = compose(inverse(gamma), beta)
    rows = cycles(delta)
    rank = {x: i for i, x in enumerate(cycle_order(gamma, root))}
    representatives = [min(row, key=rank.__getitem__) for row in rows]
    selected = frozenset(gamma[x] for x in representatives)
    c_map = first_return(beta, selected)
    C = extend_partial(c_map, n)
    new_beta = compose(C, beta)
    joined = compose(inverse(gamma), new_beta)
    check(len(cycles(joined)) == 1, "weld did not join all relative cycles")
    expected_return = {x: C[C[x]] for x in selected}
    check(first_return(new_beta, selected) == expected_return,
          "new first return is not C squared")
    f = len(selected)
    check(len(cycles(new_beta)) == (1 if f % 2 else 2),
          "wrong parity-dependent full-cycle count")
    if f % 2:
        recovered_C = power(extend_partial(expected_return, n), (f + 1) // 2)
        check(recovered_C == C, "odd square-root inverse failed")
        check(compose(inverse(recovered_C), new_beta) == beta,
              "subset inverse did not recover beta")

    # Each proposed new beta edge first follows its old beta edge. At a
    # selected output y it then follows the beta rim from y to C(y).
    # For f>1 those extra segments partition the whole physical rim once.
    beta_load = Counter({x: 1 for x in range(n)})
    identity_load = Counter()
    if f > 1:
        for y in selected:
            x = y
            while True:
                identity_load[x] += 1
                beta_load[x] += 1
                x = beta[x]
                if x in selected:
                    break
            check(x == C[y], "rim segment has the wrong endpoint")
        check(set(identity_load) == set(range(n)) and
              all(v == 1 for v in identity_load.values()),
              "extra rim paths do not partition the rim")
        check(all(v == 2 for v in beta_load.values()), "wrong beta rim load")
    check(max(beta_load.values()) <= 2, "unbounded beta rim load")
    return new_beta, selected, f


def add_symmetric_tag(gamma, beta, root=0):
    """Same-left splice of oppositely oriented 3-cycles."""
    L = len(gamma)
    check(L % 2 == 1 and L % 3 != 0, "ineligible pre-tag degree")
    check(len(cycles(compose(inverse(gamma), beta))) == 1,
          "pre-tag relative permutation is not full")
    a, b, c = L, L + 1, L + 2
    g = left_swap(gamma + (b, c, a), a, root)
    h = left_swap(beta + (c, a, b), a, root)
    check(len(cycles(g)) == len(cycles(h)) == 1, "tag broke full cycles")
    relative = compose(inverse(g), h)
    old_relative = compose(inverse(gamma), beta)
    check(relative == old_relative + (b, c, a), "relative tag table failed")
    isolated = power(relative, L)
    support = {x for x in range(L + 3) if isolated[x] != x}
    check(support == {a, b, c}, "power did not isolate tag")
    check(g[a] == b and g[b] == c and g[c] == root,
          "tag is not consecutive before root")
    check(len(cycles(isolated)) == L + 1, "tag word is not a single 3-cycle")
    # The degree is even, so the full g is odd. Its conjugates of this
    # consecutive 3-cycle generate A_(L+3), proving S_(L+3) all-size.
    check((L + 3) % 2 == 0, "final full cycle is not odd")
    return g, h


def decode(gamma, beta, selected, original_degree):
    """Intrinsic tag/root, recorded subset, then deterministic padding removal."""
    N = len(gamma)
    L = N - 3
    relative = compose(inverse(gamma), beta)
    isolated = power(relative, L)
    tag = {x for x in range(N) if isolated[x] != x}
    check(len(tag) == 3, "decoder did not find three tag sites")
    gi = inverse(gamma)
    starts = [x for x in tag if gi[x] not in tag]
    check(len(starts) == 1, "tag interval has no unique start")
    root = power(gamma, 3)[starts[0]]
    old = set(range(N)) - tag
    gp_map = first_return(gamma, old)
    bp_map = first_return(beta, old)
    gp = extend_partial(gp_map, N)
    bp = extend_partial(bp_map, N)
    check(set(selected) <= old and len(selected) % 2 == 1,
          "invalid selected subset")
    C2 = extend_partial(first_return(bp, selected), N)
    C = power(C2, (len(selected) + 1) // 2)
    beta_pad = compose(inverse(C), bp)
    t = L - original_degree
    check(0 <= t <= 3, "invalid original degree")
    padding = set()
    cursor = root
    gpi = inverse(gp)
    for _ in range(t):
        cursor = gpi[cursor]
        padding.add(cursor)
    source = old - padding
    check(len(source) == original_degree, "padding deletion lost sites")
    return first_return(gp, source), first_return(beta_pad, source), root


def rename(p, names):
    out = [0] * len(p)
    for x, y in enumerate(p):
        out[names[x]] = names[y]
    return tuple(out)


def literal_group_order(generators):
    """Finite BFS; called only in degree at most eight."""
    n = len(generators[0])
    identity = tuple(range(n))
    found = {identity}
    queue = deque([identity])
    while queue:
        p = queue.popleft()
        for q in generators:
            r = compose(p, q)
            if r not in found:
                found.add(r)
                queue.append(r)
    return len(found)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=9,
                        help="exhaust all full second cycles through this size")
    parser.add_argument("--group-checks", type=int, default=5,
                        help="number of literal small symmetric-group checks")
    args = parser.parse_args()
    check(1 <= args.max_n <= 10, "--max-n must be between 1 and 10")
    check(args.group_checks >= 0, "negative group-check count")
    total = 0
    parity = Counter()
    padding_histogram = Counter()
    by_n = {}
    group_checks = []
    renamed_checks = 0
    rng = random.Random(20261209)
    checked_groups = set()

    for n in range(1, args.max_n + 1):
        gamma = from_cycle(tuple(range(n)))
        count = 0
        for tail in permutations(range(1, n)):
            beta = from_cycle((0,) + tail)
            # The unpadded check also verifies why even f is not acceptable.
            _, _, f0 = weld(gamma, beta)
            parity["odd" if f0 % 2 else "even"] += 1
            gp, bp = pad_common(gamma, beta)
            padding_histogram[len(gp) - n] += 1
            welded, selected, _ = weld(gp, bp)
            tagged_g, tagged_b = add_symmetric_tag(gp, welded)
            recovered_g, recovered_b, root = decode(
                tagged_g, tagged_b, selected, n)
            check(recovered_g == dict(enumerate(gamma)), "gamma recovery failed")
            check(recovered_b == dict(enumerate(beta)), "beta recovery failed")
            check(root == 0, "intrinsic root recovery failed")

            if count in (0, 1) or count == factorial(n - 1) - 1:
                names = list(range(len(tagged_g)))
                rng.shuffle(names)
                rg, rb, rr = decode(rename(tagged_g, names),
                                    rename(tagged_b, names),
                                    {names[x] for x in selected}, n)
                check(rg == {names[x]: names[y] for x, y in enumerate(gamma)},
                      "gamma recovery after renaming failed")
                check(rb == {names[x]: names[y] for x, y in enumerate(beta)},
                      "beta recovery after renaming failed")
                check(rr == names[0], "root changed under sheet renaming")
                renamed_checks += 1

            key = (tagged_g, tagged_b)
            if (len(group_checks) < args.group_checks and len(tagged_g) <= 8
                    and key not in checked_groups):
                order = literal_group_order(key)
                check(order == factorial(len(tagged_g)), "generated group is not S_N")
                checked_groups.add(key)
                group_checks.append({"source_degree": n,
                                     "degree": len(tagged_g), "order": order})
            count += 1
            total += 1
        check(count == factorial(n - 1), "full-cycle enumeration was incomplete")
        by_n[n] = count

    print(json.dumps({
        "status": "passed",
        "scope": "finite exact permutations and load counts; geometry is proved separately",
        "exhaustive_full_cycle_pairs": total,
        "source_counts_by_degree": by_n,
        "unpadded_relative_cycle_parity": dict(parity),
        "padding_histogram": dict(sorted(padding_histogram.items())),
        "sheet_renaming_checks": renamed_checks,
        "literal_group_checks": group_checks,
        "all_size_group_argument": "isolated consecutive 3-cycle plus an even-degree full cycle",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
