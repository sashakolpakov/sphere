"""Free reductions of the 24-block transfer to twelve cyclic returns."""

from collections import Counter

A = (2, 3, 4, 5, 6, 7, 0, 1)
B = (1, 4, 7, 2, 5, 0, 3, 6)
ROWS = (3, 0, 4, 7)
COLS = (1, 2, 6, 5)
POSITIONS = (
    ("2 3", "23 123", "1 2", "123 12", "2 1", "12 123", "3 2", "123 23"),
    ("1 3", "23 12", "1 1", "12 12", "3 1", "12 23", "3 3", "23 23"),
)


def inv(word):
    return tuple(-i for i in reversed(word))


def mul(*words):
    result = []
    for word in words:
        for i in word:
            if result and result[-1] == -i:
                result.pop()
            else:
                result.append(i)
    return tuple(result)


def conjugacy(word):
    word = mul(word)
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return min(
        (u[i:] + u[:i] for u in (word, inv(word)) for i in range(len(u))), default=()
    )


def positions():
    found = {}
    edges = set()
    for p in (A, B):
        for i, j in enumerate(p):
            if i in ROWS:
                edges.add((i, j))
            else:
                edges.add((j, i))
    assert edges == {(i, j) for i in ROWS for j in COLS}
    for t, w in enumerate([(-2, -2, 1, 1), (-1, 2, 1, 2)]):
        for i in range(8):
            path = [i]
            for letter in w:
                p = (A, B)[abs(letter) - 1]
                path.append(p[path[-1]] if letter > 0 else p.index(path[-1]))
            assert path[-1] == i and len(set(path)) == 4
            rows = sorted(ROWS.index(v) for v in set(path) if v in ROWS)
            cols = sorted(COLS.index(v) for v in set(path) if v in COLS)
            h, r = rows
            s, c = cols
            name = "123"[h:r] + " " + "123"[s:c]
            assert name == POSITIONS[t][i]
            assert name not in found
            found[name] = h, r, s, c
    return found


def record(letters):
    p = {(i, 0): () for i in range(4)}
    p.update({(0, j): () for j in range(4)})
    for i in range(1, 4):
        q = ()
        for j in range(1, 4):
            q = mul(letters[(i - 1) * 3 + j - 1], q)
            p[i, j] = mul(q, p[i - 1, j])
    return {
        name: mul(p[i, t], inv(p[h, t]), p[h, s], inv(p[i, s]))
        for name, (h, i, s, t) in positions().items()
    }


def check():
    nine = record([(i,) for i in range(1, 10)])
    assert [
        nine[k]
        for k in (
            "12 12",
            "12 123",
            "12 23",
            "123 12",
            "123 23",
            "23 12",
            "23 123",
            "23 23",
        )
    ] == [
        (5, 4, 2, 1),
        (6, 5, 4, 3, 2, 1),
        (6, 5, 4, 3, 2, -4),
        (8, 7, 5, 4, 2, 1),
        (9, 8, 7, 6, 5, 4, 3, 2, -4, -7),
        (8, 7, 5, 4),
        (9, 8, 7, 6, 5, 4),
        (9, 8, 7, 6, 5, -7),
    ]
    x = (1,)
    u = [(2,), (3,), (4,), (5,), (1, 2, -1)]
    g, big_g = u[:2]
    big_r = mul(inv(u[2]), x)
    t = mul(inv(x), inv(u[3]), x)
    d = mul(inv(g), big_g)
    a = mul(inv(big_g), x)
    b = mul(big_r, inv(a))
    e = mul(t, inv(big_r), inv(d))
    c = mul(big_g, inv(b))
    h = mul(inv(t), inv(g))
    f = mul(inv(x), big_r, inv(t))
    i = mul(x, t)
    five = record([a, b, c, d, e, f, g, h, i])
    for key in ("12 123", "123 12", "123 23", "23 123"):
        assert five[key] == ()
    classes = Counter(conjugacy(w) for w in five.values() if w)
    goal = []
    for j in range(4):
        goal += [u[j], mul(x, inv(u[j])), mul(u[j + 1], inv(u[j]))]
    assert classes == Counter(map(conjugacy, goal))
    print(
        "All 16 rectangles, 4 eliminations and 12 residual conjugacy classes verified."
    )


if __name__ == "__main__":
    check()
