"""Check the reversed binary difference and the good-cycle/segment incidence code."""

from random import Random

from verify_complementary_matching_forests import orbit_labels
from verify_cyclic_involution_word import independent
from verify_positive_tree_branch_extension import cycles, inverse
from verify_witnessed_commutator_tree_folds import (
    invol,
    merged_labels,
    path,
    random_tree,
)


def difference(p, f):
    return f ^ sum(1 << i for i in range(len(p)) if f >> p[i] & 1)


def check(s, r, w):
    n = len(w)
    cyc = cycles(r)
    own = {x: j for j, row in enumerate(cyc) for x in row}
    bad = {i for i in range(n) if s[r[i]] != r[s[i]]}
    length = n - len(cycles(path(r, s, inverse(r), inverse(s))))
    assert len(bad) <= 2 * length
    part = cycles(w)
    basis = [sum(1 << i for i in c) for c in part]
    rows = [difference(s, difference(r, f)) for f in basis]
    rev = [difference(r, difference(s, f)) for f in basis]
    rank, rank_rev = len(independent(rows)), len(independent(rev))
    assert abs(rank - rank_rev) <= length
    assert len(independent([difference(s, f) for f in basis])) == (n - 1) // 2
    good = []
    segments = []
    start_offset = {}
    src_start, dst_start = set(), set()
    for j, row in enumerate(cyc):
        cuts = [i for i in row if i in bad]
        if not cuts:
            target = own[s[row[0]]]
            good.append((j, target))
            start_offset[j] = s[row[0]]
        else:
            for end in cuts:
                first = r[end]
                src_start.add(first)
                dst_start.add(s[first])
                segments.append((first, s[first]))
    assert len(segments) == len(bad)
    out = [-1] * n
    for j, _ in good:
        v = start_offset[j]
        for i in cyc[j]:
            out[i] = v
            v = r[v]
    for a, b in segments:
        while True:
            assert out[a] < 0
            out[a] = b
            a, b = r[a], r[b]
            if a in src_start:
                assert b in dst_start
                break
    assert tuple(out) == tuple(s)

    orbit = orbit_labels(r, w)
    o = len(set(orbit))
    v = len(cyc)
    chains = merged_labels(list(range(v)), good)
    b = len(set(chains))
    classes = merged_labels([orbit[c[0]] for c in cyc], good)
    components = len(set(classes))
    assert components <= len(bad) + 1
    if len(part) - rank == o:
        assert v - b <= o + length - 1
        assert v - o - b + components <= length + len(bad)
        return 1
    return 0


def main():
    rng = Random(234)
    passes = count = 0
    for m in range(1, 14):
        for t in range(45):
            s, e = random_tree(m, rng)
            w = invol(len(s), e)
            if t % 3 == 0:
                r = w
            elif t % 3 == 1:
                r = list(s)
                for _ in range(t % 5):
                    a, b = rng.sample(range(len(r)), 2)
                    r[a], r[b] = r[b], r[a]
            else:
                r = rng.sample(range(len(s)), len(s))
            passes += check(s, r, w)
            count += 1
    print(
        f"{count} binary difference and segment comparisons, {passes} with complementary subspaces."
    )


if __name__ == "__main__":
    main()
