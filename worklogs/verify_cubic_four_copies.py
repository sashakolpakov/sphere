"""Compare graph relators in free letters with the interval grammar on a cut tree."""

from collections import Counter
from itertools import product
from random import Random

from verify_complementary_matching_forests import number, orbit_labels
from verify_cyclic_involution_word import independent
from verify_four_port_matching_grammar import (
    HOLE,
    close,
    join,
    normalized,
    port_words,
    rotate,
)
from verify_matching_free_product import labels
from verify_positive_tree_branch_extension import cycles


def turn(h, i):
    offset = 1 if i >= 2 else -1
    return 3 * (h // 3) + (h + offset) % 3, 3 - i


def signed_graph(p, t):
    # Replace each missing edge by a direct connection at each of its two ends.
    st = []
    for h in range(len(p)):
        for s in range(2):
            k, z = (p[h], (t[h] - 2 * s) % 4 // 2) if t[h] % 2 else (h, 1 - s)
            g, i = turn(k, 2 * z)
            st.append(2 * g + i // 2)
    assert len(cycles(st)) % 2 == 0
    v = len(p) // 3
    b = sum(s % 2 for s in t) // 2
    k = number(
        tuple(3 * (h // 3) + (h + 1) % 3 for h in range(len(p))),
        tuple(j if t[h] % 2 else h for h, j in enumerate(p)),
    )
    f = len(cycles(st)) // 2
    assert v - b + f <= 2 * k
    link = []
    across = []
    for h in range(len(p)):
        for s in range(2):
            if t[h] % 2:
                link.append(2 * p[h] + (t[h] - 2 * s) % 4 // 2)
                across.append(2 * h + s)
            else:
                link.append(2 * h + 1 - s)
                across.append(2 * p[h] + s)
    faces = orbit_labels(st, link)
    comps = orbit_labels(st, link, across)
    assert len(set(faces)) == f
    active = [2 * h for h in range(len(p)) if not t[h] % 2]
    forest = len({faces[a] for a in active}) == k + len({comps[a] for a in active}) - 1
    return v - b + f == 2 * k, forest, comps


def tree_data(p):
    seen = {0}
    q = [0]
    tree = set()
    for v in q:
        for h in range(3 * v, 3 * v + 3):
            k = p[h]
            w = k // 3
            if w not in seen:
                seen.add(w)
                q.append(w)
                tree.update([h, k])
    if 3 * len(seen) == len(p):
        return tree


def compare(p, t):
    tree = tree_data(p)
    leaves = []

    def branch(h):
        k = p[h]
        if h in tree:
            pair = [3 * (k // 3) + (k + s) % 3 for s in (1, 2)]
            ex = join(*(branch(a) for a in pair))
            rotation = 3 - t[h]
        else:
            leaves.append(h)
            ex = HOLE
            rotation = 2 - t[h] if h < k else 0
        for _ in range(rotation % 4):
            ex = rotate(ex)
        return ex

    wire = close(join(join(branch(0), branch(1)), branch(2)))
    f = [leaves.index(p[h]) for h in leaves]
    g, (_, names) = labels(f, [0] * len(f))
    letters = dict(zip(leaves, names))
    step = []
    for h in range(len(p)):
        for i in range(4):
            a, b = turn(p[h], (t[h] - i) % 4)
            step.append(4 * a + b)
    result = Counter()
    support = []
    colours = {0: 0}
    queue = [0]
    for v in queue:
        for h in range(3 * v, 3 * v + 3):
            w = p[h] // 3
            if w not in colours:
                queue.append(w)
                colours[w] = colours[v] ^ (1 - t[h] % 2)
    cut = all(
        colours[h // 3] ^ colours[p[h] // 3] == 1 - t[h] % 2 for h in range(len(p))
    )
    for w in cycles(step):
        assert sum(1 - t[i // 4] % 2 for i in w) % 2 == 0
        if cut:
            assert len({i % 2 ^ colours[i // 12] for i in w}) == 1
        word = normalized([x for i in w for x in letters.get(i // 4, ())])
        if word:
            result[word] += 1
            mask = 0
            for x in word:
                mask ^= 1 << (abs(x) - 1)
            support.append(mask)
    assert result == port_words(wire, f)
    full = len(independent(support)) == g
    planar, forest, comps = signed_graph(p, t)
    for w in cycles(step):
        assert len({comps[2 * (i // 4)] for i in w if not t[i // 4] % 2}) <= 1
    assert not full or (planar and cut and forest)
    if all(x % 2 for x in t):
        assert full == planar
    return int(full)


def assign(p, values):
    t = [0] * len(p)
    for h, val in zip([i for i, j in enumerate(p) if i < j], values, strict=True):
        t[h] = t[p[h]] = val
    return t


def main():
    count = full = 0
    for p in ((3, 4, 5, 0, 1, 2), (1, 0, 3, 2, 5, 4)):
        for vals in product(range(4), repeat=3):
            full += compare(p, assign(p, vals))
            count += 1
    rng = Random(1701)
    for n in range(4, 22, 2):
        size = n * 3
        for _ in range(120):
            while True:
                p = list(range(size))
                ends = rng.sample(range(size), size)
                for a, b in zip(ends[::2], ends[1::2]):
                    p[a], p[b] = b, a
                if tree_data(p):
                    break
            for alphabet in [(1, 3), (0, 1, 2, 3)]:
                full += compare(p, assign(p, rng.choices(alphabet, k=size // 2)))
                count += 1
    print("Checked", count, "cubic turn systems,", full, "of full binary rank.")


if __name__ == "__main__":
    main()
