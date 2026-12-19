"""Check the hub masks, binary restriction argument and oriented gap words."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_modular_core import WORDS, table
from verify_nine_k33_returns import cyclic_word


def masks():
    charts = {}
    for a, b, h in table():
        if a < b and len(h) >= 2:
            charts.setdefault((a, b), set()).add(h)
    for (a, b), shared in charts.items():
        common = [w for w, r in WORDS.items() if {a, b} <= set(map(abs, r))]
        assert len({(a in WORDS[w]) == (b in WORDS[w]) for w in common}) == 1
        if len(common) == 3:
            assert set.intersection(*map(set, shared))
        elif len(common) > 3:
            assert a == 4 and b in (8, 9)
            if b == 8:
                rows = ["BC12", "BD02", "BD03", "BD12"]
                expected = {"14", "24", "124", "1234"}
            else:
                rows = ["BC23", "BC12", "BD12", "BD02"]
                expected = {"12", "23", "34", "234", "1234"}
            assert {
                "".join(str(i) for i, w in enumerate(rows, 1) if w in h) for h in shared
            } == expected
    return charts


def rank(rows):
    basis = {}
    for row in rows:
        x = 0
        for i in row:
            x ^= 1 << abs(i)
        while x:
            b = x.bit_length()
            if b not in basis:
                basis[b] = x
                break
            x ^= basis[b]
    return len(basis)


def traces(rot):
    step = {-j: k for row in rot for j, k in zip(row, row[1:] + row[:1])}
    result = []
    while step:
        i = next(iter(step))
        row = []
        while i in step:
            row.append(i)
            i = step.pop(i)
        assert i == row[0]
        result.append(row)
    return result


def circuits(left, right, E):
    return traces(
        [[i for i in left if i in E], [-i for i in reversed(right) if i in E]]
    )


def agree(left, right, E):
    l = [i for i in left if i in E]
    r = [i for i in right if i in E]
    if not l:
        return True
    j = r.index(l[0])
    return l == r[j:] + r[:j]


def gap(left, right, controls, Y):
    assert controls and agree(left, right, controls)
    rot = {i: [] for i in controls}
    ends = {i: [] for i in Y}
    for sign, row in ((1, left), (-1, right)):
        i = row.index(min(controls))
        for j in row[i:] + row[:i]:
            if j in controls:
                at = j
            elif j in Y:
                rot[at].append(sign * j)
                ends[j].append(at)
    rotations = [
        [i for i in r if i > 0] + [i for i in reversed(r) if i < 0]
        for r in rot.values()
    ]
    faces = traces(rotations)
    raw = circuits(left, right, controls | Y)

    def read(rows):
        return sorted(cyclic_word(r) for r in rows if r)

    assert read(faces) == read([[i for i in row if abs(i) in Y] for row in raw])
    # Rank of the vertex-edge incidence matrix.
    cycles = len(Y) - rank(rotations)
    return rank(faces) == cycles, ends


def check(left, right, labels, stats):
    rows = {w: {i for i, h in labels.items() if w in h} for w in WORDS}
    faces = {w: circuits(left, right, E) for w, E in rows.items()}
    if rank(row for words in faces.values() for row in words) != len(left) - 1:
        return
    stats["passing binary tests"] += 1
    shared = {i for i, h in labels.items() if len(h) > 1}
    if not shared:
        assert agree(left, right, set(left))
        return
    pruned = []
    for w, E in rows.items():
        before = circuits(left, right, E & shared)
        assert len(before) + len(E - shared) == len(faces[w])
        pruned.extend(before)
    assert rank(pruned) == len(shared) - 1
    stats["deleted singletons"] += len(left) - len(shared)
    for h in set(labels.values()):
        if len(h) >= 2 and h != {"BC12", "BD12"}:
            assert agree(left, right, {i for i, g in labels.items() if g == h})
    if not all(
        labels[i] in ({"BC23", "BC12"}, {"BC12", "BD12"}, {"BD12", "BD02"})
        for i in shared
    ):
        return
    X, Y, Z = (
        {i for i in shared if labels[i] == h}
        for h in ({"BC23", "BC12"}, {"BC12", "BD12"}, {"BD12", "BD02"})
    )
    if X and Z:
        px, bx = gap(left, right, X, Y)
        pz, cz = gap(left, right, Z, Y)
        assert px and pz
        assert rank([0, *bx[i], *cz[i]] for i in Y) == 1 + rank(bx.values()) + rank(
            cz.values()
        )
        stats["plane graph pairs"] += 1


def main():
    table_cache = table()
    charts = masks()
    stats = Counter()
    rng = Random(511)
    for _ in range(3000):
        a, b = rng.choice(list(charts))
        choices = sorted(
            [h for i, j, h in table_cache if (i, j) == (a, b) and h], key=sorted
        )
        left = list(range(1, rng.randrange(5, 14)))
        right = left.copy()
        rng.shuffle(right)
        check(left, right, {i: rng.choice(choices) for i in left}, stats)
    for n in range(3, 8):
        left = list(range(1, n + 1))
        for _ in range(6):
            t = ["X", "Y", "Z"] + rng.choices(["X", "Y", "Z"], k=n - 3)
            rng.shuffle(t)
            X, Y, Z = ({i for i, j in zip(left, t) if j == k} for k in "XYZ")
            labels = {
                i: frozenset(
                    ("BC23", "BC12")
                    if i in X
                    else ("BC12", "BD12")
                    if i in Y
                    else ("BD12", "BD02")
                )
                for i in left
            }
            for tail in permutations(left[1:]):
                right = [1, *tail]
                if agree(left, right, X) and agree(left, right, Z):
                    gap(left, right, X, Y)
                    gap(left, right, Z, Y)
                    stats["gap words"] += 2
                check(left, right, labels, stats)
    assert stats["plane graph pairs"] and stats["deleted singletons"]
    print(dict(stats))


if __name__ == "__main__":
    main()
