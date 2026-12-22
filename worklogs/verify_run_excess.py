"""Check the excess bound on pairs of Schreier arrows for both types of cut."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_ordinary_runs import parts
from verify_paired_forest_mother import decode
from verify_two_hub_rotations import c, cyc, inv, mul


def trial(t, H, cuts, stats, rng):
    if not cuts:
        return
    n = len(t)
    v = inv(t)
    sites = set(range(n))
    fixed = {i for i in sites if H[i] in (i, t[i])}
    omit = {i if H[i] != t[i] else t[i] for i in cuts}
    assert len(omit) == len(cuts) and not fixed & omit
    A = [(4 * t[i], 4 * H[i] + 1) for i in range(n)]
    B = [(4 * v[i] + 2, 4 * v[H[i]] + 3) for i in range(n)]

    def slots(I):
        return {e for i in I for e in (A[i], B[i])}

    def comp(I):
        return parts(n, [(a // 4, b // 4) for a, b in slots(I)])

    internal = [(i, t[i]) for i in sites - cuts]
    segments = parts(n, internal)
    pieces = parts(n, [(i, j) for i, j in internal if H[i] == i or H[j] == t[j]])
    assert pieces == comp(fixed)
    counts = {D: sum(U <= D for U in pieces) for D in segments}
    order = list(sites - omit - fixed)
    rng.shuffle(order)
    known = fixed.copy()
    m = len(pieces)
    for i in order:
        assert i not in cuts and v[i] not in cuts and v[H[i]] not in cuts
        if len(comp(known | {i})) == m - 2:
            known.add(i)
            m -= 2
    chosen = known - fixed

    groups = parts(n, internal + [(i, H[i]) for i in chosen])
    for G in groups:
        q = sum(D <= G for D in segments)
        j = len(chosen & G)
        e = sum(max(0, k - 2) for D, k in counts.items() if D <= G)
        assert 0 <= j - q + 1 <= (e + 1) // 2
        stats["local permutations"] += j - q + 1
    blocks = {i: U for U in comp(known) for i in U}
    local = {
        e for e in slots(sites - known - omit) if blocks[e[0] // 4] == blocks[e[1] // 4]
    }
    decode(n, slots(known), local)
    for a, b in local:
        i, j = (v[a // 4], b // 4) if a % 4 == 0 else (t[a // 4], t[b // 4])
        assert H[i] == j
        known.add(i)
    assert groups == comp(known)
    stats["mixed selections"] += 1
    stats["disconnected"] += len(groups) > 1


def main():
    from verify_registration_blocks import rank

    stats = Counter()
    rng = Random(218)
    for n in range(3, 8):
        t = cyc(n, tuple(range(n)))
        v = inv(t)
        for H in permutations(range(n)):
            if c(H) + c(mul(v, H)) + c(mul(t, H, v, v, H)) != n + 2:
                continue
            if rank((1 << i) ^ (1 << t[i]) ^ (1 << H[i]) for i in range(n)) != n:
                continue
            F = {i for i in range(n) if H[i] != i and H[t[i]] == t[i]}
            P = {i for i in range(n) if H[i] == t[i] and H[t[i]] != t[t[i]]}
            for cuts in (F, P, F | P, {i for i in F | P if rng.randrange(2)}):
                trial(t, H, cuts, stats, rng)
    assert min(stats.values()) > 0
    print(stats)


if __name__ == "__main__":
    main()
