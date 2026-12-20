"""Positive cube roots in four blocks of the Klein mother."""

from math import prod
from subprocess import run

from verify_all_commuting_registers import invariants
from verify_commuting_matching_expansion import reduce_word
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def matching(u):
    return tuple(len(u) + j for j in u) + tuple(inv(u))


def check(c, w):
    n = len(c)
    d = mul(w, w, c, w)
    r = mul(w, c)
    delta = mul(d, c)
    v = matching(inv(r))
    y = matching(inv(c))
    p = tuple(range(n, 2 * n)) + tuple(delta)
    d0 = mul(inv(p), y, p)
    assert len(parts(c, d)) == len(parts(p, d0)) == 1
    assert cycles(c) + cycles(d) + cycles(delta) == n + 2
    assert mul(v, p, v, inv(p), v) == y
    assert cycles(p) + cycles(d0) + cycles(mul(p, d0)) == 2 * n + 2
    F = mul(inv(p), v, p)
    X = mul(F, v)
    assert mul(d0, X, d0) == inv(X)
    assert mul(X, X, p) == mul(d0, p, d0, X)
    assert mul(d0, X, X) == v

    back = inv(c)
    rows = [[back[i] + 1, w[i] + 1, w[w[i]] + 1] for i in range(n)]
    labels = [-j - 1 for j in range(n)] + [j + 1 for j in r]
    for i in range(n):
        assert labels[v[i]] == -labels[i]
        assert [labels[p[i]], -labels[p[v[i]]], -labels[i]] == rows[c[i]][1:] + rows[
            c[i]
        ][:1]
        assert [w[i] + 1, w[c[w[i]]] + 1, w[w[c[w[i]]]] + 1] == rows[c[w[i]]]
    t = sum(len(a) % 3 == 0 for a in parts(w))
    w3 = mul(w, w, w)
    o = len(parts(c, w3))
    g2 = n + 2 * o - cycles(c) - cycles(mul(c, w3)) - cycles(w3)
    assert g2 >= 0 and g2 % 2 == 0
    assert cycles(delta) == cycles(w) + g2 + 2 * (t + 1 - o)
    E = mul(w, c, w, w)
    assert cycles(mul(c, E)) == cycles(delta)
    for i in range(n):
        assert w[w[inv(E)[i]]] == back[inv(w)[i]]
    return rows


def incidence(c, w):
    x, y = parts(c), parts(w)
    assert len(x) == len(y)
    a = [[len(set(i) & set(j)) for j in y] for i in x]
    incidence_rows = [[j + 1 for j, k in enumerate(row) for _ in range(k)] for row in a]
    rank_loss, diag = invariants(len(x), incidence_rows)
    det = 0 if rank_loss else prod(diag)
    rank_loss, diag = invariants(len(c), check(c, w))
    assert (0 if rank_loss else prod(diag)) == det**2 * 3 ** sum(len(i) == 1 for i in y)
    return a


def group_check(cases):
    commands = []
    for c, w in cases:
        words = ["*".join(f"x[{i}]" for i in row) for row in check(c, w)]
        commands.append(f"""
 F:=FreeGroup({len(c)});; x:=GeneratorsOfGroup(F);;
 G:=F/[{",".join(words)}];;
 H:=Image(IsomorphismSimplifiedFpGroup(G));;
 Print(Size(H),"\\n");
 """)
    result = run(
        ["gap", "-q", "-b"],
        input="".join(commands) + "quit;\n",
        text=True,
        capture_output=True,
        timeout=30,
        check=True,
    )
    assert result.stdout.split() == ["3"] * len(cases), result


def tile():
    # Free inputs on the two exposed sites 3 and 8.
    d, i = [1], [2]

    def inverse(row):
        return [-j for j in row[::-1]]

    a = inverse(d) + i + d
    b = inverse(a) + inverse(d)
    z = [a, b, d, d, a, b, d, b, i]
    c = perm(9, (0, 4), (1, 5, 7), (2, 6))
    w = perm(9, (0, 1, 2), (3, 4, 5), (6, 7, 8))
    for j in range(9):
        assert not reduce_word(z[inv(c)[j]] + z[w[j]] + z[w[w[j]]])


def main():
    cases = []
    for n in (1, 2, 4, 5, 7, 8, 10, 11, 13):
        w = perm(n, tuple(range(n)))
        c = perm(n)
        cases.append((c, w))
        assert invariants(n, check(c, w)) == (0, [3])
    w = perm(10, (0, 1, 2), (3, 4, 5), (6, 7, 8))
    c = perm(10, (0, 4), (1, 5, 7), (2, 6), (3, 9, 8))
    assert incidence(c, w) == [[1, 1, 0, 0], [1, 1, 1, 0], [1, 0, 1, 0], [0, 1, 1, 1]]
    cases.append((c, w))
    c = perm(6, (0, 1, 3), (2, 5, 4))
    w = perm(6, (0, 1, 2), (3, 4, 5))
    assert incidence(c, w) == [[2, 1], [1, 2]]
    group_check(cases)
    tile()
    print(
        "Both sign equations, cube words, orbit identity, determinant, free inputs and GAP order 3 verified."
    )


if __name__ == "__main__":
    main()
