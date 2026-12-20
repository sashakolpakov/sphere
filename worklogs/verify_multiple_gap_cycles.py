"""Test the monotone matching with multiple gap cycles and private copies."""

from collections import defaultdict
from random import Random

from verify_braid_order_three import solve
from verify_five_directed_returns import parts
from verify_full_cycle_isometries import mat, minus, plus, prod, rank, transpose
from verify_monotone_matching_intervals import Words, neg
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def copies(w):
    replace = {}
    for j, ports in enumerate(w.ports):
        if not ports:
            continue
        a = w.y[j]
        assert all(t[0] == a for t in ports)
        start = w.rot[abs(a)][:: 1 if a > 0 else -1]
        ids = [t[1] for t in ports]
        i = start.index(ids[0])
        assert start[i : i + len(ids)] == ids
        h = len(w.rot) + 1
        x = w.token(a)
        z = w.token(h)
        w.defs.append([x, neg(z)])
        new = start[:i] + [x[1]] + start[i + len(ids) :]
        w.rot[abs(a)] = new[:: 1 if a > 0 else -1]
        w.rot[h] = [z[1]] + ids
        for t in ports:
            replace[t] = (h, t[1])
        w.ports[j] = [replace[t] for t in ports]
    w.runs = [[replace[t] for t in row] for row in w.runs]


def check(r, s):
    m = len(r)
    q = m // 2
    p = perm(m, list(range(m)))
    h = mul(r, inv(p))
    at = defaultdict(list)
    for i, a in enumerate(s):
        t, j = divmod(a, m)
        at[j].append(i - m * t)
    blocks = [[i % m for j in o for i in sorted(at[j], reverse=True)] for o in parts(h)]
    k = perm(m, *[o for o in blocks if o])
    pairs = [(i, r[i]) for i in range(m) if i < r[i]]
    e = [[int(i == a) - int(i == b) for a, b in pairs] for i in range(m)]
    unit = mat(perm(q))
    w = [[int(j < i) for j in range(m)] for i in range(m)]
    t = [[0] * m for _ in range(m)]
    for i, a in enumerate(s):
        for j in range(a, i):
            t[i][j % m] += 1
    a = plus(unit, prod(transpose(e), w, e))
    b = plus(unit, prod(transpose(e), t, e))
    assert rank(a) == q + 1 - cycles(h)
    components = sum(not o for o in blocks) + len(parts(k, r))
    assert q - rank(b) >= components - 1
    if rank(b) < q:
        return 0
    assert all(blocks) and transitive(k, r)
    bi = solve(b, unit)
    x = minus(bi, transpose(bi))
    defect = rank(minus(a, prod(a, x, a)))
    assert defect == q + 2 - cycles(h) - cycles(mul(k, r))
    words = Words(r, s)
    before, chi = words.verify()
    assert chi == 2 - defect
    copies(words)
    after, chi2 = words.verify()
    assert after <= before + 2 * m and chi2 == chi
    words.compress(s)
    length, chi3 = words.verify()
    assert chi3 == chi and length <= 16 * m + min(i - j for i, j in enumerate(s))
    words.recover(s)
    return int(cycles(h) > 1 and not defect)


def main():
    rng = Random(152)
    found = 0
    for m in (2, 4, 6, 8, 10, 12):
        for _ in range(80):
            v = rng.sample(range(m), m)
            r = perm(m, *zip(v[::2], v[1::2], strict=True))
            p = perm(m, list(range(m)))
            h = mul(r, inv(p))
            z = mul(p, h, inv(p))
            assert cycles(mul(z, r)) == cycles(mul(h, inv(p), r, p))
            s = sorted(rng.choices(range(m), k=m))
            top = max(j - i for i, j in enumerate(s))
            for d in [0, m, 2 * m + 3]:
                found += check(r, [x - top - d for x in s])
            found += check(r, [i - 1 for i in range(m)])
    assert found
    print(
        "Multiple gap cycles, tied starts, marker rotations and private copies checked."
    )


if __name__ == "__main__":
    main()
