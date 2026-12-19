"""Check both successor inverses, component bounds and the five permutations."""

from random import Random

from verify_permuted_square_rows import (
    count,
    cycles,
    first_return,
    inverse,
    orbit_count,
    product,
)


def mul(p, *args):
    for a in args:
        p = product(p, a)
    return tuple(p)


def binary_rank(rows):
    basis = {}
    for x in rows:
        while x:
            pivot = x.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = x
                break
            x ^= basis[pivot]
    return len(basis)


def nullity(f, k, v, psi, s):
    n = len(f)
    z = [1 << i for i in range(n)]
    d = [1 << (i + n) for i in range(n)]
    rows = [d[0]]
    for i in range(n):
        rows.extend(
            (
                z[i] ^ z[f[i]],
                d[i] ^ d[k[i]],
                z[psi[i]] ^ d[i] ^ (0 if i in s else (z[v[i]] ^ d[v[i]])),
            )
        )
    return 2 * n - binary_rank(rows)


def record(p, marked):
    return {cycle[0]: p[cycle[0]] for cycle in cycles(p) if marked.isdisjoint(cycle)}


def recover(marked, known, seed, second):
    # Known predecessor on marked, predecessor = second(successor) elsewhere.
    pred = {i: known[i] for i in marked}
    pred.update({j: i for i, j in seed.items()})
    stack = list(pred)
    while stack:
        y = stack.pop()
        i = pred[y]
        if i not in pred:
            pred[i] = second[y]
            stack.append(i)
    return tuple(inverse(tuple(pred[i] for i in range(len(known)))))


def check(lam, f, psi, v, s):
    n = len(lam)
    k = mul(lam, inverse(f))
    assert count(k) + count(f) == n + 1
    x = mul(inverse(v), psi)
    y = mul(inverse(psi), inverse(f), v, v)
    q, h = first_return(x, set(range(n)) - s)
    r, u = first_return(y, s)
    z = mul(q, r)
    rw = mul(v, inverse(z))
    a = mul(x, inverse(q))
    b = mul(inverse(r), y)

    def conj(g):
        return mul(v, g, inverse(v))

    kp, w, A, B = conj(k), conj(rw), conj(a), conj(mul(z, b, inverse(z)))
    five = (mul(kp, w), inverse(B), inverse(A), inverse(f), inverse(kp))
    assert mul(*five) == tuple(range(n))
    assert sum(n - count(g) for g in five) == 2 * n - u - h + n - count(mul(k, rw)) - 1
    defect = nullity(f, k, v, psi, s)
    unseen = set(range(n))
    components = 0
    while unseen:
        stack = [unseen.pop()]
        components += 1
        while stack:
            i = stack.pop()
            for g in five:
                if g[i] in unseen:
                    unseen.remove(g[i])
                    stack.append(g[i])
    assert components <= defect + 1
    d = mul(inverse(A), psi)
    seed = record(v, s)
    assert len(seed) <= count(f) - orbit_count(f, psi) + defect
    assert recover({d[i] for i in s}, inverse(d), seed, inverse(mul(w, d))) == v

    p = mul(v, inverse(psi))
    sp = {v[i] for i in s}
    seed = record(p, sp)
    assert len(seed) <= count(k) - orbit_count(k, psi) + defect
    assert recover(sp, A, seed, mul(A, inverse(w), conj(psi))) == p
    assert mul(conj(psi), p) == v

    def split(g):
        out = list(range(n))
        for row in cycles(psi):
            ret, _ = first_return(g, set(row))
            for i in row:
                out[i] = ret[i]
        return tuple(out)

    left, right = split(f), split(k)
    omega = mul(left, psi, right)
    delta = orbit_count(left, right) - count(psi)
    assert n - count(omega) == delta
    tau = inverse(right)
    E = mul(inverse(left), omega)
    p = mul(v, right)
    seed = record(p, sp)
    assert len(seed) <= delta + defect
    if delta == 0:
        assert len(seed) == defect
    one = mul(inverse(E), A)
    two = mul(one, inverse(w), conj(tau))
    assert recover(sp, one, seed, two) == p
    assert mul(conj(tau), p) == v


def main():
    rng = Random(401072)

    def prefix(lam):
        left = list(lam)
        for _ in range(rng.randrange(len(lam))):
            choices = [row for row in cycles(left) if len(row) > 1]
            i, j = rng.sample(rng.choice(choices), 2)
            left[i], left[j] = left[j], left[i]
        return tuple(left)

    for n in (1, 2, 4, 7, 19, 56):
        lam = tuple(range(1, n)) + (0,)
        for _ in range(48):
            f = prefix(lam)
            v = tuple(rng.sample(range(n), n))
            s = {i for i in range(n) if rng.randrange(2)}
            for psi in (
                tuple(range(n)),
                inverse(f),
                inverse(lam),
                inverse(mul(lam, inverse(f))),
                inverse(prefix(lam)),
            ):
                check(lam, f, psi, v, s)
            check(lam, f, tuple(range(n)), lam, {0})
    print(
        "Verified both reconstructions, the five-factor identity and the binary defect bounds."
    )


if __name__ == "__main__":
    main()
