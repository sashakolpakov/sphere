"""Check both local maps, the word recursion and small boundary swaps."""

from itertools import product

from verify_primitive_dihedral_walk import cyclic_order, reduce_word


def inverse(word):
    return tuple(-x for x in reversed(word))


def multiply(*words):
    # Free reduction only, with no cyclic cancellation in an open product.
    out = []
    for word in words:
        for x in word:
            if out and out[-1] == -x:
                out.pop()
            else:
                out.append(x)
    return tuple(out)


def matching_table(n, swapped):
    last = 2 * n - 1
    match = {name: {} for name in "PQSR"}
    for i in range(last):
        small, large = ("R", "S") if i % 2 else ("Q", "P")
        for name, a, b in ((small, i, i + 1), (large, max(i - 1, 0), min(last, i + 2))):
            if swapped and i % 2:
                a, b = [1 - x if x in (0, 1) else x for x in (a, b)]
            assert a not in match[name] and b not in match[name]
            match[name][a] = b
            match[name][b] = a
    return match


def check_chart(table, types, n, reverse):
    order = {}
    for x in range(2 * n):
        slots = [k for k in types if x in table[k]]
        if reverse(x):
            slots.reverse()
        for k, j in zip(slots, slots[1:] + slots[:1], strict=True):
            order[x, k] = j
    pending = set(order)
    faces = 0
    while pending:
        faces += 1
        start = dart = next(iter(pending))
        while dart in pending:
            pending.remove(dart)
            x, k = dart
            y = table[k][x]
            dart = y, order[y, k]
        assert dart == start
    assert faces + 2 * n - len(order) // 2 == 2
    seen = {0}
    for _ in range(2 * n):
        seen |= {table[k][x] for k in "PQ" for x in seen}
    assert len(seen) == 2 * n


def check_charts(n):
    rows = matching_table(n, True)
    cols = matching_table(n, False)
    for i in range(2 * n):
        check_chart(cols, [k for k in rows if i in rows[k]], n, lambda _, i=i: i < 2)
        check_chart(rows, [k for k in cols if i in cols[k]], n, lambda x: x < 2)


def check_extension(n):
    last = 2 * n - 1
    x = [[() for _ in range(last)] for _ in range(last + 1)]
    for j in range(1, last, 2):
        x[1][j] = (j,)
    for k in range(2, last + 1):
        for j in range((k - 1) % 2, last, 2):
            x[k][j] = x[k - 1][j]
        for j in range(k % 2, last, 2):
            left = x[k][j - 1] if j > 0 else ()
            right = x[k][j + 1] if j + 1 < last else ()
            x[k][j] = multiply(
                inverse(left), *x[max(0, k - 3)][max(0, j - 1) : j + 2], inverse(right)
            )
    g = [[multiply(*row[:j]) for j in range(last + 1)] for row in x]
    for i, j in product(range(last + 1), repeat=2):
        assert g[i][j] == inverse(g[j][i])
    table = matching_table(n, False)
    for t in table.values():
        for (a, b), (c, d) in product(t.items(), repeat=2):
            assert multiply(inverse(g[a][c]), g[a][d]) == multiply(
                inverse(g[b][c]), g[b][d]
            )


def check_group(n):
    rows = matching_table(n, True)
    cols = matching_table(n, False)
    size = 2 * n

    def edge(i, j):
        return size * i + j + 1

    words = []
    for k in rows:
        for (a, b), (c, d) in product(rows[k].items(), cols[k].items()):
            if a < b and c < d:
                words.append((edge(a, c), -edge(b, c), edge(b, d), -edge(a, d)))
    assert len(words) == 2 * n * n + 2 * (n - 1) ** 2
    words.extend((edge(i, j),) for i, j in product(range(size), repeat=2) if i * j == 0)
    assert all(reduce_word(word) == word for word in words)
    assert cyclic_order(set(range(1, size * size + 1)), words) == 1


if __name__ == "__main__":
    for n in (3, 5, 7, 9, 11, 13):
        check_charts(n)
        check_extension(n)
    for n in (3, 5):
        check_group(n)
    print(
        "Verified charts and word identities through n=13, and direct groups at n=3,5."
    )
