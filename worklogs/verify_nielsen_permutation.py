"""Check both returns and the free word presentation for an arbitrary function."""

from random import Random

from regina import engine as regina
from verify_seven_block_lifts import joined
from verify_three_block_twisted_square import cycles, inverse, product, word_group


def rho_of(tau, lists):
    m = len(tau)
    r = [0] * (2 * m)
    for i, j in enumerate(tau):
        a = i
        for k in lists[j]:
            r[a] = m + k
            a = m + k
        r[a] = j
    return tuple(r)


def returns(r, m):
    def first(i):
        j = r[i]
        while (j < m) != (i < m):
            j = r[j]
        return j % m

    return tuple(first(i) for i in range(m)), tuple(first(i + m) for i in range(m))


def row_perm(perm):
    return tuple(len(perm) + i for i in range(len(perm))) + tuple(perm)


def count(x):
    return len(cycles(x))


def path_pair(r, theta):
    m = len(theta)
    y = tuple(j * m + i for j in (0, 2, 1, 4, 3) for i in range(m))
    b = tuple(j * m + i for j in (1, 0, 3, 2, 4) for i in range(m))
    z = [0] * (5 * m)
    for e, s in enumerate(r):
        # First and second endpoints of the B-pair s.
        start = (0 if s < m else 2 * m) + s % m
        z[start] = (0 if e < m else 2 * m) + e % m
        z[start + m] = (3 * m if e < m else 4 * m) + e % m
    for i in range(m):
        z[4 * m + i] = m + theta[i]
    z = tuple(z)
    assert sorted(z) == list(range(5 * m))
    assert product(product(b, y), b) == product(z, product(b, inverse(z)))
    return y, b, z


def verify(r, theta):
    m = len(theta)
    assert all(min(a) < m <= max(a) for a in cycles(r))
    tau, nu = returns(r, m)
    opt = product(nu, tau)
    y, b, z = path_pair(r, theta)
    assert count(z) == count(r) + count(product(row_perm(theta), inverse(r)))
    assert count(product(y, z)) == count(product(theta, inverse(opt)))
    _, _, z0 = path_pair(r, opt)
    assert count(z) + count(product(y, z)) <= count(z0) + m
    f = []
    for i in range(m):
        j = r[m + i]
        while j >= m:
            j = r[j]
        f.append(j)
    raw = regina.GroupPresentation(2 * m)
    for i, j in enumerate(r):
        word = regina.GroupExpression()
        word.addTermLast(i, 1)
        if i < m:
            word.addTermLast(i + m, 1)
        word.addTermLast(j, -1)
        raw.addRelation(word)
    raw.simplify()
    groups = [raw, word_group(m, f, tau), word_group(5 * m, product(b, z), z)]
    assert all(g.abelianisation() == raw.abelianisation() for g in groups)
    if all(not g.countRelations() for g in groups):
        assert len({g.countGenerators() for g in groups}) == 1
    return not raw.countGenerators()


def main():
    rng = Random(5953)
    scores = set()
    for m in range(1, 10):
        for _ in range(12):
            t = tuple(rng.sample(range(m), m))
            parts = [[] for _ in t]
            positions = rng.sample(range(m), m)
            for block in cycles(t):
                parts[rng.choice(block)].append(positions.pop())
            for i in positions:
                parts[rng.randrange(m)].append(i)
            r = rho_of(t, parts)
            assert returns(r, m)[0] == t
            scores.add(verify(r, tuple(rng.sample(range(m), m))))
    assert scores == {True, False}
    for p in [(1, 5, 7, 0, 2, 6, 4, 3), (1, 2, 4, 7, 3, 6, 0, 5)]:
        y, z = joined([0])
        q = product(z, inverse(p))
        assert product(p, product(inverse(q), inverse(p))) == y
        r = tuple(8 + i for i in q) + p
        tau, nu = returns(r, 8)
        assert count(r) + count(product(row_perm(product(nu, tau)), inverse(r))) == 10
        assert verify(r, product(nu, tau))
    print("Verified first returns, signed presentations and both alternating roots.")


if __name__ == "__main__":
    main()
