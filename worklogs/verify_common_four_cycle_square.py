"""Exercise the orbit bound on arbitrary rotations and the join on matching inputs."""

from itertools import permutations

from verify_four_cycle_rotations import (
    check,
    cycles,
    inverse,
    mul,
    orbit_labels,
    permutation,
    product_plane,
    table,
)


def rotations(tau):
    n = len(tau)
    U = permutation(
        4 * n, [(i, n + i, 2 * n + j, 3 * n + j) for i, j in enumerate(inverse(tau))]
    )
    K = permutation(
        4 * n,
        [(i, 3 * n + i, 2 * n + j, n + tau[i]) for i, j in enumerate(inverse(tau))],
    )
    assert mul(U, U) == mul(K, K)
    return U, K


def cyclic_edges(edges):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)

    def reachable(start, target):
        seen = {start}
        todo = [start]
        for a in todo:
            for b in adj.get(a, []):
                if b not in seen:
                    seen.add(b)
                    todo.append(b)
        return target in seen

    return [reachable(v, u) for u, v in edges]


def test(x, u, k):
    assert product_plane(x, k)
    n = len(x) // 4
    orbit, h = orbit_labels(x, mul(u, u))
    y, _ = orbit_labels(x)
    by_type = [[sum(i // n == j for i in orb) for j in range(4)] for orb in cycles(x)]
    if all(r[0] == r[2] and r[1] == r[3] for r in by_type):
        assert h == 1
    a = cyclic_edges([(y[i], y[k[k[i]]]) for i in range(n)])
    b = cyclic_edges([(y[k[k[k[i]]]], y[k[i]]) for i in range(n)])
    for i in range(n):
        if orbit[i] != orbit[k[i]]:
            assert not (a[i] and b[i])
    assert h <= 1 + 2 * n - sum(a) - sum(b)
    return h


def main():
    for tau in [(0,), (1, 0)]:
        u, k = rotations(tau)
        for x in permutations(range(len(k))):
            if product_plane(x, k):
                test(x, u, k)
    # A pass whose X rotation is unbalanced.
    tau = (1, 0)
    u, k = rotations(tau)
    v = (2, 3, 0, 1, 4, 6, 7, 5)
    assert check(tau, v)
    assert test(mul(v, u), u, k) == 2
    for pi in [(0, 2, 1), (0, 6, 5, 4, 3, 2, 1)]:
        n = len(pi)
        unit = tuple(range(n))
        data = table(pi, [[unit], [unit]])
        tau = tuple((i + 1) % n for i in range(n))
        u, k = rotations(tau)
        x = mul(mul(data.s, data.r), u)
        swap = permutation(4 * n, [(1, 2 * n)])
        x0 = mul(swap, x)
        assert product_plane(x, k) and product_plane(x, inverse(u))
        assert product_plane(x0, inverse(u))
        assert test(x0, u, k) == 1
    print("Checked common squares, directed cycles, splitting and an unbalanced pass.")


if __name__ == "__main__":
    main()
