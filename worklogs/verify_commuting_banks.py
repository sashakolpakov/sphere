"""Check the two-bank transfer, using only permutation and free word operations."""

from collections import Counter
from random import Random


def cycles(p):
    seen = set()
    for i in p:
        if i in seen:
            continue
        cycle = []
        j = i
        while j not in seen:
            seen.add(j)
            cycle.append(j)
            j = p[j]
        assert i == j
        yield cycle


def rotate(rows):
    p = {}
    for row in rows:
        for i, j in zip(row, row[1:] + row[:1]):
            assert i not in p
            p[i] = j
    return p


def invert(p):
    return {j: i for i, j in p.items()}


def representatives(p):
    return {i: min(row) for row in cycles(p) for i in row}


def spanning(a, b, rng):
    j, k = representatives(a), representatives(b)
    parts = {("a", v): ("a", v) for v in j.values()}
    parts.update({("b", v): ("b", v) for v in k.values()})
    tree = []
    names = list(a)
    rng.shuffle(names)
    for i in names:
        x, y = parts["a", j[i]], parts["b", k[i]]
        if x != y:
            tree.append(i)
            parts = {v: y if z == x else z for v, z in parts.items()}
    return tree if len(tree) == len(parts) - 1 else None


def build(a, b, upper_a, upper_b, tree, padding):
    rows = {}
    f, m = {}, {}

    def match(p, i, j):
        assert i not in p and j not in p
        p[i], p[j] = j, i

    for r, s, lo, hi, u, v in [
        (a, upper_a, "L", "H", "X", "Y"),
        (b, upper_b, "K", "D", "Y", "X"),
    ]:
        for cycle in cycles(r):
            rows[lo, min(cycle)] = [(lo, i, h) for i in reversed(cycle) for h in (1, 0)]
            rows[hi, min(cycle)] = [(hi, i, h) for i in cycle for h in (1, 0)]
        for i in r:
            rows[u, i] = [(u, i, h) for h in range(4)]
            for h, (p, t, j, z) in enumerate(
                [
                    (lo, 0, i, 0),
                    (lo, 1, r[i], 3),
                    (hi, 0, r[s[i]], 2),
                    (hi, 1, s[i], 1),
                ]
            ):
                match(f, (p, i, t), (u, i, h))
                match(m, (p, i, t), (v, j, z))

    reps = representatives(a)
    for i in tree:
        for u, kind, h, z in [("X", "e", 1, 0), ("Y", "f", 0, 3)]:
            left, right = rows["L", reps[i]], rows[u, i]
            x, y = left.index(("L", i, h)) + 1, right.index((u, i, z)) + 1
            for copy in range(1 + (padding if i == tree[0] else 0)):
                lslot, rslot = (kind, i, copy, 0), (kind, i, copy, 1)
                left.insert(x, lslot)
                right.insert(y + copy, rslot)
                for p in f, m:
                    match(p, lslot, rslot)
    r = rotate(rows.values())
    assert f.keys() == m.keys() == r.keys()
    assert len(r) == 16 * len(a) + 4 * (len(tree) + padding)
    return r, f, m, {slot: vertex for vertex, row in rows.items() for slot in row}


def plane(rotation, pairing):
    reached = set()
    todo = [next(iter(rotation))]
    while todo:
        i = todo.pop()
        if i not in reached:
            reached.add(i)
            todo.extend([rotation[i], pairing[i]])
    assert len(reached) == len(rotation)
    faces = {s: rotation[pairing[s]] for s in rotation}
    assert (
        sum(1 for _ in cycles(rotation)) + sum(1 for _ in cycles(faces))
        == len(rotation) // 2 + 2
    )


def recover(rotation, f, m):
    vertices = representatives(rotation)
    common = {s for s in rotation if f[s] == m[s]}
    stars = {(vertices[s], vertices[f[s]]) for s in common}
    degrees = Counter(v for v, _ in stars)
    lower = {v for v in degrees if degrees[v] >= 2}
    r = rotate([[s for s in row if s not in common] for row in cycles(rotation)])
    backward = invert(r)
    roots = {
        s
        for s in r
        if vertices[f[s]] in lower
        and vertices[f[r[s]]] in lower
        and vertices[f[backward[s]]] not in lower
    }
    marked = {s for s in roots if vertices[s] in degrees}
    partner = {s: m[f[s]] for s in roots}
    inverse = invert(partner)

    def lower_step(s):
        return f[backward[f[r[s]]]]

    def upper_step(s):
        return backward[m[f[backward[s]]]]

    return (
        {s: lower_step(s) for s in roots},
        {s: inverse[lower_step(partner[s])] for s in roots},
        {s: inverse[upper_step(s)] for s in roots},
        {s: upper_step(partner[s]) for s in roots},
        marked,
    )


def inv(word):
    return tuple(-i for i in reversed(word))


def reduce_word(word):
    stack = []
    for i in word:
        if stack and stack[-1] == -i:
            stack.pop()
        else:
            stack.append(i)
    return tuple(stack)


def check_words(data, tree, f, m, owner):
    a, b, upper_a, upper_b = data
    n = len(a)
    j, k = representatives(a), representatives(b)
    x = {i: () if i in tree else (i + 1,) for i in a}
    c = {i: (n + 1 + j[i],) for i in a}
    d = {i: (2 * n + 1 + k[i],) for i in a}
    h = {}
    for i in a:
        h["X", i], h["Y", i] = inv(x[i]), x[i]
        h["L", j[i]] = h["K", k[i]] = ()
        h["H", j[i]], h["D", k[i]] = c[i], d[i]

    def gamma(path, i):
        word = ()
        for g in path:
            if g == "a":
                word += x[i] + inv(x[a[i]])
                i = a[i]
            if g == "A":
                word += x[i] + c[i] + inv(x[upper_a[i]])
                i = upper_a[i]
            if g == "b":
                i = b[i]
            if g == "B":
                word += d[i]
                i = upper_b[i]
        return i, reduce_word(word)

    checked = set()
    for i in a:
        assert gamma("aA", i) == gamma("Aa", i)
        assert gamma("bB", i) == gamma("Bb", i)
        for t, path in enumerate(["", "aB", "AaBb", "Ab"]):
            root = ("X", i, t)
            if root in checked:
                continue
            s = root
            got, want = (), ()
            while True:
                name, expected = gamma(path, s[1])
                for _ in range(2):
                    assert s not in checked
                    checked.update([s, f[s]])
                    got += inv(h[owner[s]]) + h[owner[f[s]]]
                    s = m[f[s]]
                want += expected
                assert s == ("X", name, t)
                if s == root:
                    break
            assert reduce_word(got) == reduce_word(want)
    for s in f.keys() - checked:
        assert f[s] == m[s] and h[owner[s]] == h[owner[f[s]]]


def random_perm(n, rng):
    return dict(enumerate(rng.sample(range(n), n)))


def centralizer(p, rng):
    by_length = {}
    for row in cycles(p):
        by_length.setdefault(len(row), []).append(row)
    result = {}
    for length, rows in by_length.items():
        for start, end in zip(rows, rng.sample(rows, len(rows))):
            t = rng.randrange(length)
            result.update(zip(start, end[t:] + end[:t]))
    return result


def main():
    rng = Random(5291)
    tests = 0
    for n in range(1, 34):
        for trial in range(8):
            if not trial:
                # The incidence graph is a path, perfectly matched for odd n.
                a = {i: i ^ 1 if i ^ 1 < n else i for i in range(n)}
                b = {i: i for i in range(n)}
                for i in range(1, n - 1, 2):
                    b[i], b[i + 1] = i + 1, i
                upper_a = upper_b = {i: i for i in range(n)}
            else:
                a, b = random_perm(n, rng), random_perm(n, rng)
                upper_a, upper_b = centralizer(a, rng), centralizer(b, rng)
            tree = spanning(a, b, rng)
            if tree is None:
                continue
            data = a, b, upper_a, upper_b
            for padding in {0, n - len(tree)}:
                r, f, m, owner = build(*data, tree, padding)
                plane(r, f)
                plane(r, m)
                check_words(data, tree, f, m, owner)
                relabel = dict(zip(r, rng.sample(range(len(r)), len(r))))
                anonymous = [
                    {relabel[i]: relabel[j] for i, j in p.items()} for p in (r, f, m)
                ]
                *decoded, marked = recover(*anonymous)
                roots = {i: relabel["X", i, 0] for i in a}
                assert marked == {roots[i] for i in tree}
                for original, recovered in zip(data, decoded):
                    assert recovered == {
                        roots[i]: roots[j] for i, j in original.items()
                    }
                tests += 1
    print(f"Two-bank rotations, signed words and inverse checked on {tests} tables.")


if __name__ == "__main__":
    main()
