"""Check the involutive quotient of the twelve-block fibre."""

from itertools import product

from verify_modular_edge_phases import count_components, rank
from verify_residue_complements import cycles, inv, mul
from verify_two_free_fibre_rotations import charts, long_tree


def long_word():
    out = []
    for i in range(3):
        t = [i, (i - 1) % 3]
        out.extend(t + [(i + 1) % 3] + t[::-1])
    assert "".join("abc"[j] for j in out) == "acbcabacabcbabc"
    return out


def schreier_words(word):
    edge = {(1, 2): 1, (2, 3): 2, (3, 1): 3}
    directed = edge | {(j, i): -v for (i, j), v in edge.items()}
    rows = []
    for start in range(4):
        row = []
        p = start
        for letter in reversed(word):
            q = p ^ (letter + 1)
            if p and q:
                row.append(directed[p, q])
            p = q
        assert p == start
        rows.append(row)
    assert rows == [
        [3, -1, -3, -2, -1, 2, -1],
        [1, -3, 2, -3, -2, -1, -3],
        [-1, -3, -2, 3, -2, 1, -2],
        [2, 3, 1, 1, 2, 3, 3, 1, 2],
    ]
    presentation = []
    for i in range(3):
        a, b, c = (1 + (i + j) % 3 for j in range(3))
        presentation.append([a, -b, a, b, c, a, -c])
    for row in rows[:3]:
        v = [-j for j in reversed(row)]
        assert sum(v[j:] + v[:j] in presentation for j in range(len(v))) == 1
    assert (
        len(
            {
                tuple(row.count(i) - row.count(-i) for i in range(1, 4))
                for row in rows[:3]
            }
        )
        == 3
    )
    for i, row in enumerate(presentation):
        assert [row.count(j) - row.count(-j) for j in range(1, 4)] == [
            3 * int(j == i) for j in range(3)
        ]
    return presentation


def check_deck(rows):
    vertices = list(product(range(3), repeat=3))
    edges = {(p, i): 3 * j + i + 1 for j, p in enumerate(vertices) for i in range(3)}
    matrix = []
    for p, row in product(vertices, rows):
        q = list(p)
        out = []
        for letter in row:
            i = abs(letter) - 1
            if letter < 0:
                q[i] = (q[i] - 1) % 3
            out.append(edges[tuple(q), i])
            if letter > 0:
                q[i] = (q[i] + 1) % 3
        assert tuple(q) == p
        matrix.append(out)
    assert rank(matrix) == 47
    assert len(edges) - len(vertices) + 1 - rank(matrix) == 8


def image():
    unit = (0, 1, 2)
    u, v = (1, 0, 2), (0, 2, 1)
    generators = [(unit, v, u), (u, unit, v), (v, u, unit)]
    group = [(unit,) * 3]
    index = {group[0]: 0}
    arrows = [[], [], []]
    for point in group:
        for i, g in enumerate(generators):
            q = tuple(mul(g[j], point[j]) for j in range(3))
            if q not in index:
                index[q] = len(group)
                group.append(q)
            arrows[i].append(index[q])
    assert len(group) == 108
    assert all(sum(len(cycles(p)) == 2 for p in g) % 2 == 0 for g in group)
    # Project the two centralizer elements in the quotient killing a.
    t, r, s = charts([g[0] for g in generators])
    assert mul(inv(t[2]), r[0], t[2]) == u
    assert mul(t[2], s[2], inv(t[2])) == v
    return [tuple(p) for p in arrows]


def check_regular(x, word):
    n = len(x[0])
    identity = tuple(range(n))
    assert mul(*(x[i] for i in word)) == identity
    t, r, s = charts(x)
    for triple in (x, r, s):
        assert all(all(len(row) == 2 for row in cycles(g)) for g in triple)
    for triple in (r, s):
        assert mul(*triple) == identity
        assert count_components(*triple) == 27
        for i in range(n):
            corners = {i, *(p[i] for p in triple)}
            assert len(corners) == 4
            triangles = {
                frozenset((j, triple[2][j], triple[1][triple[2][j]])) for j in corners
            }
            assert triangles == {frozenset(corners - {j}) for j in corners}
    kept = long_tree(t, r, s)
    assert len(kept) == 55 and all(len(c) == 1 for c in kept)
    assert 3 * n // 2 - (n - 1) == len(kept)
    # Independently compute the binary rank on the original undirected edges.
    edges = {
        (i, j): k + 1
        for k, (i, j) in enumerate(
            (i, j) for i in range(3) for j in range(n) if j < x[i][j]
        )
    }
    matrix = []
    for j in range(n):
        p = j
        out = []
        for i in reversed(word):
            q = x[i][p]
            out.append(edges[i, min(p, q)])
            p = q
        assert p == j
        matrix.append(out)
    assert len(edges) - n + 1 - rank(matrix) == 8
    # long_tree indexes V_2; t_0 sends it to L_1.  R_0 then sends L_1 to L_0.
    assert rank([matrix[r[0][t[0][j]]] for (j,) in kept]) == rank(matrix)


def check_dihedral(word):
    for k in (1, 2, 3, 5, 8, 13):
        n = 3 * k
        x = [
            tuple(range(n)),
            tuple(-i % n for i in range(n)),
            tuple((1 - i) % n for i in range(n)),
        ]
        for _ in range(3):
            p = mul(*(x[i] for i in word))
            assert [len(c) for c in cycles(p)] == [k] * 3
            x = x[1:] + x[:1]


if __name__ == "__main__":
    word = long_word()
    check_deck(schreier_words(word))
    check_regular(image(), word)
    check_dihedral(word)
    print(
        "index 108, balanced 55 by 55, mod-2 character dimension 8 in both presentations"
    )
