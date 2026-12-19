"""Check the five specified pairs and their projection to all six flag words."""

from itertools import combinations, permutations

from verify_common_cube_colours import COLOURS, TURNS, E, F
from verify_five_directed_returns import parts
from verify_nine_k33_returns import cyclic_word
from verify_paired_cube_returns import auxiliary, components, packets
from verify_uniform_eight_cycle import inv, mul, perm, transitive

edges = [(v, v ^ (1 << j)) for j in range(3) for v in range(8) if not (v >> j & 1)]
code = "_120_320_320"


def identify():
    vertices = parts(E) + parts(F)
    u = vertices[0]
    across = {a: next(k for k in range(4, 8) if a in vertices[k]) for a in u}
    lab = {0: 0}
    for c, a in zip((1, 2, 4), u):
        lab[across[a]] = c
    for j in range(1, 4):
        (other,) = [
            k for k in lab if k >= 4 and not set(vertices[k]) & set(vertices[j])
        ]
        lab[j] = 7 - lab[other]
    (last,) = set(range(8)) - lab.keys()
    lab[last] = 7
    names = [
        edges.index(tuple(sorted(lab[j] for j in range(8) if i in vertices[j])))
        for i in range(12)
    ]
    assert {frozenset((names[i], names[j])) for i, j in TURNS} == {
        frozenset((i, j))
        for i, j in combinations(COLOURS, 2)
        if set(edges[i]) & set(edges[j])
    }
    return names


def check(pattern, r):
    k = len(r[0])
    match = tuple(
        12 * (r[int(t)][j] if t != "_" else j) + i
        for j in range(k)
        for i, t in enumerate(pattern)
    )
    assert match == inv(match)
    label = {
        12 * j + i: (1 if j < r[int(t)][j] else -1)
        * (1 + k * int(t) + min(j, r[int(t)][j]))
        for j in range(k)
        for i, t in enumerate(pattern)
        if t != "_"
    }
    fixed = set(range(12 * k)) - label.keys()
    paths = []
    actual = set()
    for rot in packets(k):
        arcs, polys = auxiliary(rot, match, label)
        paths.extend((a, b) for a, b, w in arcs)
        for w in polys:
            if cyclic_word(w):
                actual.add(cyclic_word(w))
    assert components(fixed, paths)[0] == len(parts(*r[1:]))
    expected = set()
    for x, y in combinations(range(4), 2):
        for o in parts(r[x], r[y]):
            p = o[0]
            w = []
            while True:
                for rank in (x, y):
                    q = r[rank][p]
                    w.append((1 if p < q else -1) * (1 + k * rank + min(p, q)))
                    p = q
                if p == o[0]:
                    break
            expected.add(cyclic_word(w))
    assert expected == actual


def main():
    names = identify()
    pattern = [code[j] for j in names]
    pairs = [
        tuple(sorted((names[i], names[j])))
        for i, j in TURNS
        if 1 in (names[i] // 4, names[j] // 4) and "_" not in (pattern[i], pattern[j])
    ]
    assert {
        tuple(sorted((edges[i], edges[j]))) for i, j in pairs if code[i] == code[j]
    } == {
        ((1, 3), (1, 5)),
        ((4, 5), (4, 6)),
        ((2, 6), (4, 6)),
        ((5, 7), (6, 7)),
        ((3, 7), (5, 7)),
    }
    assert len(pairs) == 10
    assert all(abs(int(code[i]) - int(code[j])) != 1 for i, j in pairs)
    flags = list(permutations(range(4)))
    r = [
        tuple(flags.index(mul(v, perm(4, (j, j + 1)))) for v in flags) for j in range(3)
    ]
    connected = set()
    for a in [(0, 1), (0, 1, 2, 3), (0, 1, 3, 2)]:
        for b in [(2, 3), (2, 3, 0, 1), (2, 3, 1, 0)]:
            g, h = perm(4, a), perm(4, b)
            steps = [g, inv(g), h, inv(h)]
            last = tuple(flags.index(mul(steps[v[-1]], v)) for v in flags)
            check(pattern, [*r, last])
            connected.add(transitive(*r[1:], last))
    assert connected == {True, False}
    print(
        "All five digon pairs, six projected return families and endpoint test passed."
    )


if __name__ == "__main__":
    main()
