"""Check all-loop quotients, tilted products and the threefold substitutions."""

from random import Random

from verify_five_directed_returns import parts
from verify_three_layer_character_defects import dimensions, partner, rank, sample
from verify_two_pins_three_blocks import plane, relators
from verify_uniform_eight_cycle import cycles, eliminate, inv, inverse, mul, perm


def free(word):
    out = []
    for x in word:
        if out and x == -out[-1]:
            out.pop()
        else:
            out.append(x)
    return out


def product(words):
    return free([x for word in words for x in word])


def along(step, i):
    path = [i]
    while step[path[-1]] != i:
        path.append(step[path[-1]])
    return path


def letters(n, rows):
    out = [None] * sum(map(len, rows))
    for row in rows:
        n += 1
        for i in row:
            out[i] = [n]
    return out, n


def make(p, E, J, X):
    d = len(p)
    S, K, q = mul(p, E), mul(inv(p), inv(p)), mul(J, inv(p))
    H = mul(inv(q), X)
    a = tuple(range(d, 2 * d)) + perm(d) + tuple(2 * d + i for i in H)
    A = tuple(d + i for i in p) + p + tuple(range(2 * d, 3 * d))
    b = K + tuple(range(2 * d, 3 * d)) + tuple(range(d, 2 * d))
    B = S + tuple(2 * d + i for i in q) + tuple(d + i for i in q)
    assert mul(a, A) == mul(A, a) and mul(b, B) == mul(B, b)
    assert cycles(mul(J, E, X)) + cycles(E) + cycles(J) + cycles(X) == 2 * d + 2
    assert plane(mul(b, B, a, inv(b)), mul(b, A))
    return a, A, b, B


def commutations(data, g, h):
    a, A, b, B = data
    ia, ib = inv(a), inv(b)
    rows = []
    for i in range(len(a)):
        rows.append(free(h[i] + g[A[i]] + inverse(g[i] + h[ia[i]])))
        rows.append(free(g[i] + h[B[i]] + inverse(h[i] + g[ib[i]])))
    labels = [
        [inverse(g[a[A[i]]]) for i in range(len(a))],
        [h[A[i]] for i in range(len(a))],
        [inverse(h[i]) for i in range(len(a))],
        [g[ib[i]] for i in range(len(a))],
    ]
    return rows, labels


def split(step, rng):
    # Return U,V on a shortest path 1 -> U -> UV=step.
    U, V = step, perm(len(step))
    for _ in range(rng.randint(0, len(step) - cycles(step))):
        group = rng.choice([o for o in parts(U) if len(o) > 1])
        t = perm(len(step), tuple(rng.sample(group, 2)))
        U, V = mul(U, t), mul(t, V)
    assert mul(U, V) == step and cycles(U) + cycles(V) == len(step) + cycles(step)
    return U, V


def quotient(p, E, J, X):
    d = len(E)
    data = make(p, E, J, X)
    u_dim, direct, _ = dimensions(*data, p)
    assert u_dim == direct
    ip = inv(p)
    q = mul(J, ip)
    F = mul(inv(J), X)
    H = mul(p, F)
    S = mul(p, E)
    p2 = mul(p, p)
    f = [[i + 1] for i in range(d)]
    L, n = letters(d, parts(p2))
    u = [inverse(f[ip[i]]) + f[i] for i in range(d)]
    Y = [u[i] + u[p[i]] for i in range(d)]
    neg = [inverse(v) for v in u]
    g = u + neg + neg
    h = Y + [[] for _ in range(2 * d)]
    comm, lab = commutations(data, g, h)
    assert all(not w for j, w in enumerate(comm) if j % 2 == 0 or j >= 2 * d)
    first = [L[S[i]] + f[E[i]] + inverse(L[i] + f[i]) for i in range(d)]
    pot = [L[i] + f[p[i]] for i in range(d)]
    for i in range(2 * d):
        for j in range(2):
            a = data[j]

            def value(k):
                return f[p[k]] if k < d else f[k - d]

            assert not free(value(i) + lab[j][i] + inverse(value(a[i])))
    assert all(
        not free(pot[i] + lab[2][i] + inverse(pot[data[2][i]])) for i in range(d)
    )
    assert [free(pot[i] + lab[3][i] + inverse(pot[S[i]])) for i in range(d)] == [
        free(inverse(first[j])) for j in p2
    ]

    def products(f):
        return [
            product(f[i] + inverse(f[s[i]]) for i in o)
            for g, s in ((H, F), (inv(q), inv(J)))
            for o in parts(g)
        ]

    returns = [product(lab[0][2 * d + i] for i in o) for o in parts(H)]
    returns += [inverse(product(lab[3][d + i] for i in o)) for o in parts(q)]
    assert relators(returns) == relators(products(f))
    rows = (
        first
        + products(f)
        + [f[o[0]] for o in parts(p)]
        + [pot[o[0]] for o in parts(p2, S)]
    )
    assert n - rank(rows) == u_dim
    G, m = letters(0, parts(E))
    smaller = m - rank(products(G) + [G[o[0]] for o in parts(p, E)])
    assert 0 <= smaller <= u_dim
    if all(len(o) % 2 for o in parts(p)):
        assert smaller == u_dim
        return 1
    return 0


def equations(p, q, H, choices, u, w, z):
    ip, ih = inv(p), inv(H)
    t = [free(x + y) for x, y in zip(z, w)]
    rows = []
    for i in range(len(p)):
        for fam, target in ((w, ip[i]), (t, q[i])):
            rows.append(free(u[i] + fam[i] + inverse(fam[target] + u[i])))
        rows.append(free(w[q[i]] + inverse(w[ip[i]]) + z[q[i]] + inverse(z[ih[i]])))
    products = (
        u,
        [inverse(x) for x in u],
        [free(w[i] + inverse(u[i]) + inverse(w[q[i]])) for i in range(len(p))],
    )
    for step, pins, pinword, values in zip((p, q, ih), choices, (w, t, z), products):
        for o in parts(step):
            if any(i in pins for i in o):
                rows.extend(pinword[i] for i in o)
            else:
                rows.append(product(values[i] for i in o))
    return rows


def original(p, q, H, choices, u, w, z, *, full=False):
    d = len(p)
    data = make(p, perm(d), mul(q, p), mul(q, H))
    Y = [free(u[i] + u[p[i]]) for i in range(d)]
    v = [free(w[i] + inverse(u[i])) for i in range(d)]
    m = [free(inverse(u[i]) + z[q[i]]) for i in range(d)]
    if full:
        g = [[i + 1] for i in range(3 * d)]
        h = [[3 * d + i + 1] for i in range(3 * d)]
        rows, labels = commutations(data, g, h)
    else:
        rows, labels = commutations(data, u + v + m, Y + w + z)
    backs = list(map(inv, data))

    def traverse(start, steps):
        i = start
        row = []
        for s in steps:
            j = abs(s) - 1
            if s > 0:
                row.extend(labels[j][i])
                i = data[j][i]
            else:
                i = backs[j][i]
                row.extend(inverse(labels[j][i]))
        return i, free(row)

    for i in range(d):
        j, row = traverse(i, [3, 4, 4])
        assert j == i
        rows.append(row)
        if full:
            continue
        assert not row
        assert traverse(d + i, [1, 2]) == (d + p[i], u[p[i]])
        assert traverse(d + i, [4, 3]) == (d + q[i], inverse(u[i]))
        assert traverse(2 * d + i, [-2, -1]) == (
            2 * d + inv(H)[i],
            free(w[i] + inverse(u[i]) + inverse(w[q[i]])),
        )
    for step, pins, block, pin, repeat in zip(
        (p, q, inv(H)),
        choices,
        (d, d, 2 * d),
        ([1, 1], [3, 3], [2]),
        ([1, 2], [4, 3], [-2, -1]),
    ):
        for orbit in parts(step):
            use_pin = any(i in pins for i in orbit)
            for i in orbit if use_pin else orbit[:1]:
                start = block + i
                j, row = traverse(start, pin if use_pin else repeat * len(orbit))
                assert j == start
                rows.append(row)
    return rows


def test_slots(p, q, H, choices, *, kill=False):
    d = len(p)
    u = [[i + 1] for i in range(d)]
    w = [[i + d + 1] for i in range(d)]
    z = [[i + 2 * d + 1] for i in range(d)]
    abstract = equations(p, q, H, choices, u, w, z)
    native = original(p, q, H, choices, u, w, z, full=True)
    assert 6 * d - rank(native) == 3 * d - rank(abstract)
    if kill:
        eliminate(abstract, 3 * d)
        eliminate(native, 6 * d)
    # The conjugation rows hold as literal free identities for these turns.
    w = [[i + 1 for i in along(p, p[j])] for j in range(d)]
    t = [[i + 1 for i in along(inv(q), inv(q)[j])] * 2 for j in range(d)]
    z = [free(a + inverse(b)) for a, b in zip(t, w)]
    assert relators(original(p, q, H, choices, u, w, z)) == relators(
        equations(p, q, H, choices, u, w, z)
    )
    return u, w, z


def expansion(sigma, alpha, beta, theta, choices, *, kill=False):
    d = len(sigma)
    q = inv(alpha)
    u, w, z = test_slots(sigma, q, beta, choices, kill=kill)
    p2 = tuple(range(d, 3 * d)) + sigma
    q2 = tuple(range(d, 2 * d)) + perm(d) + tuple(2 * d + i for i in q)
    h2 = (
        mul(inv(theta), beta, theta)
        + tuple(2 * d + i for i in theta)
        + tuple(d + i for i in inv(theta))
    )
    assert plane(mul(q2, p2), mul(q2, h2))
    p_pins, q_pins, h_pins = choices
    ch2 = (
        {k * d + i for k in range(3) for i in p_pins},
        {2 * d + i for i in q_pins},
        {inv(theta)[i] for i in h_pins},
    )
    A = [free(w[q[i]] + u[i] + inverse(w[i])) for i in theta]
    wb = [w[i] for i in inv(sigma)]
    wa = [free(inverse(a) + b + a) for a, b in zip(A, wb)]
    za = [z[i] for i in theta]
    zb = [free(a + b + inverse(a)) for a, b in zip(A, za)]
    u2 = A + [inverse(x) for x in A] + u
    w2 = wa + wb + w
    z2 = za + zb + z
    expected = relators(equations(sigma, q, beta, choices, u, w, z))
    actual = relators(equations(p2, q2, h2, ch2, u2, w2, z2))
    # Evaluate pins at every origin, since the smallest named point may move.
    assert expected == actual, (
        sigma,
        alpha,
        beta,
        theta,
        choices,
        expected - actual,
        actual - expected,
    )
    if kill:
        test_slots(p2, q2, h2, ch2, kill=True)


def trials():
    rng = Random(39141)
    odd = 0
    for d in range(1, 13):
        for j in range(8):
            p, E, s = sample(rng, d, j)
            if j == 0:
                p = perm(d, tuple(range(d if d % 2 else d - 1)))
                E = p
                s = partner(E, rng)
            X, J = split(s, rng)
            odd += quotient(p, E, J, X)

    for d in range(1, 10):
        for _ in range(6):
            alpha = tuple(rng.sample(range(d), d))
            L = tuple(rng.sample(range(d), d))
            R = partner(L, rng)
            sigma, beta = mul(L, alpha), mul(R, alpha)
            theta = mul(inv(L), split(mul(L, R), rng)[0])
            choices = tuple(
                {i for o in parts(step) if rng.randrange(2) for i in o}
                for step in (sigma, alpha, beta)
            )
            expansion(sigma, alpha, beta, theta, choices)
    return odd


if __name__ == "__main__":
    print(
        f"96 all-loop tests including {trials()} odd cases, and 54 expansions passed."
    )
    for d in range(1, 7):
        p = perm(d, tuple(range(d)))
        for theta in (perm(d), inv(p)):
            expansion(
                p, perm(d), perm(d), theta, (set(), {0}, set(range(d))), kill=True
            )
    print("Direct free eliminations passed on the expanded examples.")
