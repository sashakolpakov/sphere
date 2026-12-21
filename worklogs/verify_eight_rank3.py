"""Check the eight-block transfer from the pure square in right actions."""

from random import Random

from verify_all_commuting_registers import based
from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_rank_three_subgroup import cycles, hom, inv, invariants, orbits, prod

T = (1, 2, 3, 4, 5, 6, 7, 0)
V = (4, 2, 1, 3, 0, 6, 5, 7)
S = "TTTvttt"
H = "VTVtt"


def reverse(word):
    return word[::-1].swapcase()


def reduce_word(word):
    reduced = []
    for ch in word:
        if reduced and reduced[-1] == ch.swapcase():
            reduced.pop()
        else:
            reduced.append(ch)
    return "".join(reduced)


def trace(i, moves):
    word = ""
    for x in moves:
        p, labels = (T, ("",) * 7 + ("w",)) if x.lower() == "t" else (V, "abBxAcCy")
        if x.isupper():
            i = inv(p)[i]
            word += reverse(labels[i])
        else:
            word += labels[i]
            i = p[i]
    return i, reduce_word(word)


def check_words():
    expected = {3: "XB", 7: "YC", 0: "aXccw", 1: "bbAWYw", 2: "BaCA"}
    for i, word in expected.items():
        assert trace(i, H if i in (3, 7) else H * 2) == (i, word)

    def sub(word):
        values = {"a": "XXXYx", "b": "X", "c": "Y", "w": "yyyxxx"}
        values.update({u.upper(): reverse(v) for u, v in values.items()})
        return reduce_word("".join(values.get(x, x) for x in word))

    for i in (3, 7, 0, 1):
        assert not sub(expected[i])
    assert sub("xxx" + expected[2] + "XXX") == "xYxyXy"
    assert trace(3, S) == (7, "a")
    assert trace(6, S) == (6, "x")
    assert trace(2, S) == (2, "Wyw")
    assert trace(6, H) == (2, "CA")
    assert sub(trace(6, H + S + reverse(H))[1]) == "yXyxY"
    assert sub("xxx" + trace(3, S + "v" + reverse(S))[1] + "XXX") == "YxyXy"


def lift(p, labels):
    n = len(labels[0])
    return tuple(n * p[j] + i for j, s in enumerate(labels) for i in s)


def returns(t, v, n, old, info):
    rows = based((t, v), [(2,), (-2, -1, -2, 1, 1)])
    active, words = reduced_group(2 * len(t), rows)
    rename = {a: i + 1 for i, a in enumerate(active)}
    small = [[rename[abs(k)] * (1 if k > 0 else -1) for k in w] for w in words]
    if active:
        assert invariants(len(active), small) == info
    else:
        assert info == (0, [])
    if n <= 5:
        assert s3_homs(active, words) == hom(n, old, {})


def check(x, y):
    n = len(x)
    one = tuple(range(n))
    z = inv(x)
    d = prod(z, y)
    b = prod(inv(d), x, d, d)
    assert prod(z, d, b) == prod(d, d)
    if len(set(orbits(z, b))) != 1:
        return False
    a = prod(z, z, z, inv(y), x)
    w = prod(y, y, y, x, x, x)
    t = lift(T, [one] * 7 + [w])
    v = lift(V, [a, inv(x), x, x, inv(a), inv(y), y, y])
    s = prod(inv(t), inv(t), inv(t), v, t, t, t)
    h = prod(inv(v), inv(t), inv(v), t, t)
    assert len(set(orbits(t, v))) == 1
    euler = sum(len(cycles(g)) for g in (z, b, prod(x, b)))
    assert len(cycles(v)) + len(cycles(h)) == 7 * n + euler
    old = [[i + 1, d[i] + 1, -z[i] - 1] for i in range(n)]
    info = invariants(n, old)
    if info[0] == 0:
        assert len(set(orbits(v, h, s))) == 2
    if euler == n + 2:
        returns(t, v, n, old, info)
    if euler != n + 2 or info[0] != 0:
        return False
    rows = [[i + 1, t[i] + 1, -v[i] - 1] for i in range(8 * n)]
    rows += [[i + 1, -h[i] - 1] for i in range(8 * n)]
    rows += [[3 * n + 1]]
    assert invariants(8 * n, rows) == info
    if n <= 5:
        assert hom(8 * n, rows, {}) == hom(n, old, {})
    if n > 1 and any(j == k for j, k in enumerate(y)):
        j = next(j for j in range(n) if y[j] == j)
        i = x[j]
        r, u = 2 * n + i, 7 * n + j
        assert i != j
        delta = tuple(u if k == r else r if k == u else k for k in range(8 * n))
        assert t[t[r]] == 4 * n + i
        assert h[t[t[r]]] == t[t[u]] == n + x[x[i]]
        assert h[t[t[u]]] == t[t[r]]
        moved = prod(delta, v)
        ss = prod(inv(t), inv(t), inv(t), moved, t, t, t)
        hh = prod(inv(moved), inv(t), inv(moved), t, t)
        assert len(cycles(moved)) + len(cycles(hh)) == 8 * n + 1
        assert len(set(orbits(moved, hh, ss))) == 1
        fresh = [[k + 1, t[k] + 1, -moved[k] - 1] for k in range(8 * n)]
        fresh += [[k + 1, -hh[k] - 1] for k in range(8 * n)]
        assert invariants(8 * n, fresh) == info
        returns(t, moved, n, old, info)
        if n <= 5:
            assert hom(8 * n, fresh, {}) == hom(n, old, {})
    return True


def main():
    check_words()
    rng = Random(1933)
    success = 0
    for n in range(1, 10):
        one = tuple(range(n))
        clock = one[1:] + (0,)
        assert check(clock, one)
        assert check(one, clock)
        for _ in range(8):
            x, y = (tuple(rng.sample(range(n), n)) for _ in range(2))
            success += check(x, y)
    assert success > 10
    print(
        f"Eight-block cap words, orbits and pinned equations checked ({success} samples)."
    )


if __name__ == "__main__":
    main()
