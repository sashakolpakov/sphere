"""Check variable slot counts, split indices and recovery from marked tree ends."""

from random import Random

from verify_partial_injections import after, as_word, components, cycles, plane, put


def example_tree(k, split, rng):
    pool = [(i, j) for i in range(k) for j in range(k)]
    rng.shuffle(pool)
    part = list(range(2 * k))
    for i in range(k):
        if i not in split:
            part[i + k] = part[i]
    tree = []
    for i, j in pool:
        a, b = part[k + i], part[j]
        if a != b:
            tree.append((i, j))
            part = [a if r == b else r for r in part]
    assert len(tree) == k + len(split) - 1
    return tree


def check(pi, split, letters, successor, rng):
    k = len(pi)
    tree = example_tree(k, split, rng)
    positions = [[j for j, x in enumerate(letters) if x == i] for i in range(k)]
    pre = [pi.index(i) for i in range(k)]
    m = len(letters)
    for a, (u, v) in enumerate(tree):
        positions[pre[u]].append(m + 2 * a)
        positions[v].append(m + 2 * a + 1)
    for c in positions:
        rng.shuffle(c)
    n = 2 * (k + m + 2 * len(tree))
    names = rng.sample(range(n), n)
    U, V = names[:k], names[k : 2 * k]
    T, L = names[2 * k :: 2], names[2 * k + 1 :: 2]
    p, q, t = (list(range(n)) for _ in range(3))
    label = [None] * n
    for i in range(k):
        put(t, [U[i], V[pi[i]]])
        label[U[i]], label[V[pi[i]]] = i + 1, -i - 1
        for j in positions[i]:
            put(t, [T[j], L[j]])
            label[T[j]], label[L[j]] = i + 1, -i - 1
        left = [V[i]] + [L[j] for j in positions[pre[i]]]
        right = [T[j] for j in reversed(positions[i])] + [U[i]]
        if i in split:
            put(q, left)
            put(q, right)
        else:
            put(q, left + right)

    for j, v in enumerate(successor):
        put(p, [L[j], T[v]])
    outgoing = L[m::2]
    incoming = T[m + 1 :: 2]
    for a, b in zip(outgoing, incoming):
        put(p, [a, b])
    assert len(set(components(p, q).values())) == 1

    def read(a):
        return sorted(w for c in cycles(a) if (w := as_word(label[i] for i in c)))

    def both(rows):
        return sorted(
            w
            for row in rows
            for w in (as_word(row), as_word(-v for v in reversed(row)))
        )

    assert not read(t)
    assert read(after(p, t)) == both(
        [[letters[j] + 1 for j in c] for c in cycles(successor)]
    )
    assert read(after(q, t)) == both(
        [[i + 1 for i in c] for c in cycles(pi) if split.isdisjoint(c)]
    )
    # No need to know the blank positions or the original turns to recover pi.
    tree_ends = set(outgoing + incoming)
    marks = {v: "U" for v in U} | {v: "V" for v in V} | {v: "edge" for v in tree_ends}
    following = {}
    for v in marks:
        a = q[v]
        while a not in marks:
            a = q[a]
        following[v] = a
    template_U = list(range(k))
    template_V = list(range(k, 2 * k))
    template_edge = list(range(2 * k, 2 * k + 2 * len(tree)))
    template = list(range(2 * k + 2 * len(tree)))
    template_p = template[:]
    for x in template_edge[::2]:
        put(template_p, [x, x + 1])
    for i in range(k):
        left = [template_V[i]] + [
            2 * k + j - m for j in positions[pre[i]] if j >= m and (j - m) % 2 == 0
        ]
        right = [
            2 * k + j - m for j in reversed(positions[i]) if j >= m and (j - m) % 2
        ] + [template_U[i]]
        if i in split:
            put(template, left)
            put(template, right)
        else:
            put(template, left + right)

    todo = [0]
    found = {0: U[0]}
    for x in todo:
        for a, b in [(template[x], following[found[x]]), (template_p[x], p[found[x]])]:
            if a in found:
                assert found[a] == b
            else:
                found[a] = b
                todo.append(a)
    assert len(todo) == len(marks)
    v_names = {found[j]: j - k for j in template_V}
    assert tuple(v_names[t[found[i]]] for i in template_U) == tuple(pi)
    if not letters:
        assert plane(p, q)


if __name__ == "__main__":
    rng = Random(763429)
    for k in range(1, 18):
        for size in (0, 1, 3 * k, 6 * k):
            for mode in (0, 1, 2):
                split = {i for i in range(k) if rng.randrange(2) < mode}
                check(
                    rng.sample(range(k), k),
                    split,
                    [rng.randrange(k) for _ in range(size)],
                    rng.sample(range(size), size),
                    rng,
                )
    print("Checked paired blanks, free words and tree decoding under random renaming.")
