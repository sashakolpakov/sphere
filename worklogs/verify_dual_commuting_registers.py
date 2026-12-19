"""Check signed transports and both based maps in the commuting registers."""

from itertools import permutations, product

from verify_cross_cycle_label_exchanges import smith
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul

# Words below are in traversal order, with letters r,s,v numbered 1,2,3.
R = (1,)
H = (2, 1, 3)
K = R + H
HORIZONTAL = (-2, 3)
ALPHA = (-2, -3, -1)
BETA = (-1, -2, -3)


def inverse(word):
    return tuple(-i for i in reversed(word))


def substitute(word, image):
    return tuple(
        y
        for x in word
        for y in (image if x == 1 else inverse(image) if x == -1 else (x,))
    )


def reduced(word):
    # Reduced normal form in Z * Z^2 as triples of integer exponents.
    answer = []
    for x in word:
        pos = abs(x) - 1
        if not answer or (pos == 0) != bool(answer[-1][0]):
            answer.append([0, 0, 0])
        answer[-1][pos] += 1 if x > 0 else -1
        if not any(answer[-1]):
            answer.pop()
    return answer


def check_words():
    assert not reduced(substitute(ALPHA, BETA) + inverse(R))
    assert not reduced(substitute(BETA, ALPHA) + inverse(R))
    hp = substitute(H, ALPHA)
    for w, a, v in ((R, (2,), H), (H, (3,), R), (K, hp, K)):
        conjugate = inverse(a) + inverse(v) + a
        assert reduced(substitute(w, ALPHA)) == reduced(conjugate)
    assert reduced(substitute((-1, -2), ALPHA)) == reduced((1, 3))


# S3 table. Products read labels left to right, including on inverse paths.
GROUP = tuple(permutations(range(3)))
MUL = tuple(tuple(GROUP.index(mul(i, j)) for j in GROUP) for i in GROUP)
INV = tuple(GROUP.index(inv(i)) for i in GROUP)


def walk(arrows, i, word):
    value = 0
    for x in word:
        i, g = arrows[x][i]
        value = MUL[value][g]
    return i, value


def all_arrows(positive):
    a = dict(positive)
    for x, row in positive.items():
        back = [None] * len(row)
        for i, (j, label) in enumerate(row):
            back[j] = (i, INV[label])
        a[-x] = tuple(back)
    return a


def steps(arrows, i, pins):
    yield R
    yield H
    if i in pins:
        yield (2,)
    if arrows[-2][i][0] in pins:
        yield (-2,)


def normalize(arrows, image, pins=()):
    # Precompose with the signed word automorphism. Take based potentials
    # from r and H, then test both generators on every edge.
    names = range(len(arrows[1]))
    changed = all_arrows(
        {
            1: tuple(walk(arrows, i, image) for i in names),
            2: arrows[2],
            3: arrows[3],
        }
    )
    d = {0: 0}
    todo = [0]
    for i in todo:
        for w in steps(changed, i, pins):
            j, g = walk(changed, i, w)
            want = MUL[INV[g]][d[i]]
            if j not in d:
                d[j] = want
                todo.append(j)
            assert d[j] == want
    assert len(d) == len(names)
    return all_arrows(
        {
            x: tuple(
                (j, MUL[MUL[INV[d[i]]][g]][d[j]]) for i, (j, g) in enumerate(changed[x])
            )
            for x in (1, 2, 3)
        }
    )


def normalized(r, s, v, x):
    q = mul(inv(s), inv(r))
    return all_arrows(
        {
            1: tuple((i, 0) for i in r),
            2: tuple((j, INV[x[i]]) for i, j in enumerate(s)),
            3: tuple((j, x[q[i]]) for i, j in enumerate(v)),
        }
    )


def solutions(h, s, v, p):
    m = len(s)
    words = list(parts(h))
    ps = mul(p, s)
    for x in product(range(6), repeat=m):
        y = [MUL[x[i]][x[p[i]]] for i in range(m)]
        if any(y[i] != MUL[x[ps[i]]][x[v[i]]] for i in range(m)):
            continue
        for word in words:
            z = 0
            for i in word:
                z = MUL[z][y[i]]
            if z:
                break
        else:
            yield x


def check_access(arrows, x, pins=()):
    n = len(x)
    paths = {0: ()}
    todo = [0]
    for i in todo:
        for w in steps(arrows, i, pins):
            j, z = walk(arrows, i, w)
            assert z == 0
            if j not in paths:
                todo.append(j)
                paths[j] = paths[i] + w
        assert walk(arrows, i, (2, 3)) == walk(arrows, i, (3, 2))
    assert len(paths) == n
    for i, path in paths.items():
        j = arrows[2][i][0]
        loop = path + (2,) + inverse(paths[j])
        assert walk(arrows, 0, loop) == (0, INV[x[i]])
    # Include a nontrivial loop in an access word.
    prefix = (2,) + inverse(paths[arrows[2][0][0]])
    for w in (R, H, K, HORIZONTAL):
        action = tuple(walk(arrows, i, w)[0] for i in range(n))
        for c in parts(action):
            for i in c:
                access = prefix + paths[i]
                assert walk(arrows, 0, access + w * len(c) + inverse(access)) == (0, 0)


def invariants(h, s, v, p):
    n = len(h)
    rows = []
    for i in range(n):
        row = [0] * n
        row[i] += 1
        row[p[i]] += 1
        row[p[s[i]]] -= 1
        row[v[i]] -= 1
        rows.append(row)
    for orbit in parts(h):
        row = [0] * n
        for i in orbit:
            row[i] += 1
            row[p[i]] += 1
        rows.append(row)
    return smith(rows)


def check():
    check_words()
    seen = 0
    noncommuting = 0
    for n in range(2, 6):
        r = tuple((i + 1) % n for i in range(n))
        for h, s in product(permutations(range(n)), repeat=2):
            if mul(h, s) != mul(s, h):
                continue
            v = mul(h, s)
            t = mul(v, r)
            q = mul(inv(s), inv(r))
            assert invariants(h, s, v, q) == invariants(h, s, v, t)
            rotation = mul(t, s)
            if cycles(rotation) + cycles(mul(rotation, r)) != n + 1:
                continue
            seen += 1
            if n > 4:
                continue
            rp = mul(inv(r), inv(v), inv(s))
            old = set(solutions(h, s, v, q))
            new = set(solutions(h, s, v, t))
            for x in old:
                a = normalized(r, s, v, x)
                check_access(a, x)
                b = normalize(a, ALPHA)
                y = tuple(INV[z] for _, z in b[2])
                new.remove(y)
                assert b == normalized(rp, s, v, y)
                check_access(b, y)
                assert normalize(b, BETA) == a
                noncommuting += any(MUL[i][j] != MUL[j][i] for i in x for j in x)
            assert not new
    assert noncommuting
    # Two components, joined by the chosen s edge traversed backwards.
    r = (1, 0, 3, 2)
    s = v = (2, 3, 0, 1)
    h = mul(v, inv(s))
    t, q = mul(v, r), mul(inv(s), inv(r))
    rp = mul(inv(r), inv(v), inv(s))
    pins = (2,)
    old = {x for x in solutions(h, s, v, q) if not x[2]}
    new = {x for x in solutions(h, s, v, t) if not x[2]}
    assert len(old) > 1
    for x in old:
        a = normalized(r, s, v, x)
        check_access(a, x, pins)
        b = normalize(a, ALPHA, pins)
        y = tuple(INV[z] for _, z in b[2])
        new.remove(y)
        assert b == normalized(rp, s, v, y)
        check_access(b, y, pins)
        assert normalize(b, BETA, pins) == a
    assert not new
    # A non-plane comparison separates the nonabelian counts.
    r = (1, 2, 3, 4, 5, 0)
    s = (0, 5, 3, 2, 4, 1)
    v = (0, 3, 1, 5, 4, 2)
    h = mul(v, inv(s))
    assert mul(s, v) == mul(v, s)
    t, q = mul(v, r), mul(inv(s), inv(r))
    H_action = mul(t, s)
    assert cycles(H_action) + cycles(mul(H_action, r)) == 5
    assert invariants(h, s, v, q) == invariants(h, s, v, t)
    assert [sum(1 for _ in solutions(h, s, v, p)) for p in (t, q)] == [22, 16]
    print(seen, "tree inputs,", noncommuting, "noncommuting assignments checked")


if __name__ == "__main__":
    check()
