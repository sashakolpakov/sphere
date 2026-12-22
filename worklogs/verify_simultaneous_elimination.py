"""Check the maximal pair of elimination groups in the integer comparison."""

from itertools import permutations, product
from random import Random

from verify_cubic_involution_tree import defect
from verify_tree_collision import inv, matrix, sub


def partition(rows, pivot):
    n = len(rows)
    name = inv(pivot) + (n,)
    steps = [tuple(name[j] for j in row) for row in rows]
    reach = [{i} | (set(row) - {n}) for i, row in enumerate(steps)]
    for j in range(n):
        for i in range(n):
            if j in reach[i]:
                reach[i] |= reach[j]
    blocks = []
    seen = set()
    for i in sorted(range(n), key=lambda u: len(reach[u])):
        if i in seen:
            continue
        block = [j for j in reach[i] if i in reach[j]]
        blocks.append(block)
        seen.update(block)
        assert not (reach[i] - seen)
        cols = [[block.index(k) for k in steps[j] if k in block] for j in block]
        assert defect(len(block), cols) == 0
    return steps, blocks


def test(f, g, alpha, beta, rng):
    n = len(f)
    e = sub(matrix(alpha), matrix(beta))

    def marks(steps, blocks):
        out = {}
        for part in blocks:
            part = rng.sample(part, len(part))
            for j, i in enumerate(part):
                out[i] = (tuple(u in part for u in steps[i]), j)
        return out

    def proj(a, b):
        return [
            [
                sum(
                    e[i][j] * sum(p == u and q == v for p, q in zip(gs[i], fs[j]))
                    for i in a
                    for j in b
                )
                for v in b
            ]
            for u in a
        ]

    def pivots(rows):
        return {p for p in product(*rows) if set(p) == set(range(n))}

    count = 0
    for pf, pg in product(pivots(f), pivots(g)):
        fs, fc = partition(f, pf)
        gs, gc = partition(g, pg)
        fm, gm = marks(fs, fc), marks(gs, gc)
        assert not any(map(any, proj(range(n), range(n))))
        if alpha == beta:
            continue
        for a in reversed(gc):
            for b in reversed(fc):
                nz = [(i, j) for i in a for j in b if e[i][j]]
                if nz:
                    break
            if nz:
                break
        assert not any(map(any, proj(a, b)))
        # If internal flags agree, summing the maximal block kills its row sums.
        if all(gm[i][0] == fm[j][0] for i, j in nz):
            assert not any(sum(e[i][j] for j in b) for i in a)
        assert any(gm[i] != fm[j] for i, j in nz)
        count += 1
    return count


def main():
    parent = (6, 0, 1, 2, 1, 6)

    def system(target):
        return [(t, i, parent[i]) for i, t in enumerate(target)]

    f = system((3, 5, 4, 1, 6, 0))
    g = system((4, 3, 5, 1, 6, 0))
    alpha = (0, 2, 1, 3, 5, 4)
    beta = (1, 0, 2, 4, 3, 5)
    rng = Random(9185)
    # Change both the variable names and row order.
    count = 0
    for order in permutations(range(3)):
        names = tuple(rng.sample(range(6), 6)) + (6,)
        p = tuple(rng.sample(range(6), 6))
        target = [tuple(names[g[i][k]] for k in order) for i in inv(p)]
        source = [tuple(row[k] for k in order) for row in f]
        count += test(
            source, target, tuple(p[i] for i in alpha), tuple(p[i] for i in beta), rng
        )
    assert count
    print("Verified maximal block separation under", count, "pairs of pivot systems")


if __name__ == "__main__":
    main()
