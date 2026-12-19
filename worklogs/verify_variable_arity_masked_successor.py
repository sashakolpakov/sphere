"""Compare unequal-arity return diagrams with the masked successor equations."""

from random import Random

from verify_full_masked_square import identity, prefix, shift, size
from verify_masked_successor_inverse import (
    binary_rank,
    count,
    cycles,
    first_return,
    inverse,
    mul,
    nullity,
    orbit_count,
)


def check(parent, s, p, t, g):
    m = len(t)
    bank = set(range(m))
    k = list(range(2 * m))
    for i in range(m):
        packet = [i] + [m + j for j in range(m) if parent[j] == i]
        for a, b in zip(packet, packet[1:] + packet[:1], strict=True):
            k[a] = b
    f = s + shift(identity(m), m)
    psi = identity(m) + shift(p, m)
    assert prefix(inverse(psi), mul(k, f))
    h = mul(inverse(t), p, t)
    first = mul(p, t)
    second = mul(g, inverse(first))
    v = shift(first, m) + second
    x = mul(inverse(v), psi)
    y = mul(inverse(psi), inverse(f), v, v)
    q, hidden = first_return(x, bank)
    r, missing = first_return(y, set(range(m, 2 * m)))
    r0 = mul(v, inverse(mul(q, r)))
    native = size(mul(k, r0)) == hidden + missing - 1
    assert hidden == 0 and missing == count(mul(inverse(s), g))

    pairing = shift(t, m) + tuple(inverse(t))
    w_all = mul(k, pairing)
    w_ext, isolated = first_return(w_all, bank)
    w = tuple(w_ext[:m])
    components = orbit_count(k, pairing)
    assert count(w) + isolated == 2 * components
    g_conj = mul(h, g, inverse(h))
    assert mul(k, r0) == mul(w_all, g_conj + shift(identity(m), m))
    b = mul(inverse(h), inverse(w), h)
    assert native == (isolated == components and prefix(b, g) and prefix(g, s))

    up = tuple(parent[t[i]] for i in range(m))
    child = [[] for _ in range(m)]
    for j, i in enumerate(parent):
        child[i].append(inverse(t)[j])
    cyclic = set()
    for i in range(m):
        trail = []
        while i not in trail and i not in cyclic:
            trail.append(i)
            i = up[i]
        if i in trail:
            cyclic.update(trail[trail.index(i) :])
    assert (isolated == components) == all(child[up[i]][0] == i for i in cyclic)

    rows = [(1 << i) ^ (1 << parent[p[t[i]]]) ^ (1 << up[i]) for i in range(m)]
    leaves = set(range(m, 2 * m))
    assert m - binary_rank(rows) == nullity(f, k, v, psi, leaves)
    if native:
        reg = tuple(inverse(h))
        xi = mul(inverse(t), inverse(p))
        for j, i in enumerate(parent):
            assert reg[xi[p[j]]] == xi[j]
            slot = sum(parent[a] == i for a in range(j))
            assert xi[j] == reg[child[i][slot]]
    reg = tuple(inverse(h))
    target_parent = mul(reg, up, h)
    parts = list(range(m))

    def join(a, b):
        old, new = parts[b], parts[a]
        parts[:] = [new if x == old else x for x in parts]

    for i in range(m):
        join(i, target_parent[i])
        join(parent[i], parent[p[i]])
    for i in range(m):
        j, k0 = parent[p[t[i]]], up[i]
        assert parts[j] == parts[k0]
        assert parts[i] == parts[reg[j]]
        assert parts[reg[i]] == parts[reg[k0]]
    old_parts = len(set(parts))
    for i in range(m):
        join(i, reg[i])
    assert old_parts - len(set(parts)) <= m - binary_rank(rows)
    return int(native)


def main():
    rng = Random(8337012)
    passing = 0
    for m in (1, 2, 3, 4, 5, 9, 14):
        s = tuple(range(1, m)) + (0,)
        for _ in range(60):
            parent = sorted(rng.choices(range(m), k=m))
            t = tuple(rng.sample(range(m), m))
            coeff = list(s)
            for _ in range(rng.randrange(m)):
                a, b = rng.sample(
                    rng.choice([x for x in cycles(coeff) if len(x) > 1]), 2
                )
                coeff[a], coeff[b] = coeff[b], coeff[a]
            p = tuple(inverse(coeff))
            for g in (s, identity(m), tuple(rng.sample(range(m), m))):
                passing += check(parent, s, p, t, g)
    assert passing >= 180  # all one-site comparisons pass
    print(f"Verified 1260 masked comparisons, including {passing} passing comparisons.")


if __name__ == "__main__":
    main()
