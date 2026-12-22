"""Check the ordered paths and decode from one conjugate and two subsets."""

from random import Random

from verify_cubic_involution_tree import defect
from verify_prescribed_arrows import (
    add_three,
    address,
    construct,
    cycles,
    flag_matchings,
    inv,
    mul,
    read,
    regina,
)


def paths(roots, steps, names):
    rows = {}
    for i in roots:
        row = [i]
        while row[-1] in steps:
            row.append(steps[row[-1]])
            assert len(row) <= 3
        rows[i] = tuple(row)
    assert sorted(x for row in rows.values() for x in row) == sorted(names)
    return rows


def contract(ci, names):
    out = {}
    for i in names:
        j = ci[i]
        while j not in names:
            j = ci[j]
        out[i] = j
    return out


def decode(P, Q, F, beta, S, R, marked):
    bi = {y: x for x, y in beta.items()}
    Ri = {y: x for x, y in R.items()}
    G = {x: i for i, path in Q.items() for x in path}
    V = set(R)
    rs = {}
    todo = []

    def put(u, y):
        if u not in rs:
            rs[u] = y
            todo.append(u)
        assert rs[u] == y

    def learn(i, z):
        put(F[i], G[bi[z]])

    for y in V - marked:
        learn(y, R[y])
    for u in todo:
        put(S[u], R[rs[u]])
        for i, value in zip(P[u], Q[rs[u]], strict=True):
            z = beta[value]
            if i in marked:
                assert z not in V
                learn(z, R[i])
            elif i not in V:
                assert Ri[z] in marked
                learn(Ri[z], i)
    assert rs.keys() == S.keys()
    return rs


def check(a, c, marks, v):
    I = set(range(len(a)))
    J = set(marks)
    D = {y for w, y in marks.values()}
    K = {i for i in I if v[i] in J}
    T = I - J
    U = T - K
    V = T - D
    ci = inv(c)
    assert not J & D and not J & K and not {c[i] for i in J} & K
    assert all(len(set(row) & J) <= 1 and set(row) & U for row in cycles(c))
    P = paths(U, {ci[k]: k for k in K}, T)
    Q = paths(V, {a[y]: j for j, (_, y) in marks.items()}, I - D)
    F = {x: i for i, row in P.items() for x in row}
    for u, row in P.items():
        assert tuple(v[x] for x in row) == Q[v[u]]
    allpaths = {**Q, **{y: (y,) for y in D}}
    beta = {a[path[-1]]: i for i, path in allpaths.items()}
    assert set(beta) == I - D
    L = {i: beta[v[i]] for i in T}
    assert L == {v[i]: v[j] for i, j in contract(ci, I - K).items()}
    S = contract(ci, U)
    r = {i: v[i] for i in U}
    R = {v[i]: v[j] for i, j in S.items()}
    marked = {v[u] for u in U if ci[u] in J}
    recovered = decode(P, Q, F, beta, S, R, marked)
    assert recovered == r
    partial = {x: y for u in U for x, y in zip(P[u], Q[recovered[u]], strict=True)}
    t = tuple(partial[i] if i in T else marks[i][1] for i in range(len(a)))
    pi = mul(inv(a), t)
    partial.update({j: pi[partial[c[j]]] for j in J})
    assert tuple(partial[i] for i in range(len(a))) == v
    rows = []
    for u in U:
        rhs = [u, F[v[u]]]
        if ci[u] in J:
            rhs.append(F[L[v[u]]])
        # Substitute into each old first-return word in its original order.
        old = [F[u]]
        i = u
        while True:
            if i not in K:
                old.append(F[v[i]])
            i = ci[i]
            if i in U:
                break
        assert S[u] == i and rhs == old
        rows.append([i] + rhs)
    assert defect(len(U), rows) == 0
    matrix = [[F[v[i]] for i in row if i not in K] for row in cycles(c)]
    assert defect(len(U), matrix) == len(U) - len(cycles(c))


def examples(check):
    rng = Random(512)
    for sph in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        rows = flag_matchings(sph)
        m = len(rows[0])
        rows = (tuple(range(m)), *rows)
        b, _, z, _, _ = construct(tuple(rows[i] for i in (3, 0, 2, 1)))
        c = mul(b, z, b)
        for k in range(m):
            b, c = add_three(b, c, address(24, k, m))
        z = mul(b, c, b)
        for _ in range(2):
            q, f = read(b, z, rng, check)
            assert q == 216 * sph.size()
            assert f == 15 * sph.size() + 2 * sph.countVertices() - 1


if __name__ == "__main__":
    # At e=0, the three surviving group letters are killed by a tree.
    check(
        (6, 5, 3, 2, 0, 1, 4),
        (1, 0, 3, 2, 5, 6, 4),
        {0: (14, 1), 6: (15, 2)},
        (2, 4, 0, 5, 3, 6, 1),
    )
    examples(check)
    print("Decoded the full arrows and checked the first-return relations and ranks.")
