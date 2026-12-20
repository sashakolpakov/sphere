"""Verify coherent digons and the exact three-block quotient on residual flags."""

from collections import Counter
from random import Random

from verify_five_directed_returns import parts
from verify_two_block_return_endomorphism import cycles, inv, mul, reduce_word
from verify_uniform_eight_cycle import transitive

# T,E,C from the first tetrahedron trees in verify_residual_flag_actions.
SAMPLES = {
    "bkaagj": ("19465273B08A", "64B5130A9872", "8A6437250B19"),
    "cMcabbgdv": ("D89CE42BH67AGF5031", "CA86B93F25140ED7HG", "46HA0D1G983CB5FE72"),
    "fvPQccdedeegovcfb": (
        "27PUAFVLMYCJ4QHG5O8XZ1I9E0RDK3TW6BNS",
        "SW3254IPLVTDOBRHMF6KJ8GXC7YE0AZ91NQU",
        "721AUMN0FW3STED8IRGZXP56QLOHBC4Y9KVJ",
    ),
    "bkaajn": ("B2598134760A", "9B32548A6071", "2B076A439851"),
}


def labels(*ps):
    return {i: k for k, orbit in enumerate(parts(*ps)) for i in orbit}


def cyclic(word):
    return min((tuple(word[k:] + word[:k]) for k in range(len(word))), default=())


def eliminate(n, words):
    """Eliminate short unit occurrences and return a presentation."""
    remaining = set(range(1, n + 1))
    while remaining:
        words = [r for w in words if (r := reduce_word(w))]
        choice = None
        for j, w in enumerate(words):
            if choice is not None and len(w) >= len(choice[1]):
                continue
            for x in w:
                if w.count(x) + w.count(-x) == 1:
                    choice = j, w, x
                    break
        if choice is None:
            break
        j, w, x = choice
        remaining.remove(abs(x))
        words.pop(j)
        k = w.index(x)
        a = w[k + 1 :] + w[:k]
        b = [-y for y in a[::-1]]
        words = [
            [y for z in w for y in (b if z == x else a if z == -x else [z])]
            for w in words
        ]
    return remaining, [r for w in words if (r := reduce_word(w))]


def prepare(t, e, c, rng, stats, slopes):
    d = mul(c, t)
    h = mul(d, e)
    vertices = labels(mul(t, e), c)
    components = dict(vertices)
    edges = parts(d, e)
    rng.shuffle(edges)
    selected = set()
    for row in edges:
        i = rng.choice(row)
        a, b = components[i], components[t[i]]
        if a != b:
            components = {j: a if k == b else k for j, k in components.items()}
        else:
            while i not in selected:
                selected.add(i)
                i = h[i]
    assert len(set(components.values())) == 1
    positive = set()
    for pair in parts(t, c):
        i = rng.choice(pair)
        face = {i, t[i], t[t[i]]}
        mate = set(pair) - face
        if len(selected & face) < len(selected & mate):
            face = mate
        positive.update(face)
    bad = sorted(selected - positive)
    assert len(bad) <= len(t) // 6
    if slopes:
        return t, e, c, selected, positive
    rng.shuffle(bad)
    for i in bad:
        stats["corrections"] += 1
        j = d[i]
        assert i in selected and j in positive
        left, right = e[i], e[j]
        x, y, r, s = range(len(t), len(t) + 4)
        t += (y, x, s, r)
        c += (s, r, y, x)
        d += (r, s, x, y)
        ep = list(e) + [i, left, j, right]
        ep[i], ep[j] = x, r
        if left == j:
            stats["coincident"] += 1
            ep[y], ep[s] = s, y
        else:
            ep[left], ep[right] = y, s
        e = tuple(ep)
        h2 = mul(d, e)
        assert h2[i] == r and h2[r] == i and h2[j] == x and h2[x] == j
        replace = {i: y, j: s}
        assert all(h2[replace.get(k, k)] == replace.get(v, v) for k, v in enumerate(h))
        selected.remove(i)
        selected.update((x, y, j))
        positive.update((x, y))
        h = h2
    assert selected <= positive and {h[i] for i in selected} == selected
    assert all((i in positive) != (c[i] in positive) for i in range(len(t)))
    assert d == mul(c, t)
    return t, e, c, selected, positive


def quotient(old, rng, stats, slopes):
    t, e, c, selected, positive = prepare(*old, rng, stats, slopes)
    n = len(t)
    assert n * 6 <= 10 * len(old[0])
    p, q, h = mul(t, c), c, mul(c, t, e)
    j, x = mul(q, p), mul(q, h)
    assert transitive(j, x) and cycles(j) + cycles(x) + cycles(mul(j, x)) == n + 2
    for g in [p, q, mul(j, x)]:
        assert all(len(row) == 2 for row in parts(g))
    one = tuple(range(n))
    a = tuple(n + i for i in one) + one + tuple(2 * n + i for i in h)
    A = tuple(n + i for i in p) + p + tuple(2 * n + i for i in one)
    b = one + tuple(2 * n + i for i in one) + tuple(n + i for i in one)
    B = p + tuple(2 * n + i for i in q) + tuple(n + i for i in q)
    assert mul(a, A) == mul(A, a) and mul(b, B) == mul(B, b)
    P, Q = mul(b, B, a, inv(b)), mul(b, A)
    assert transitive(P, Q)
    assert cycles(P) + cycles(Q) + cycles(mul(P, Q)) == 3 * n + 2

    # Mark U0,V0 and the positive letter per face pair.
    use_b = set()
    letters = {}
    for face in parts(t):
        if face[0] not in positive:
            continue
        opposite = [c[i] for i in face if c[i] in selected]
        if opposite:
            assert slopes and len(opposite) == 1
            i = mul(c, t)[opposite[0]]
            assert i not in selected
        else:
            i = rng.choice(face)
        use_b.update((i, c[i]))
        for k in face:
            letters[k] = i + 1
            letters[c[k]] = -i - 1

    # Read the full two-letter presentation directly, including all starts.
    g = list(range(1, 3 * n + 1))
    w = list(range(3 * n + 1, 6 * n + 1))
    rows = []
    ia, ib = inv(a), inv(b)
    for i in range(3 * n):
        rows.append([w[i], g[A[i]], -w[ia[i]], -g[i]])
        rows.append([g[i], w[B[i]], -g[ib[i]], -w[i]])
    pure = []
    total = 0
    for l, r in [(a, A), (b, B)]:
        for row in parts(l, r):
            choices = set()
            for i in row:
                block, k = divmod(i, n)
                if l == a:
                    gen = "a" if block < 2 or k in selected else "A"
                else:
                    gen = "b" if block == 0 or k in use_b else "B"
                choices.add(gen)
            assert len(choices) == 1
            gen = choices.pop()
            step = {"a": a, "A": A, "b": b, "B": B}[gen]
            for i in row:
                walk = []
                v = i
                while True:
                    walk.append(
                        {"a": -g[a[A[v]]], "A": w[A[v]], "b": -w[v], "B": g[ib[v]]}[gen]
                    )
                    v = step[v]
                    if v == i:
                        break
                if gen == "a" and i >= 2 * n:
                    k = sum(j - 2 * n not in positive for j in row)
                    walk.extend([w[A[i]]] * k)
                    if i == row[0]:
                        stats["additional slope steps"] += k
                if i == row[0]:
                    total += len(walk)
                if gen == "a" and i >= 2 * n:
                    pure.append(walk)
                else:
                    rows.append(walk)
    assert 2 * total <= 7 * n + 2 * (n // 6 if slopes else 0)
    # Under the claimed quotient all but the selected products freely vanish.
    sub = (
        [0] + [-letters[i] for i in one] + [letters[i] for i in one] * 2 + [0] * (3 * n)
    )

    def read(row):
        return [sub[abs(i)] * (1 if i > 0 else -1) for i in row if sub[abs(i)]]

    assert all(not reduce_word(read(row)) for row in rows)
    expected = {
        cyclic([-letters[i] for i in face]) for face in parts(h) if face[0] in selected
    }
    assert {cyclic(read(walk)) for walk in pure} == expected

    # Recover original permutations, ignoring all correction marks.
    t = mul(p, q)
    e = mul(q, t, h)
    deduced = []
    for i in range(len(old[0])):
        v = e[i]
        while t[t[v]] == v:
            v = e[t[v]]
        deduced.append(v)
    assert (t[: len(deduced)], tuple(deduced), q[: len(deduced)]) == old
    return eliminate(6 * n, rows + pure)


if __name__ == "__main__":
    rng = Random(506701)
    stats = Counter()
    for slopes in (False, True):
        for key, data in SAMPLES.items():
            old = tuple(tuple(int(i, 36) for i in word) for word in data)
            for _ in range(4):
                remaining, rels = quotient(old, rng, stats, slopes)
                if key == "bkaajn":
                    # Check an actual nonzero character on the negative control.
                    assert len(remaining) == 2
                    a, b = sorted(remaining)
                    assert any(
                        all(
                            (
                                (w.count(a) - w.count(-a)) * x
                                + (w.count(b) - w.count(-b)) * y
                            )
                            % 5
                            == 0
                            for w in rels
                        )
                        for x in range(5)
                        for y in range(5)
                        if x or y
                    )
                else:
                    assert not remaining and not rels, (key, remaining, rels)
            print(key, "slopes" if slopes else "digons", "passed")
    assert stats["coincident"] > 0
    print(dict(stats))
