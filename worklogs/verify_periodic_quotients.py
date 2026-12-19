"""Check both noncommuting periodic quotients against the raw seven-block rows."""

from itertools import permutations

from verify_cyclic_long_return import check
from verify_positive_tree_branch_extension import cycles, cyclic_word, inverse
from verify_seven_block_lifts import mul


def classes(p, q):
    lab = {}
    for i in range(len(p)):
        todo = [i]
        while todo:
            v = todo.pop()
            if v not in lab:
                lab[v] = i + 1
                todo.extend((p[v], q[v]))
    return lab


def verify(a, b, s):
    n = len(a)
    c = mul(inverse(s), b)
    ci = inverse(c)
    if mul(s, a, inverse(s)) != mul(c, c, a, c):
        return 0
    check(a, b, s)
    u = mul(ci, a, c)
    q = mul(c, c, c)
    assert mul(inverse(q), b) == mul(u, b, inverse(u))
    total = 0
    for h in (b, u):
        z = classes(h, q)
        total += len(set(z.values()))
        y = [z[i] for i in range(n)] if h == u else [z[j] for j in inverse(u)]
        for j in range(n):
            row = (
                -y[j],
                y[u[j]],
                y[u[ci[b[j]]]],
                y[u[ci[ci[b[j]]]]],
                y[inverse(q)[b[j]]],
            )
            i = b[j]
            assert cyclic_word(row) == cyclic_word((z[i], z[ci[i]], z[ci[ci[i]]]))
    t = sum(len(row) % 3 == 0 for row in cycles(c))
    assert len(cycles(q)) == len(cycles(c)) + 2 * t
    assert total >= len(cycles(q)) + 1
    return 1


def main():
    total = 0
    for n in range(1, 6):
        full = tuple(range(1, n)) + (0,)
        for a in permutations(range(n)):
            b = mul(inverse(a), full)
            if len(cycles(a)) + len(cycles(b)) == n + 1:
                for s in permutations(range(n)):
                    total += verify(a, b, s)
    assert verify((6, 3, 2, 4, 1, 5, 0), (0, 1, 3, 2, 5, 6, 4), (5, 6, 4, 0, 3, 2, 1))
    print(
        f"Verified both quotients and cycle estimates on {total + 1} inputs including a rotation of order ten."
    )


if __name__ == "__main__":
    main()
