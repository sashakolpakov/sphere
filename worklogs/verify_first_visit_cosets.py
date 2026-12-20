"""Check first visits, signed path elimination and a subgroup of registrations."""

from random import Random

from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm


def reduce_free(word):
    out = []
    for v in word:
        if out and v == -out[-1]:
            out.pop()
        else:
            out.append(v)
    return out


def inverse(w):
    return [-v for v in reversed(w)]


def nullity(n, words):
    pivots = {}
    for word in words:
        x = 0
        for v in word:
            x ^= 1 << (abs(v) - 1)
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()] = x
    return n - len(pivots)


def visits(g, chosen, alpha):
    # Link e starts at site alpha[e]. Words use one-based site letters.
    words = []
    ends = [[] for _ in g]
    assert all(chosen.intersection(c) for c in orbits(g))
    for e, i in enumerate(alpha):
        w = []
        while True:
            i = g[i]
            w.append(i + 1)
            if i in chosen:
                break
        ends[i].append((len(w), e))
        words.append(w)
    return words, [[e for _, e in sorted(row)] for row in ends]


def plane(u, H, T):
    n = len(u)
    rot = [-1] * (4 * n)
    for i in range(n):
        ports = (
            [2 * i]
            + [2 * (n + j) for j in H[i]]
            + [2 * (n + j) + 1 for j in reversed(T[i])]
            + [2 * inv(u)[i] + 1]
        )
        for v, w in zip(ports, ports[1:] + ports[:1], strict=True):
            rot[v] = w
    flip = tuple(i ^ 1 for i in range(4 * n))
    return len(list(orbits(rot, flip))) == 1 and cycles(mul(rot, flip)) == n + 2


def read(ends, alpha):
    p = [-1] * len(ends)
    for row in ends:
        if row:
            for x, y in zip(row, row[1:] + [ends[alpha[row[-1]]][0]], strict=True):
                p[x] = y
    assert set(p) == set(range(len(p)))
    return tuple(p)


def path_words(p, q, eps, defect):
    exceptional = {e for e, sign in enumerate(eps) if sign}
    successor = {p[e]: q[e] for e, sign in enumerate(eps) if not sign}
    # Index paths by their first link. A closed component has no first link.
    owner = {}
    for e in exceptional:
        i = q[e]
        while True:
            assert i not in owner
            owner[i] = q[e]
            if i not in successor:
                break
            i = successor[i]
    if len(owner) < len(p):
        assert defect
        return None
    arrivals = {q[e]: e for e in exceptional}
    step = {owner[p[e]]: q[e] for e in exceptional}
    marked = {owner[e] for e in exceptional}
    if any(owner[arrivals[r]] != r or eps[arrivals[r]] != -1 for r in marked):
        return None
    assignment = {r: [r + 1] for r in marked}
    rows = {}
    for r in marked:
        tails = []
        z = step[r]
        while z not in marked:
            tails.append(z)
            z = step[z]
        word = [-eps[arrivals[a]] * (owner[arrivals[a]] + 1) for a in tails]
        rows[r] = [r + 1] + word
        for k, a in enumerate(tails):
            assignment[a] = inverse(word[k + 1 :])
    if set(assignment) != set(step):
        assert defect
        return None
    # Freely substitute into every link equation. Only the outgoing
    # equations of marked paths can survive, in the specified order.
    for e in exceptional:
        a, b, c = (owner[i] for i in (p[e], q[e], e))
        w = assignment[a] + [-eps[e] * (c + 1)] + inverse(assignment[b])
        assert reduce_free(w) == reduce_free(rows.get(a, []))
    assert nullity(len(marked), rows.values()) == defect
    tails = [abs(j) - 1 for w in rows.values() for j in w[1:]]
    if len(set(tails)) == len(tails) == len(marked) - 1:
        tree = marked.difference(tails)
        old = set()
        while old != tree:
            old = set(tree)
            for r in old:
                tree.update(abs(j) - 1 for j in rows[r][1:])
        assert (tree == marked) == (defect == 0)
    return rows


def check(h, t, C, D, alpha):
    u = mul(inv(t), h)
    left, H = visits(h, C, alpha)
    right, T = visits(t, D, alpha)
    p, q = read(H, alpha), read(T, alpha)
    assert mul(alpha, inv(p), inv(alpha)) == h
    assert mul(alpha, inv(q), inv(alpha)) == t
    assert mul(alpha, q, inv(p), inv(alpha)) == u
    eps = [int(i in D) - int(i in C) for i in alpha]
    old = [w + inverse(z) for w, z in zip(left, right, strict=True)]
    new = []
    # Each side alone is an invertible change of free generators.
    images = []
    for chosen, pred, words in ((C, p, left), (D, q, right)):
        table = {
            i + 1: [pred[e] + 1] + ([] if i in chosen else [-1 - e])
            for e, i in enumerate(alpha)
        }
        for e, word in enumerate(words):
            assert reduce_free(v for i in word for v in table[i]) == [e + 1]
        images.append(table)
    for e, i in enumerate(alpha):
        w = images[0][i + 1] + inverse(images[1][i + 1])
        sign = [-eps[e] * (e + 1)] if eps[e] else []
        rel = [p[e] + 1] + sign + [-1 - q[e]]
        assert reduce_free(w) == reduce_free(rel)
        new.append(rel)
    d = nullity(len(h), old)
    assert d == nullity(len(h), new)
    return plane(u, H, T), path_words(p, q, eps, d), d


def switches(n):
    # The numerical test alone permits arbitrary simultaneous permutations
    # of the A and B sites. The old group has the separated-set character.
    A, B, Z = [list(range(i * n, (i + 1) * n)) for i in range(3)]
    p, q = tuple(B + Z[1:] + Z[:1] + A), tuple(Z + A + B)
    C, D = set(B + Z), set(A + Z)
    initial = perm(3 * n)
    u = mul(q, inv(p))
    _, H = visits(inv(p), C, initial)
    _, T = visits(inv(q), D, initial)
    assert cycles(u) == 1
    for k in range(2, n + 1):
        tau = perm(3 * n, A[:k], B[:k])
        p1, q1 = read(H, tau), read(T, tau)
        assert p1 == mul(p, perm(3 * n, B[:k]))
        assert q1 == mul(q, perm(3 * n, A[:k]))
        assert mul(tau, q1, inv(p1), inv(tau)) == u
        h = mul(tau, inv(p1), inv(tau))
        t = mul(tau, inv(q1), inv(tau))
        assert visits(h, C, tau)[1] == H and visits(t, D, tau)[1] == T
        support = set(A[:k] + B[:k])
        for e in initial:
            used = {j % n for j in (e, p[e], q[e]) if j in support}
            assert len(used) <= 1
            eps = int(e in D) - int(e in C)
            f = mul(perm(3 * n, A[:k]), inv(perm(3 * n, B[:k])))[e]
            assert tau[p[e]] == p[inv(q)[tau[q[f]]]]
            assert (p[e] in support) - (q[e] in support) == eps * (e in support)


def main():
    all6 = set(range(6))
    # The same two-root cancellation in positive and mixed-sign charts.
    cases = [
        ((0, 1, 3, 2, 5, 4), (3, 4, 5, 0, 1, 2), all6, {0, 1, 2}),
        ((1, 0, 4, 2, 5, 3), (3, 4, 5, 1, 0, 2), all6 - {5}, {0, 1, 2, 5}),
    ]
    assert check(*cases[0], perm(6)) == (True, {0: [1], 1: [2, 1]}, 0)
    assert check(*cases[1], perm(6)) == (True, {0: [1], 1: [2, -1]}, 0)
    rng = Random(61948)
    signed = 0
    for n in (1, 2, 4, 7, 11, 19):
        for _ in range(80):
            h, t, alpha = (tuple(rng.sample(range(n), n)) for _ in range(3))
            C, D = (
                {rng.choice(c) for c in orbits(g)}
                | {i for i in range(n) if rng.randrange(2)}
                for g in (h, t)
            )
            signed += bool(C - D and D - C)
            check(h, t, C, D, alpha)
    switches(8)
    print("First visits, free substitutions, paths and separated switches verified.")
    print(signed, "mixed-sign inputs, plus both plane tree examples.")


if __name__ == "__main__":
    main()
