"""Check the paired branches and positive equations in the conjugator test."""

from itertools import permutations, product

from verify_signed_dual_pair import connected, count, cycle_names, inv, mul, plane


def cycles(p):
    for i, head in enumerate(cycle_names(p)):
        if i == head:
            row = [i]
            while p[row[-1]] != i:
                row.append(p[row[-1]])
            yield row


def criteria(t, s, a):
    tau = mul(inv(s), t)
    u = mul(a, s, inv(a))
    b = mul(s, inv(a), inv(t))
    return plane(t, s) and plane(t, u) and plane(a, inv(tau)) and connected(a, b)


def lift(t, s, a, j):
    q = len(t)
    gamma = inv(t)
    b = mul(s, inv(a), gamma)
    v, p, l = (tuple(i + c * q for i in range(q)) for c in (1, 2, 3))
    k = gamma + p + v + l
    n = v + tuple(range(q)) + l + p
    nn = p + tuple(l[i] for i in t) + tuple(range(q)) + tuple(v[i] for i in gamma)
    assert inv(n) == n and inv(nn) == nn
    g = mul(n, k, nn)
    assert g == tuple(range(q)) + tuple(p[i] for i in t) + tuple(
        v[i] for i in gamma
    ) + tuple(l[i] for i in gamma)
    assert count(g) == count(k) == 2 * q + 1 and connected(k, n)
    d0 = tuple(l[t[i]] for i in a) + tuple(v[i] for i in a) + tuple(p[i] for i in b) + b
    flip = b[t[a[j]]]
    swap = list(range(4 * q))
    swap[flip], swap[p[flip]] = p[flip], flip
    d = mul(tuple(swap), d0)
    for x in (k, g):
        assert not connected(x, d0)
        assert plane(inv(x), d)
    assert mul(d, n, inv(d)) == nn
    assert tuple(d[i] - q for i in v) == a
    f = mul(g, d)
    assert mul(n, f, n) == mul(k, d)
    assert plane(f, d) and plane(f, mul(n, d, n))
    return n, d, b


def sub(x, y):
    return mul(inv(x), y)


def equations(t, s, a, j, n, d, b):
    q = len(t)
    one = (0, 1, 2)
    choices = tuple(permutations(one))
    tau = mul(inv(s), t)
    for x in product(choices, repeat=q):
        y = [None] * q
        for i in range(q):
            y[t[a[i]]] = sub(x[i], x[a[i]])
        z = (one,) * q + x + x + tuple(y)
        direct = all(
            sub(z[i], z[d[i]]) == sub(z[n[i]], z[d[n[i]]]) for i in range(4 * q)
        )
        ordinary = all(
            mul(x[s[i]], inv(x[i])) == mul(x[t[a[i]]], inv(x[a[i]])) for i in range(q)
        )
        assert direct == (ordinary and x[s[j]] == inv(x[s[j]]))
        if ordinary:
            w = tuple(sub(x[i], x[a[i]]) for i in range(q))
            assert all(x[a[i]] == x[inv(b)[i]] and w[i] == w[s[i]] for i in range(q))
            for rotation in (a, mul(tau, a)):
                for row in cycles(rotation):
                    assert mul(*(w[i] for i in row)) == one


def check():
    for q in range(1, 6):
        t = tuple((i + 1) % q for i in range(q))
        for s in permutations(range(q)):
            if not plane(t, s):
                continue
            for a in permutations(range(q)):
                if criteria(t, s, a):
                    for j in range(q):
                        data = lift(t, s, a, j)
                        if q <= 3 or (q == 4 and j == 0):
                            equations(t, s, a, j, *data)
    for q in range(2, 51):
        t = tuple((i + 1) % q for i in range(q))
        s = tuple((i + 1) % (q - 1) for i in range(q - 1)) + (q - 1,)
        assert criteria(t, s, t)
        lift(t, s, t, q - 1)
        # Starting at q-2 gives a single occurrence of the long block,
        # and the remaining path reads the singleton then the long block.
        z = cycle_names(s)
        assert z[q - 2] == 0 and z[q - 1] == q - 1
        assert t[q - 2] == q - 1 and t[q - 1] == 0
    print("Verified branch matchings, both plane criteria and group substitutions.")


if __name__ == "__main__":
    check()
