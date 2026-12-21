"""Test the two-sided first returns on arbitrary deleted label sets."""

from itertools import combinations
from random import Random

from verify_common_runs import keep
from verify_commutator_comparison import move
from verify_residue_complements import cycles, from_cycles, inv
from verify_seven_site_lifts import prod
from verify_signed_dual_pair import count, cycle_names, disjoint
from verify_stopping_h import linear, wheel
from verify_twin_tour import orb


def join(x, i, j):
    a, b = x[i], x[j]
    if a == b:
        return False
    x[:] = [a if c == b else c for c in x]
    return True


def decode(c, extras, crossing, local, pos):
    """Only the endpoints in crossing have global names."""
    m = len(c) // 2
    full = list(range(2 * m))
    inside = full.copy()
    named = {}
    for i, j in [*enumerate(c), *extras]:
        join(full, i, j)
        if (i, j) in crossing:
            named[i], named[j] = crossing[i, j]
        else:
            join(inside, i, j)
    steps = anonymous = 0
    while True:
        ids = {inside[i]: name for i, name in named.items()}
        witness = {}
        for i in range(2 * m):
            key = full[i], ids.get(inside[i]), i // m, local[i]
            j = witness.setdefault(key, i)
            a, b = (i + m) % (2 * m), (j + m) % (2 * m)
            if not join(full, a, b):
                continue
            if inside[a] not in ids or inside[b] not in ids:
                anonymous += 1
            join(inside, a, b)
            steps += 1
            break
        else:
            break
    if len(set(full)) != 1:
        return None, 0, 0
    labels = {}
    for i in range(m):
        labels.setdefault((ids.get(inside[i]), local[i]), []).append(i)
    return (
        from_cycles([sorted(z, key=pos.__getitem__) for z in labels.values()]),
        steps,
        anonymous,
    )


def record(c, delta, extras, width):
    m = len(c) // 2
    part, local, pos = ({} for _ in range(3))
    for t, z in enumerate(cycles(delta)):
        for k, i in enumerate(z):
            part[i], local[i], pos[i] = t // width, t % width, k
    cross = {
        (i, j): (part[i], part[j])
        for i, j in [*enumerate(c), *extras]
        if part[i] != part[j]
    }
    return decode(c, extras, cross, local, [pos[i] for i in range(m)])


stats = [0] * 4


def try_decode(p, v, d, swap, Y, c, delta, f, required):
    # Put all the contours of an erased component together.
    component = {
        i: j for j, row in enumerate(orb(disjoint(p, inv(v)), swap)) for i in row
    }
    root = {}
    extras = []
    for z in cycles(c):
        i = z[0]
        j = root.setdefault(component[Y[i]], i)
        if i != j:
            extras.append((i, j))
    assert len(extras) <= f - 1
    if not required:
        # For these examples the number of available relators covers
        # all remaining labels. Mark them ahead of decoding.
        assert count(delta) // 2 <= count(prod(inv(v), p))
        extras += list(enumerate(delta))
        stats[3] += 1
    for width in {1, 2, 3, len(c)}:
        answer, steps, anon = record(c, delta, extras, width)
        assert answer == delta[: len(Y) // 2]
        stats[0] += 1
        stats[1] += steps
        stats[2] += anon


def verify(p, v, d, S, required):
    n = len(d)
    q, w = prod(d, p), prod(d, v)
    assert len(orb(p, d)) == len(orb(v, d)) == 1
    f = sum(z[0] in S for z in cycles(d))
    m = n - len(S)
    R = tuple(i for i in range(n) if i not in S)
    assert 0 < len(S) < n
    swap = tuple((i + n) % (2 * n) if i % n in S else i for i in range(2 * n))
    Y = R + tuple(i + n for i in R)
    c, c1 = (keep(prod(disjoint(a, inv(b)), swap), Y) for a, b in ((p, v), (q, w)))
    d0 = keep(d, R)
    k = m - count(d0)
    ident = tuple(range(m))
    plus = disjoint(d0, ident)
    minus = disjoint(ident, inv(d0))
    delta = prod(plus, minus)
    assert c1 == prod(prod(plus, c), minus)
    assert count(c1) == count(prod(delta, c))
    assert all(k - f + 2 <= count(a) <= k + f for a in (c, c1))
    g = len(orb(c, delta))
    assert g <= f
    assert 0 <= 2 * k + 2 * g - count(c) - count(c1) <= 4 * (f - 1)
    try_decode(p, v, d, swap, Y, c, delta, f, required)


def test(p, v, d, required=False):
    zs = cycles(d)
    for size in range(1, len(zs)):
        for group in combinations(zs, size):
            verify(p, v, d, {i for z in group for i in z}, required)


def main():
    for p, v, d in [wheel(3), linear(1), linear(2)]:
        test(inv(p), inv(v), d)
    rng = Random(74)
    ct = 0
    for n in range(3, 13):
        for _ in range(60):
            p = tuple(rng.sample(range(n), n))
            v = tuple(rng.sample(range(n), n))
            if len(orb(p, v)) != 1:
                continue
            q, w = p, v
            d = tuple(range(n))
            for _ in range(n):
                names = [cycle_names(t) for t in (d, q, w)]
                opts = []
                for i, j in combinations(range(n), 2):
                    if names[0][i] == names[0][j]:
                        continue
                    if sum(row[i] == row[j] for row in names[1:]) != 1:
                        continue
                    if not all(
                        row[i] == row[j]
                        or not any(i in z and j in z for z in orb(t, d))
                        for row, t in zip(names[1:], (p, v), strict=True)
                    ):
                        continue
                    opts.append((i, j))
                if not opts:
                    break
                tau = move(n, *rng.choice(opts))
                q, w, d = (prod(tau, t) for t in (q, w, d))
            if len(orb(p, d)) == len(orb(v, d)) == 1 and count(d) > 1:
                ct += 1
                test(p, v, d, True)
    print("Decodings, folds, initially anonymous joins, controls:", stats)
    assert min(stats[:3]) > 0
    print("Verified contour identities, cycle and orbit bounds on", ct + 3, "charts.")


if __name__ == "__main__":
    main()
