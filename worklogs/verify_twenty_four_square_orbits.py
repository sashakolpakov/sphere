"""Check exact normal square-orbits and compute the native returns of the 24-sheet base.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_twenty_four_square_orbits.py
"""

from collections import Counter

from verify_quartic_sextic_mother import layered_pair, transfer
from verify_ribbon_obstruction_for_one_short_return import compose, inverse, orbits
from verify_two_fourth_powers import cube_flag_rows, regina


def closure_orbits(rows, seed):
    """Least congruence for the named action that kills the seed permutation."""
    parent = list(range(len(seed)))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    queue = list(enumerate(seed))
    for i, j in queue:
        x, y = root(i), root(j)
        if x != y:
            parent[y] = x
            queue.extend((row[x], row[y]) for row in rows)
    return tuple(root(i) for i in range(len(seed)))


def assert_same_partition(left, right):
    assert len(set(left)) == len(set(right)) == len(set(zip(left, right)))


def native_w(a, t):
    return compose(t, compose(a, compose(inverse(t), compose(a, t))))


def check(tri):
    flags, ranks = cube_flag_rows(tri)
    shore = {0: 0}
    queue = [0]
    for i in queue:
        for row in ranks:
            j = row[i]
            if j not in shore:
                shore[j] = 1 - shore[i]
                queue.append(j)
    black = [i for i in range(len(flags)) if not shore[i]]
    name = {i: j for j, i in enumerate(black)}
    rows = tuple(tuple(name[ranks[0][ranks[r][i]]] for i in black) for r in (1, 2, 3))
    parity = [flags[i][2].bit_count() % 2 for i in black]
    assert_same_partition(closure_orbits(rows, compose(rows[0], rows[0])), parity)
    p, q = layered_pair(rows, (0, 1, 2, 2))
    a, t = transfer(q, p)
    w = native_w(a, t)
    blocks = tuple(
        8 * grade + 4 * bit + layer
        for grade in range(3) for bit in parity for layer in range(4)
    )
    assert_same_partition(closure_orbits((a, t), compose(w, w)), blocks)
    base_p, base_q = layered_pair(((1, 0),) * 3, (0, 1, 2, 2))
    base_a, base_t = transfer(base_q, base_p)
    base_w = native_w(base_a, base_t)
    for big, small in ((a, base_a), (t, base_t), (w, base_w)):
        assert all(blocks[big[i]] == small[b] for i, b in enumerate(blocks))

    by_block = [[i for i, base in enumerate(blocks) if base == b] for b in range(24)]
    counts = Counter()
    for letter, big, small in (("a", a, base_a), ("w", w, base_w)):
        for cyc in orbits(range(24), small):
            rep = min(cyc)
            fibre = by_block[rep]
            permutation = big
            for _ in range(1, len(cyc)):
                permutation = compose(permutation, big)
            lengths = {len(c) for c in orbits(fibre, permutation)}
            counts[letter, rep // 8, rep % 4, tuple(sorted(lengths))] += 1
            if letter == "a" or (rep < 8 and rep % 4):
                assert lengths == {1}
            elif rep < 8:
                assert lengths == {2}
            else:
                assert lengths.issubset({1, 2})
    result = Counter()
    for (letter, grade, layer, _), amount in counts.items():
        if letter == "a" or grade == 0 and layer:
            result["trivial"] += amount
        elif grade == 0:
            result["free involution"] += amount
        else:
            result["outer"] += amount
    assert result == {"trivial": 13, "free involution": 1, "outer": 16}
    return len(a)


if __name__ == "__main__":
    for sample in (
        regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
        regina.Example3.sphereBundle(), regina.Example3.threeTorus(),
    ):
        degree = check(sample)
        print(f"{sample.isoSig()}: {degree} sheets, 24 square-orbits, 1+16 involutive fibre returns")
