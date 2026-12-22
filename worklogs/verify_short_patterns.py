"""A bounded cycle construction with noncrossing pages and prescribed patterns."""

from itertools import permutations

from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs
from verify_unavoidable_cotree_patterns import chain, concatenate, reversed_packet


def successor_cycle(P, x):
    r = [x]
    while P[r[-1]] != x:
        r.append(P[r[-1]])
    return r


def first_return(P, n):
    X = []
    for i in range(n):
        j = P[i]
        while j >= n:
            j = P[j]
        X.append(j)
    return tuple(X)


def init(order, L=17):
    v = [0] + [(i - 1) * L + j + 1 for i in order for j in range(L)]
    assert len(v) % 2 == 0 and all(i % 2 == x % 2 for i, x in enumerate(v))
    a = tuple(i // 2 for i in v[::2])
    b = tuple(i // 2 for i in v[1::2])
    k = len(a)
    T = cyc(k, tuple(range(k)))
    alpha = mul(inv(a), b)
    beta = mul(inv(a), T, b)
    gamma = mul(T, inv(alpha))
    J = [inv(a)[((i - 1) * L + 7) // 2] for i in range(1, len(order) + 1)]
    return (T, beta, gamma), J


def check(data):
    T, b, g = data
    n = len(T)
    S = mul(b, inv(T), g)
    assert c(T) == c(S) == 1
    assert all(c(x) + c(mul(T, inv(x))) == n + 1 for x in [b, g])
    return S


def split(data, x, buffer=True):
    T, b, g = data
    u = len(T)
    v = u + 1
    q = u + 2
    C = successor_cycle(b, x)
    assert len(C) > 3
    # introduce u,v, optionally q, before x in T
    out = list(T) + [v, q if buffer else x] + ([x] if buffer else [])
    out[inv(T)[x]] = u
    B = list(b) + [x, x] + ([q] if buffer else [])
    B[C[-1]] = u
    B[u] = C[2]
    B[C[1]] = v
    B[v] = x
    G = list(g) + [q if buffer else x, v] + ([u] if buffer else [])
    if not buffer:
        G[inv(g)[x]] = u
    return tuple(out), tuple(B), tuple(G)


def dual(data):
    T, b, g = data
    return inv(T), inv(g), inv(b)


def step(data, x, dualstep=False, buffer=True):
    old = check(data)
    m = len(old)
    mid = dual(data) if dualstep else data
    out = split(mid, x, buffer)
    out = dual(out) if dualstep else out
    S = check(out)
    assert first_return(out[0], m) == data[0]
    assert first_return(S, m) == old
    return out


def protect(order, L=17):
    data, J = init(order, L)
    K = [data[0][i] for i in J]
    for i, j in zip(J, K):
        data = step(data, j, True, False)
        data = step(data, i)
    for d in (False, True):
        while True:
            z = next((z for z in orbs(data[1 + d]) if len(z) > 3), None)
            if z is None:
                break
            data = step(data, z[0], d)
    T, b, g = data
    S = check(data)
    alpha = mul(inv(g), T)
    for i, j in zip(J, K):
        assert S[i] == T[i] == j and alpha[i] == i and alpha[j] == j
        assert g[i] == b[i] == j
    assert [successor_cycle(T, 0).index(i) for i in J] == [
        sorted(successor_cycle(T, 0).index(i) for i in J)[order.index(k + 1)]
        for k in range(len(J))
    ]
    assert [i for i in successor_cycle(S, 0) if i in J] == J
    return data, J


def build(data, J):
    T, b, g = data
    S = check(data)
    n = len(T)
    alpha = mul(inv(g), T)
    q = inv(alpha)
    vx = inv(tuple(successor_cycle(S, 0)))
    vy = inv(tuple(successor_cycle(T, 0)))

    def x(i):
        return 2 * vx[i]

    def y(i):
        return 2 * n + 2 * vy[i]

    D = cyc(4 * n, tuple(range(4 * n)))
    B = cyc(
        4 * n,
        *[(x(i), y(i)) for i in range(1, n)],
        *[(x(i) + 1, y(q[i]) + 1) for i in range(n)],
    )
    A = mul(B, D)
    F = cyc(4 * n, *[(x(i), x(i) + 1) for i in range(n)])
    h = mul(F, cyc(4 * n, *[(y(i) + 1, y(b[i])) for i in range(n)]))
    assert max(map(len, orbs(A))) <= 6 and o(h, B) == 1
    assert all(
        A[A[x(i)]] == x(g[i]) and A[A[x(i) + 1]] == x(alpha[b[q[i]]]) + 1
        for i in range(n)
    )
    for H in (F, mul(F, h)):
        P = mul(inv(A), H, A)
        assert c(mul(P, H, D)) == 1 + 2 * (4 * n - c(H))
    for i in J:
        j = T[i]
        assert A[A[x(i)]] == x(j) and A[A[x(i) + 1]] == x(j) + 1
        assert x(i) + 2 == x(j) and y(i) + 2 == y(j)
        for k in (i, j):
            assert A[y(k) - 1] == x(k) and A[y(k)] == x(k) + 1
    return A, h, F


def join(block):
    A0, _h0, _F0 = block
    n = len(A0)
    rev = reversed_packet(*block)
    copies = [block, rev, block, rev]
    A, h, F = concatenate(copies)
    D = cyc(4 * n, *[tuple(range(i * n, (i + 1) * n)) for i in range(4)])
    B = mul(A, inv(D))
    assert max(map(len, orbs(A))) <= 6
    contacts = []
    for i in range(4):
        options = [
            z[0] for z in orbs(B) if z[0] // n == i and len(z) <= (4 if i % 2 else 1)
        ]
        assert len(options) >= 2
        contacts.append(options[:2])
    for j in range(3):
        D = mul(cyc(4 * n, (contacts[j][1], contacts[j + 1][0])), D)
    B = mul(A, inv(D))
    assert c(D) == 1 and max(map(len, orbs(B))) <= 6
    for H in (F, mul(F, h)):
        P = mul(inv(A), H, A)
        assert c(mul(P, H, D)) == 1 + 2 * (4 * n - c(H))
    for j in range(4):
        restricted = [i - j * n for i in successor_cycle(D, j * n) if i // n == j]
        assert restricted == list(range(n))
    # Singletons successively kill every letter, over arbitrary groups.
    pending = [set() for _ in range(4 * n)]
    count = []
    targets = []
    for P in (A, B):
        for z in orbs(P):
            for x in z:
                pending[min(x, h[x])].add(len(count))
            count.append(len(z))
            targets.append([min(x, h[x]) for x in z])
    queue = [i for i, k in enumerate(count) if k == 1]
    done = set()
    for i in queue:
        if count[i] != 1:
            continue
        x = next(y for y in targets[i] if y not in done)
        done.add(x)
        for j in pending[x]:
            count[j] -= targets[j].count(x)
            if count[j] == 1:
                queue.append(j)
    assert len(done) == 2 * n


def main():
    examples = [pi for n in range(1, 4) for pi in permutations(range(n))]
    examples.append((4, 0, 3, 1, 2))
    marks = 0
    for pi in examples:
        v, _sel = chain(pi)
        data, J = protect(v)
        A, h, F = build(data, J)
        join((A, h, F))
        marks += len(J)
    print("Bounded return patterns", len(examples), "protected pairs", marks)


if __name__ == "__main__":
    main()
