"""Ordered walk and finite lift checks for one-repeated-unknown-on-a-shortest-permutation-tour.md."""

import itertools
import math
import random


def inverse(p):
    out = [None] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    assert None not in out
    return tuple(out)


def product(p, *others):
    for q in others:
        p = tuple(p[i] for i in q)
    return p


def components(*pp):
    seen = set()
    blocks = []
    for i in range(len(pp[0])):
        if i in seen:
            continue
        part = [i]
        seen.add(i)
        for j in part:
            for p in pp:
                if p[j] not in seen:
                    seen.add(p[j])
                    part.append(p[j])
        blocks.append(part)
    return blocks


def cycles(p):
    return len(components(p))


def rows(f, hs):
    s = [tuple(range(len(f)))]
    for h in hs:
        s.append(product(h, f, s[-1]))
    rho = inverse(hs[0])
    b = product(inverse(f), rho, f, s[-1])
    return [*s, b]


def rotations(words, q=1):
    """Build p, q and t for the subdivided system, voltages 1 modulo q."""
    m = len(words[0])
    width = len(words)
    size = q * m * width

    def dart(g, i, out, role):
        return ((g % q) * m + i) * width + role + size * int(out)

    rotation = [-1] * (2 * size)
    vertex_turn = rotation.copy()
    subdivision_turn = rotation.copy()
    shift = rotation.copy()
    for g, i, out, role in itertools.product(
        range(q), range(m), [False, True], range(width)
    ):
        a = dart(g, i, out, role)
        step = -1 if out else 1
        rotation[a] = dart(g, i, out, (role + step) % width)
        subdivision_turn[a] = dart(g, i, not out, role)
        shift[a] = dart(g + 1, i, out, role)

    for g, i in itertools.product(range(q), range(m)):
        trail = []
        sheet = g
        for role, letters in enumerate(words):
            j = letters[i]
            backward = role == width - 1
            if backward:
                sheet = (sheet - 1) % q
            trail.append(
                (dart(sheet, j, backward, role), dart(sheet, j, not backward, role))
            )
            if not backward:
                sheet = (sheet + 1) % q
        assert sheet == g
        for r, (_, x) in enumerate(trail):
            y = trail[(r + 1) % width][0]
            assert vertex_turn[x] == vertex_turn[y] == -1
            vertex_turn[x] = y
            vertex_turn[y] = x
    assert -1 not in vertex_turn
    return tuple(map(tuple, [rotation, vertex_turn, subdivision_turn, shift]))


def recover(rotation, turn):
    """Incoming poles are given, but not row order or role numbers."""
    m = len(components(rotation)) // 2
    width = len(rotation) // (2 * m)
    arrays = [[None] * m for _ in range(width)]

    def edge(dart):
        return (dart // width) % m

    # At a loop's initial end the turn with both ends initial is either
    # at role 0 or at the negative occurrence. They are adjacent.
    for i in range(m):
        corners = [x for x in range(i * width, (i + 1) * width) if turn[x] < m * width]
        (first,) = [x for x in corners if rotation[x] not in corners]
        assert edge(first) == i
        x = first
        for array in arrays:
            array[i] = edge(x)
            x = turn[(x + m * width) % len(rotation)]
        assert x == first
    s = list(map(tuple, arrays))
    b = s.pop()
    a = product(b, inverse(s[-1]))
    f = product(s[1], a)
    hs = [product(y, inverse(x), inverse(f)) for x, y in itertools.pairwise(s)]
    return f, hs, b


def reduced(*words):
    stack = []
    for w in words:
        for x in w:
            if stack and x == -stack[-1]:
                stack.pop()
            else:
                stack.append(x)
    return tuple(stack)


def rev(w):
    return tuple(-x for x in reversed(w))


def check(f, hs):
    m = len(f)
    d = len(hs)
    ss = rows(f, hs)
    b = ss[-1]
    rotation, turn, subdivide, _ = rotations(ss)
    assert recover(rotation, turn) == (f, hs, b)
    assert len(components(rotation, turn)) == len(components(b, *hs))
    cost = sum(
        m - cycles(product(inverse(x), y))
        for x, y in itertools.pairwise([tuple(range(m)), *hs, b, tuple(range(m))])
    )
    assert cycles(product(rotation, turn)) == (d + 2) * m - cost
    assert cycles(product(rotation, subdivide)) == m * (d + 2)

    a = product(inverse(f), inverse(hs[0]), f)
    pi = product(inverse(a), b, a)
    trajectory = [tuple(range(m)), f]
    for h in hs[1:]:
        trajectory.append(product(h, f, trajectory[-1]))
    assert trajectory[-1] == pi
    # Direct row of (3) and alternate row (5) agree up to conjugation.
    for i in range(m):
        t = (i + 1, -a[i] - 1)
        j = pi[i]
        tj = (j + 1, -a[j] - 1)
        lhs = tuple(perm[i] + 1 for perm in trajectory[:-1])
        # Direct row at a i is p_{a i}, the tail of lhs,
        # then p_j p_{a j}^{-1}. Conjugating by T_i gives (5).
        direct = reduced(tuple(perm[a[i]] + 1 for perm in ss[:-1]), (-b[a[i]] - 1,))
        assert b[a[i]] == a[j]
        assert reduced(lhs, tj, rev(t)) == reduced(t, direct, rev(t))
    return cost


def finite_lift():
    ident = (0, 1)
    swap = (1, 0)
    hs = [ident, swap, swap]
    assert check(ident, hs) == 2
    ss = rows(ident, hs)
    assert ss[-1] == ident
    assert [reduced(tuple(p[i] + 1 for p in ss[:-1]), (-i - 1,)) for i in ident] == [
        (1, 1, 2),
        (2, 2, 1),
    ]
    rot, turn, sub, shift = rotations(ss, q=3)
    old = rotations(ss)
    length = len(old[0])
    assert len(components(rot, turn, sub)) == 1
    assert len(components(rot, turn)) == 3
    assert len(components(rot, sub)) == 6
    assert cycles(product(rot, turn)) == 3 * (2 * 3 + 2)
    assert all(len(c) == 3 for c in components(shift))

    def project(x):
        return x % (length // 2) + (length // 2) * int(x >= 3 * length // 2)

    for perm, base in zip((rot, turn, sub), old[:3], strict=True):
        assert product(shift, perm) == product(perm, shift)
        for i, j in enumerate(perm):
            assert project(j) == base[project(i)]
    # Spanning tree of arrows labelled 1 from sheets 0, 1.
    # All relators use the cyclic reduction i,i,other.
    edge = {(g, i): (2 * g + i + 1,) for g in range(3) for i in ident}
    edge[0, 0] = edge[1, 0] = ()
    for g in range(3):
        edge[(g + 2) % 3, 1] = rev(reduced(edge[g, 0], edge[(g + 1) % 3, 0]))
    residual = [
        reduced(edge[g, 1], edge[(g + 1) % 3, 1], edge[(g + 2) % 3, 0])
        for g in range(3)
    ]
    assert (-5,) in residual and edge[2, 0] == (5,)
    assert all(abs(x) == 5 for w in edge.values() for x in w)


def powers(rng):
    for m in range(1, 11):
        ident = tuple(range(m))
        u = tuple((i + 1) % m for i in range(m))
        for d in range(1, 12):
            if math.gcd(m, d) == 1:
                assert check(u, [ident] * d) == 2 * m - 2
                assert rows(u, [ident] * d)[-1] == tuple((i + d) % m for i in range(m))
            if (d + 2) % m == 0:
                h = tuple(rng.sample(range(m), m))
                f = product(inverse(h), u)
                ss = rows(f, [h] * d)
                b = ss[-1]
                root = product(b, u)
                assert product(root, root) == product(b, inverse(h))
                for i, j in enumerate(u):
                    assert tuple(x[j] for x in ss[:-1]) == tuple(
                        (j + k) % m for k in range(d + 1)
                    )
                    assert b[j] == root[i]


def main():
    rng = random.Random(9302)
    cases = 0
    for m in range(1, 10):
        for d in range(1, 10):
            for _ in range(12):

                def pick(m=m):
                    return tuple(rng.sample(range(m), m))

                check(pick(), [pick() for _ in range(d)])
                cases += 1
    finite_lift()
    powers(rng)
    print(
        f"Checked {cases} tours, powers, signed walks, and a three-sheet kernel lift."
    )


if __name__ == "__main__":
    main()
