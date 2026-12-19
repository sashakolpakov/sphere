"""Check the square-zero decoder and a family with deeply nested cancellations."""

from itertools import permutations, product

from verify_five_directed_returns import parts
from verify_four_block_full_return import chart, check_lift, path
from verify_uniform_eight_cycle import cycles, inv, inverse, perm


def reduce_linear(word):
    stack = []
    for a in word:
        if stack and stack[-1] == -a:
            stack.pop()
        else:
            stack.append(a)
    return tuple(stack)


def encode(P, Q, X):
    d = len(X)
    S = path(Q, X)
    Qprime = path(P, Q, inv(P))
    assert chart(P, X) and cycles(S) == 1
    assert cycles(Q) + cycles(X) == d + 1 and chart(inv(Qprime), S)
    vertices = parts(X)
    v = {i: min(c) + 1 for c in vertices for i in c}
    a = [v[j] for j in inv(P)]

    # Work with genuine independent free letters, including at the root.
    f = {v[0]: ()}
    i = 0
    for _ in range(d):
        word = reduce_linear((*f[v[i]], -a[i], a[Q[i]]))
        i = S[i]
        assert f.setdefault(v[i], word) == word
    assert i == 0 and len(f) == len(vertices)

    # Independently iterate z_V -> F_V and test each rooted difference.
    def image(word):
        return reduce_linear(
            t for j in word for t in (f[j] if j > 0 else inverse(f[-j]))
        )

    zero = all(not image(w) for w in f.values())
    assert zero == all(f[a[i]] == f[a[Q[i]]] for i in range(d))
    if not zero:
        return None

    tau = []
    back = inv(X)
    longest = 0
    for i in range(d):
        j, raw = i, []
        while True:
            raw.extend((-a[j], a[Q[j]]))
            j = S[j]
            assert reduce_linear(raw) == reduce_linear((*inverse(f[v[i]]), *f[v[j]]))
            if f[v[j]] == f[v[i]]:
                break
            assert reduce_linear(raw)
        assert not reduce_linear(raw) and raw[0] == -raw[-1]
        longest = max(longest, len(raw) // 2)
        tau.append(back[j])
        assert a[tau[-1]] == a[i]

    # Send just a permutation in each fibre and the unoriented blocks.
    blocks = [frozenset(c) for c in parts(Qprime)]
    return tuple(tau), blocks, longest


def decode(P, X, tau, blocks):
    T = path(tau, X)
    cycles_out = []
    for c in parts(T):
        used = 0
        for block in blocks:
            row = [i for i in c if i in block]
            if row:
                assert len(row) == len(block)
                cycles_out.append(row)
                used += len(row)
        assert used == len(c)
    Qprime = perm(len(X), *cycles_out)
    assert cycles(Qprime) + cycles(path(inv(Qprime), T)) == len(X) + cycles(T)
    return path(inv(P), Qprime, P)


def nested(m):
    """The Q path runs down one rail, across the middle and back up the other."""
    d = 4 * (2 * m + 1)
    left = [4 * i for i in range(m)]
    right = [4 * (2 * m - i) for i in range(m)]
    c = 4 * m
    x = [(i, i + 2, i + 3, i + 1) for i in left]
    x += [(j, j + 1, j + 3, j + 2) for j in right]
    x.append((c, c + 1, c + 2, c + 3))
    q = []
    p = [(left[0] + 1, right[0] + 1), (c + 2, c + 3)]
    for t, (i, j) in enumerate(zip(left, right)):
        a = left[t + 1] + 1 if t + 1 < m else c
        b = right[t + 1] + 1 if t + 1 < m else c + 1
        q.extend([(i, a), (j, b)])
        p.extend([(i, i + 2), (j, i + 3), (a, j + 2), (b, j + 3)])
    return perm(d, *p), perm(d, *q), perm(d, *x)


def main():
    tested = 0
    for d in range(1, 5):
        for P, Q, X in product(permutations(range(d)), repeat=3):
            S = path(Q, X)
            if not (
                cycles(S) == 1
                and cycles(Q) + cycles(X) == d + 1
                and chart(P, X)
                and chart(path(P, inv(Q), inv(P)), S)
            ):
                continue
            code = encode(P, Q, X)
            if code:
                assert decode(P, X, *code[:2]) == Q
                tested += 1

    for m in (1, 2, 3, 6, 12, 30):
        P, Q, X = nested(m)
        assert all(Q[i] == i or Q[P[i]] == P[i] for i in range(len(P)))
        tau, blocks, longest = encode(P, Q, X)
        assert decode(P, X, tau, blocks) == Q
        assert longest >= 2 * m
        if m <= 6:
            assert check_lift(P, Q, X) == 0
    print("Square-zero return codes, largest tested first return", tested, longest)


if __name__ == "__main__":
    main()
