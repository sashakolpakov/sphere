"""Convert cubic matched pole rotations to signed wires of length one."""

from itertools import permutations, product
from random import Random

from verify_paired_registration_wires import ROT
from verify_residue_complements import from_cycles, inv, mul
from verify_six_tree_batches import cc, transitive


def canonical(row):
    rev = tuple(-i for i in reversed(row))
    return min(t[j:] + t[:j] for t in (row, rev) for j in range(3))


def check(rows, colours):
    n = len(rows)
    letters = [x for row in rows for x in row]
    where = [[j for j, x in enumerate(letters) if abs(x) == i + 1] for i in range(n)]
    assert all(len(c) == 3 for c in where)
    colours = sum(colours, ())
    assert all(len({colours[j] for j in c}) == 3 for c in where)
    rot = from_cycles(
        [
            tuple(2 * j + side for j in (c if side == 0 else reversed(c)))
            for c in where
            for side in (0, 1)
        ]
    )
    links = []
    for row in range(n):
        for t in range(3):
            u = 3 * row + t
            v = 3 * row + (t + 1) % 3
            links.append((2 * u + (letters[u] > 0), 2 * v + (letters[v] < 0)))
    turn = from_cycles(links)
    target = {}
    rename = {}
    for i in range(n):
        mark = colours.index(0, 3 * i, 3 * i + 3)
        a, b = 2 * mark, 2 * mark + 1
        if colours[turn[a] // 2] == 1:
            a, b = b, a
        assert (colours[turn[a] // 2], colours[turn[b] // 2]) == (2, 1)
        target[a] = 8 * i + 4
        target[b] = 8 * i + 7
        rename[abs(letters[mark])] = (i + 1) * (-1 if a % 2 else 1)
        target[rot[a]] = 8 * i + 3
        target[rot[rot[a]]] = 8 * i + 2
        target[rot[b]] = 8 * i + 6
        target[rot[rot[b]]] = 8 * i + 5
    pi = from_cycles([tuple(8 * i + x for x in c) for i in range(n) for c in ROT])
    pairs = []
    alpha = {}
    beta = {}
    degree = []
    all_dc = True
    for i in range(n):
        for colour, marks, signed in [(1, (0, 7), alpha), (2, (1, 4), beta)]:
            j = colours.index(colour, 3 * i, 3 * i + 3)
            a, b = 2 * j, 2 * j + 1
            if colours[turn[a] // 2] == 0:
                a, b = b, a
            assert colours[turn[a] // 2] == 3 - colour
            assert target[turn[b]] == 8 * i + marks[1]
            src = target[a], target[b]
            assert src[0] // 8 == src[1] // 8
            assert {x % 8 for x in src} in ({2, 6}, {3, 5})
            if colour == 1:
                all_dc &= min(src) % 8 == 3
            dst = tuple(8 * i + x for x in marks)
            pairs.extend(zip(src, dst, strict=True))
            signed[i] = (src[0] // 8 + 1) * (1 if src[0] < src[1] else -1)
            degree.append(src[0] // 8)
    assert sorted(degree) == sorted(list(range(n)) * 2)
    mu = from_cycles(pairs)
    assert transitive(pi, mu) == transitive(rot, turn)
    assert cc(mul(pi, mu)) == cc(mul(rot, turn))
    # Suppress X. Compare every turn and all matched incidences including loops.
    for i, u in target.items():
        assert pi[u] == target[rot[i]]
        assert (u % 8, target[i ^ 1] % 8) in (
            (4, 7),
            (7, 4),
            (2, 6),
            (6, 2),
            (3, 5),
            (5, 3),
        )
        y = mu[u]
        if y % 8 <= 1:
            y = mu[pi[y]]
        assert y == target[turn[i]]
    for i, row in enumerate(rows):
        original = tuple(rename[abs(x)] * (1 if x > 0 else -1) for x in row)
        assert canonical(original) == canonical((alpha[i], -i - 1, -beta[i]))
    return all_dc, transitive(pi, mu) and cc(mul(pi, mu)) == n + 2


def fixed_order(u, v):
    n = len(u)
    p = mul(u, inv(v))
    q = mul(inv(v), u, v)
    assert mul(v, v) == mul(inv(p), v, q)
    pairs = []
    for i in range(n):
        pairs.extend(
            (
                (8 * i, 8 * u[i] + 3),
                (8 * i + 7, 8 * u[i] + 5),
                (8 * i + 1, 8 * v[i] + 2),
                (8 * i + 4, 8 * v[i] + 6),
            )
        )
        # Substitute x_{v i}=y_i^{-1} into the wire row at v i.
        adj = inv(v)
        row = (-(adj[u[v[i]]] + 1), adj[v[i]] + 1, adj[v[v[i]]] + 1)
        assert row == (-(q[i] + 1), i + 1, v[i] + 1)
    mu = from_cycles(pairs)
    pi = from_cycles([tuple(8 * i + x for x in c) for i in range(n) for c in ROT])
    faces = mul(pi, mu)
    assert transitive(pi, mu) == transitive(p, q)
    assert cc(faces) == cc(p) + cc(q) + cc(mul(p, q))
    idx = mul(inv(p), inv(q))
    for i in range(n):
        j = faces[8 * i + 4]
        while j % 8 != 4:
            j = faces[j]
        assert j == 8 * idx[i] + 4


def main():
    rows = ((-1, 1, -2), (3, -3, 1), (2, -3, 2))
    supported = 0
    for choices in product(permutations(range(3)), repeat=3):
        if any(
            len(
                {
                    choices[j][i]
                    for j, row in enumerate(rows)
                    for i, v in enumerate(row)
                    if abs(v) == letter
                }
            )
            != 3
            for letter in (1, 2, 3)
        ):
            continue
        first, plane = check(rows, choices)
        assert plane and not first
        supported += 1
    assert supported
    rng = Random(519)
    for n in range(1, 25):
        for _ in range(10):
            perms = [rng.sample(range(1, n + 1), n) for _ in range(3)]
            colours = [tuple(rng.sample(range(3), 3)) for _ in range(n)]
            rows = [
                tuple(rng.choice((1, -1)) * perms[x][i] for x in seq)
                for i, seq in enumerate(colours)
            ]
            check(rows, colours)
            fixed_order(*(tuple(x - 1 for x in a) for a in perms[:2]))
    print(
        "Verified matching inverse, signed cubic words, rotations and",
        supported,
        "counterexample colourings.",
    )


if __name__ == "__main__":
    main()
