"""Prescribed patterns in every one-strand record. Standard library only."""

from collections import deque
from itertools import combinations, permutations

from verify_two_hub_rotations import c, cyc, inv, mul, o


def interlace(e, f):
    i, j = sorted(e)
    u, v = f
    return (i < u < j) != (i < v < j)


def append_target(order, reserved, target, outside=False):
    """Insert a new chain vertex in the prescribed slot of the linear order."""
    old = len(order)
    pos = {a: i for i, a in enumerate(order)}

    # Edges j -- j+1, in one-based chain indices, use side j mod 2.
    def face(side, j):
        return side, tuple(
            k
            for k in range(1, old)
            if k % 2 == side and (pos[k] < j) != (pos[k + 1] < j)
        )

    adj = {}
    for j in range(1, old + 1):
        a, b = face(0, j), face(1, j)
        adj.setdefault(a, []).append((b, j))
        adj.setdefault(b, []).append((a, j))
    start = face(old % 2, pos[old] + 1)
    goal = old if outside else reserved[target]
    ends = {face(0, goal)} if outside else {face(i, goal) for i in range(2)}
    reached = {start: []}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v, j in adj[u]:
            if v not in reached:
                reached[v] = reached[u] + [j]
                queue.append(v)
    assert len(reached) == len(adj)
    path = min((reached[v] for v in ends), key=len)
    added = {}
    for j in path:
        added[j] = old + 1
        old += 1
    before = len(order)
    out = []
    fresh = {}
    mark = old + 1
    for j in range(1, before + 1):
        out.append(order[j - 1])
        if j in added:
            out.append(added[j])
        if j == goal:
            out.append(mark)
        for k, slot in reserved.items():
            if slot == j and k != target:
                fresh[k] = len(out) - int(j == goal and k < target)
    return out, fresh, mark


def chain(pattern):
    order = [1]
    reserved = dict.fromkeys(pattern, 1)
    selected = []
    for k in pattern:
        order, reserved, t = append_target(order, reserved, k)
        selected.append(t)
    order, _, _ = append_target(order, {}, -1, True)
    assert len(order) % 2 and order[0] == 1 and order[-1] == len(order)
    pos = {x: i for i, x in enumerate(order)}
    for side in (0, 1):
        chords = [(pos[i], pos[i + 1]) for i in range(1, len(order)) if i % 2 == side]
        assert not any(interlace(a, b) for a, b in combinations(chords, 2))
    ranks = [pos[i] for i in selected]
    assert [sorted(ranks).index(x) for x in ranks] == list(pattern)
    return order, selected


def packet(order):
    L = 4 * len(order) + 9
    n = L * len(order)
    d = 2 * n + 2
    U = list(range(1, n + 1))
    V = [0] * n
    for j, i in enumerate(order):
        for s in range(L):
            V[(i - 1) * L + s] = n + 2 + j * L + s
    B = cyc(d, *zip(U, V))
    D = cyc(d, tuple(range(d)))
    A = mul(B, D)
    X = [(0, U[0])] + list(zip(U[1::2], U[2::2]))
    Y = [(n + 1, V[-1])] + list(zip(V[::2], V[1::2]))
    h, F = cyc(d, *(X + Y)), cyc(d, *X)
    assert c(A) <= 2 * len(order) + 2
    assert o(h, B) == 1 and B[0] == 0 and B[n + 1] == n + 1
    for j in range(len(order)):
        internal = [i for i in range(j * L + 1, (j + 1) * L - 1) if i % 2 == 1]
        assert len(internal) > c(A)
        for i in internal:
            assert h[U[i]] == U[i + 1]
            for t in (i, i + 1):
                assert A[V[t] - 1] == U[t]
                assert V[t] - V[t - 1] == 1
    return A, h, F


def reversed_packet(A, h, F):
    d = len(A)
    D = cyc(d, tuple(range(d)))
    V = tuple(-i % d for i in range(d))
    return mul(V, A, inv(D), V), mul(V, h, V), mul(V, F, V)


def check_full(A, h, F):
    d = len(A)
    D = cyc(d, tuple(range(d)))
    for X in (F, mul(F, h)):
        p = mul(inv(A), X, A)
        assert c(mul(p, X, D)) == 1 + 2 * (d - c(X))


def concatenate(blocks):
    out = [[], [], []]
    for block in blocks:
        d = len(out[0])
        for L, P in zip(out, block):
            L.extend(d + i for i in P)
    return tuple(map(tuple, out))


def check_words(A, h, F):
    from verify_cross_cycle_label_exchanges import reduced_group
    from verify_one_conjugator_words import positive

    D = cyc(len(A), tuple(range(len(A))))
    assert not reduced_group(*positive(A, mul(A, inv(D)), h))[0]


def main():
    count = 0
    for n in range(1, 6):
        for pi in permutations(range(n)):
            order, _selected = chain(pi)
            count += 1
            if n > 4:
                continue
            p = packet(order)
            q = reversed_packet(*p)
            for block in (p, q, concatenate((p, q, p, q))):
                check_full(*block)
            if n <= 2:
                check_words(*concatenate((p, q)))
    print("Prescribed patterns", count)


if __name__ == "__main__":
    main()
