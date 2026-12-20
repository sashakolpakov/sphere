"""Check both list reductions in the six-generator action."""

from random import Random

from verify_alternating_transport_products import many
from verify_fixed_noncrossing_mother import words
from verify_four_nonfull_layers import pin
from verify_odd_path_universal import normalize
from verify_residue_complements import clock, cycles, inv, length
from verify_schreier_fibre_forests import bank
from verify_six_tree_batches import summary


def split(p):
    a = list(range(len(p)))
    for c in cycles(p):
        for j, i in enumerate(c):
            a[i] = c[-j]
    a = tuple(a)
    b = many([a, p])
    assert a == inv(a) and b == inv(b)
    return a, b


def raw(s):
    d = len(s[0])
    w, n = pin([(u, v) for g in s for u, v in enumerate(g)])
    rows = []
    for seq in (
        [[i] for i in range(6)]
        + [[i, (i + 1) % 6] for i in range(6)]
        + [list(range(6))]
    ):
        for c in cycles(many([s[i] for i in seq])):
            row = []
            for u in c:
                v = u
                for i in seq:
                    row += w[i * d + v]
                    v = s[i][v]
            rows.append(row)
    return summary(n, rows)


def check(lam, j, twist=True):
    m = len(lam)
    d = 2 * m
    u = tuple(reversed(range(d)))
    p = many([u, clock(d)])
    assert p == inv(p)
    i = tuple(range(m))
    signed, _ = bank(i, lam, 0)
    x = tuple(lam) + tuple(u[t] for t in reversed(lam))
    if twist:
        x = many([x, u])
    l = many([inv(j), clock(d)])
    assert length(l) + length(j) == d - 1
    s = [many([u, x]), x, j, *split(l), p]
    assert many(s) == tuple(range(d))
    vals = signed + signed[::-1]
    rel = [
        tuple(vals[t] for t in c if vals[t])
        for g in (many([x, j]), many([u, x, p]))
        for c in cycles(g)
    ]
    assert raw(s) == summary(length(lam), rel)
    if twist and j == inv(j) and length(j) == m and 0 not in vals:
        a, b = words(signed, dict(enumerate(j)))
        assert {normalize(r) for r in rel} - {()} == {normalize(r) for r in a + b} - {
            ()
        }


def check_prefixes(v, j, x):
    d = len(v)
    full = clock(d)
    u = inv(v)
    p = inv(many([u, full]))
    l = many([inv(j), full])
    assert length(v) + length(p) == length(j) + length(l) == d - 1
    assert x == inv(x) and many([x, v, x]) == u
    s = [many([u, x]), x, j, *split(l), p]
    assert many(s) == tuple(range(d))
    vals = [0] * d
    n = 0
    for part in cycles(v):
        if x[part[0]] in part or vals[part[0]]:
            continue
        n += 1
        for i in part:
            vals[i] = n
            vals[x[i]] = -n
    rel = [
        tuple(vals[t] for t in c if vals[t])
        for g in (many([x, j]), many([x, full]))
        for c in cycles(g)
    ]
    assert raw(s) == summary(n, rel)


def two_prefixes(rng):
    for d in (6, 9, 12, 15):
        for l in (1, 3):
            z = list(range(d // l))
            rng.shuffle(z)
            v = tuple(i - i % l + (i + 1) % l for i in range(d))
            x = list(range(d))
            for a, b in zip(z[::2], z[1::2] + z[-1:], strict=False):
                k = rng.randrange(l)
                for t in range(l):
                    i = a * l + t
                    j = b * l + (k - t) % l
                    x[i], x[j] = j, i
            j = list(range(d))
            slots = sorted(rng.sample(range(d), d // 2))
            for a, b in zip(slots, slots[1:] + slots[:1], strict=True):
                j[a] = b
            check_prefixes(v, tuple(j), tuple(x))


def main():
    rng = Random(949)
    two_prefixes(rng)
    for m in (2, 3, 4, 5, 6, 8):
        d = 2 * m
        for _ in range(4):
            p = list(range(m))
            v = rng.sample(p, m)
            for i, j in zip(v[::2], v[1::2], strict=False):
                p[i] = j
                p[j] = i
            lam = tuple(p)
            js = list(range(d))
            slots = list(range(d))
            while slots:
                k = rng.randrange(len(slots) - 1)
                i, j = slots[k : k + 2]
                del slots[k : k + 2]
                js[i], js[j] = j, i
            check(lam, tuple(js))
            slots = sorted(rng.sample(range(d), rng.randint(1, d)))
            js = list(range(d))
            for i, j in zip(slots, slots[1:] + slots[:1], strict=True):
                js[i] = j
            check(lam, tuple(js), rng.choice([True, False]))
    print("Six-generator words and arbitrary noncrossing coefficient checks passed.")


if __name__ == "__main__":
    main()
