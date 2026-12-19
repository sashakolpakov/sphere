"""Direct coset upper bound and matrix realization for the modular quotients."""


def index_bound(n):
    # Row i is a right coset L g_i. No coincidences or guesses of equalities.
    back = {"b": "b", "z": "Z", "Z": "z"}
    rows = [{}]

    def set_step(i, a, j):
        assert rows[i].setdefault(a, j) == j
        assert rows[j].setdefault(back[a], i) == i

    def fill(i, word):
        # A loop with only one edge missing forces that edge.
        j, k = i, 0
        while k + 1 < len(word) and word[k] in rows[i]:
            i = rows[i][word[k]]
            k += 1
        for a in word[:k:-1]:
            if back[a] not in rows[j]:
                return
            j = rows[j][back[a]]
        set_step(i, word[k], j)

    while True:
        old = sum(map(len, rows))
        fill(0, "z")
        fill(0, "bzbZb")
        for i in range(len(rows)):
            fill(i, "zzz")
            fill(i, "bzbzbZ" * n)
        if sum(map(len, rows)) != old:
            continue
        # A fresh row simply names an actual neighbour, possibly already named.
        missing = next(
            ((i, a) for i, row in enumerate(rows) for a in back if a not in row), None
        )
        if missing is None:
            return len(rows)
        assert len(rows) < 121
        rows.append({})
        set_step(*missing, len(rows) - 1)


def matrices():
    # Representatives of (SL2(3) x SL2(5)) / diagonal signs.
    identity = (1, 0, 0, 1)
    S = (0, -1, 1, 0)
    ST = (0, -1, 1, 1)

    def canonical(pair):
        return min(
            tuple(tuple(sign * x % p for x in mat) for mat, p in zip(pair, (3, 5)))
            for sign in (1, -1)
        )

    def times(x, y):
        def multiply(a, b):
            i, j, k, l = a
            r, s, t, u = b
            return i*r+j*t, i*s+j*u, k*r+l*t, k*s+l*u

        return canonical(tuple(multiply(a, b) for a, b in zip(x, y)))

    one = canonical((identity, identity))
    b = canonical((S, tuple(-x for x in S)))
    z = canonical((ST, ST))

    def power(x, n):
        out = one
        for _ in range(n):
            out = times(out, x)
        return out

    def closure(*generators):
        elements = [one]
        seen = {one}
        for x in elements:
            for a in generators:
                y = times(x, a)
                if y not in seen:
                    elements.append(y)
                    seen.add(y)
        return seen

    t = times(b, z)
    w = times(power(t, 3), z)
    y = times(times(t, b), power(t, 29))
    assert power(b, 2) == power(z, 3) == power(w, 3) == one
    assert one not in (b, z, w)
    assert next(i for i in range(1, 31) if power(t, i) == one) == 30
    assert len(closure(b, z)) == 1440 and len(closure(y, z)) == 12
    a, c = times(times(z, b), power(z, 2)), times(times(power(z, 2), b), z)
    u, v, s = (times(times(i, j), i) for i, j in ((b, a), (a, c), (c, b)))
    assert len(closure(b, a, c)) == 480 and len(closure(u, v, s)) == 4
    assert times(times(u, v), s) == one


if __name__ == "__main__":
    assert index_bound(2) == 8 and index_bound(3) == 120
    matrices()
    print("Forced coset bounds 8 and 120, cubic quotient 1440, subgroup orders 12, 480, 4")
