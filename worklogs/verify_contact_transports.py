"""Lifted contact transports with nontrivial prescribed coefficients."""

from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

from verify_gap_assembly import restrict
from verify_two_hub_rotations import cyc, inv, mul, orbs


def span_rank(rows, prime):
    basis = {}
    for row in rows:
        u = [a % prime for a in row]
        for j in range(len(u)):
            x = u[j]
            if not x:
                continue
            if j not in basis:
                basis[j] = [(a * pow(x, -1, prime)) % prime for a in u]
                break
            u = [(a - x * b) % prime for a, b in zip(u, basis[j])]
    return len(basis)


def closure(gens, eye):
    elts = {eye}
    todo = [eye]
    for x in todo:
        for y in gens:
            w = mul(x, y)
            if w not in elts:
                elts.add(w)
                todo.append(w)
    return tuple(sorted(elts))


def lift(p, labels):
    d = len(labels[0])
    return tuple(j * d + y for j, t in zip(p, labels) for y in t)


def scalar_matrix(alpha, D):
    m = len(alpha)
    U = mul(D, alpha + tuple(range(m, 2 * m)))
    rows = [[0] * m for _ in range(m)]
    for i, j in enumerate(alpha):
        r = rows[j]
        r[i] -= 1
        k = U[i + m]
        while k < m:
            r[k] += 1
            k = U[k]
        r[k - m] += 1
    return rows


def paths(alpha, D, labels, T):
    m = len(alpha)
    d = len(T[0])
    out = [None] * m
    rows = [[0] * (d * m) for _ in range(m * d)]
    for i in range(m):
        block = rows[d * alpha[i] : d * (alpha[i] + 1)]

        def term(j, prefix, sign, block=block):
            for s, u in enumerate(prefix):
                block[s][j * d + u] += sign

        w = inv(T[i])
        term(i, w, -1)
        k = i + m
        while True:
            w = mul(labels[k], w)
            k = D[k]
            if k >= m:
                break
            term(k, w, 1)
            w = mul(T[k], w)
            k = alpha[k]
        k -= m
        term(k, w, 1)
        out[alpha[i]] = mul(T[k], w)
    return tuple(out), rows


def test(alpha, D, H, primes, nilpotent, rng, stats):
    m = len(alpha)
    eye = H[0]
    d = len(eye)
    N = d * m
    source = [rng.choice(H) for _ in D]
    labels = [mul(source[D[i]], inv(x)) for i, x in enumerate(source)]
    DH = lift(D, labels)
    assert len(orbs(DH)) == m * d
    U = mul(D, alpha + tuple(range(m, 2 * m)))
    beta = restrict(U, tuple(range(m, 2 * m)))
    omega = mul(alpha, beta, inv(alpha))
    fibers = defaultdict(list)
    for T in product(H, repeat=m):
        target, jac = paths(alpha, D, labels, T)
        fibers[target].append(T)
        AH = lift(alpha, T)
        if rng.randrange(6) == 0:
            UH = mul(DH, AH + tuple(range(N, 2 * N)))
            BH = restrict(UH, tuple(range(N, 2 * N)))
            assert mul(AH, BH, inv(AH)) == lift(omega, target)
            assert scalar_matrix(AH, DH) == jac
            rows = [[0] * (2 * N) for _ in range(2 * N)]
            for i, j in enumerate(UH):
                rows[i][i] += 1
                if i >= N:
                    rows[i][i - N] += 1
                rows[i][j] -= 1
            for p in primes:
                assert span_rank(rows, p) == N + span_rank(jac, p)
            stats["sheet matrices"] += 1

    for target, fiber in fibers.items():
        if len(fiber) == 1:
            stats["singletons"] += 1
            continue
        stats["multiple"] += 1
        T = fiber[0]
        _, jac = paths(alpha, D, labels, T)
        full = all(span_rank(jac, p) == N for p in primes)
        if nilpotent:
            assert not full
        # One pair from each nonsingleton fiber. Check the obstruction
        # with the normal closure inside the prescribed transport group.
        delta = [mul(inv(x), y) for x, y in zip(T, fiber[1])]
        M = closure({mul(h, x, inv(h)) for h in H for x in delta}, eye)
        comm = closure({mul(inv(a), inv(b), a, b) for a in M for b in M}, eye)
        different = len(orbs(*comm)) != len(orbs(*M))
        if different:
            assert not full
            stats["changes orbits"] += 1
        else:
            stats["same orbits"] += 1


def main():
    rng = Random(94735)
    stats = Counter()
    H3 = tuple(permutations(range(3)))
    H4 = closure([cyc(4, (0, 1, 2, 3)), cyc(4, (1, 3))], tuple(range(4)))
    groups = [(H3, (2, 3), False), (H4, (2,), True)]
    for alpha, D in [
        ((1, 2, 0), cyc(6, (0, 4), (1, 3), (2, 5))),
        ((2, 1, 0), cyc(6, (0, 3, 4), (1, 5))),
        ((1, 2, 0), cyc(6, (0, 4, 5, 3))),
        ((1, 2, 0), cyc(6, (0, 3), (1, 4), (2, 5))),
    ]:
        for H, primes, nilpotent in groups:
            test(alpha, D, H, primes, nilpotent, rng, stats)
    assert stats["changes orbits"] and stats["sheet matrices"] and stats["singletons"]
    print(stats)


if __name__ == "__main__":
    main()
