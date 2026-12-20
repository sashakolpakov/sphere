"""Read V without supplying the activation order or the targets of tree edges."""

from collections import Counter
from random import Random

from verify_full_first_commutator import expand, power_tree
from verify_noncrossing_conjugator import coordinates, numbers
from verify_positive_three_letter_return import cycles, mul, orbits, transitive


def choose_edges(f, s, v, rng):
    comp = numbers(f)
    waiting = list(orbits(s))
    seeds, witness, tree = [], [], []

    def ready(i):
        return comp[i] == comp[v[i]]

    while waiting:
        active = [c for c in waiting if any(map(ready, c))]
        block = rng.choice(active or waiting)
        waiting.remove(block)
        if active:
            witness.append(rng.choice([i for i in block if ready(i)]))
        else:
            seeds.append((block[0], v[block[0]]))
        for i in rng.sample(block, len(block)):
            a, b = comp[i], comp[v[i]]
            if a != b:
                tree.append(i)
                comp = {j: (a if z == b else z) for j, z in comp.items()}
    assert len(set(comp.values())) == 1
    assert len(tree) == cycles(f) - 1
    return seeds, set(tree), witness


def batch(a, b, marked, install, emit, mate):
    """Given two open lists, split at all newly internal witnesses."""
    aa = [u for u in a if u in marked]
    bb = [u for u in b if u in marked]
    choices = []
    if mate is not None:
        for i, u in enumerate(aa):
            if mate[u] in bb:
                choices.append((i, bb.index(mate[u])))
    desc = None
    if choices:
        # Start in the middle to exercise both recursive branches.
        i, j = choices[len(choices) // 2]
        options = [(i, len(bb) - j - 1, 0), (len(aa) - i - 1, j, 1)]
        desc = min(options, key=lambda row: row[0] + row[1])
    rec = emit(desc)
    if rec is None:
        return [a + b]
    l, r, side = rec
    assert 2 * (l + r) <= len(aa) + len(bb) - 2
    x, y = (aa[l], bb[-1 - r]) if side == 0 else (aa[-1 - l], bb[r])
    install(x, y)
    i, j = a.index(x), b.index(y)
    return batch(a[:i], b[j + 1 :], marked, install, emit, mate) + batch(
        a[i + 1 :], b[:j], marked, install, emit, mate
    )


def run(f, s, x, seeds, tree, marked, loops, emit, mate=None):
    answer = {}
    contours = [[u for i in c for u in (2 * i, 2 * i + 1)] for c in orbits(f)]

    def install(a, b):
        if a % 2:
            a, b = b, a
        assert a % 2 == 0 and b % 2 == 1
        i, j = a // 2, b // 2
        assert i not in answer
        while i not in answer:
            answer[i] = j
            i, j = s[i], x[j]
        assert answer[i] == j

    def cut(u):
        row = next(a for a in contours if u in a)
        contours.remove(row)
        k = row.index(u)
        return row[k + 1 :] + row[:k]

    for i, j in seeds:
        install(2 * i, 2 * j + 1)
    # The initial pairs are parsed from parentheses in the initial vertex orders.
    stack = []
    for u, opening in loops:
        if opening:
            stack.append(u)
        else:
            v = stack.pop()
            z = cut(v)
            i = z.index(u)
            contours.extend([z[:i], z[i + 1 :]])
            install(v, u)
    assert not stack
    remaining = tree.copy()
    while remaining:
        i = min(remaining.intersection(answer))
        remaining.remove(i)
        a, b = cut(2 * i), cut(2 * answer[i] + 1)
        contours.extend(batch(a, b, marked, install, emit, mate))
    assert len(answer) == len(f)
    return tuple(answer[i] for i in range(len(f)))


def verify(x, v, rng, features):
    s, _, f = coordinates(x, v, rng)
    assert transitive(v, f)
    assert cycles(mul(f, v)) == cycles(v)
    assert cycles(f) + 2 * cycles(v) == len(v) + 2
    seeds, tree, witness = choose_edges(f, s, v, rng)
    mate = {}
    for i in witness:
        a, b = 2 * i, 2 * v[i] + 1
        mate[a], mate[b] = b, a
    loops = []
    for c in orbits(f):
        row = [u for i in c for u in (2 * i, 2 * i + 1)]
        local = [u for u in row if u in mate and mate[u] in row]
        loops.extend((u, local.index(u) < local.index(mate[u])) for u in local)
    data = (f, s, x, seeds, tree, set(mate), loops)
    code = []

    def write(item):
        code.append(item)
        return item

    assert run(*data, write, mate) == v
    it = iter(code)
    assert run(*data, lambda _: next(it)) == v
    assert list(it) == []
    features.update(
        seeds=len(seeds),
        trees=len(tree),
        loops=len(loops) // 2,
        new=sum(t is not None for t in code),
    )
    assert sum(t is not None for t in code) + len(loops) // 2 == len(witness)


def nested():
    # Many new chords and external marks interspersed on both lists.
    a = list(range(32))
    b = list(range(32, 64))
    marked = set(a + b)
    pairs = [(i, 63 - i) for i in range(1, 32, 2)]
    mate = {u: 100 + u for u in marked}
    for i, j in pairs:
        mate[i], mate[j] = j, i
    code = []
    first = []

    def write(item):
        code.append(item)
        return item

    left = batch(a, b, marked, lambda i, j: first.append((i, j)), write, mate)
    assert sorted(first) == pairs
    it = iter(code)
    second = []
    right = batch(
        a, b, marked, lambda i, j: second.append((i, j)), lambda _: next(it), None
    )
    assert first == second and left == right
    assert {t[2] for t in code if t} == {0, 1}
    assert sum(map(len, left)) == len(marked) - 2 * len(pairs)


def main():
    nested()
    rng = Random(88521)
    features = Counter()
    for g in (1, 3, 7, 15):
        for k in (1, 3, 5):
            x, v = power_tree(g, k, rng)
            verify(x, v, rng, features)
            for sites in ({0}, set(range(0, len(x), 3)), set(range(len(x)))):
                xx, vv, *_ = expand(x, v, sites)
                verify(xx, vv, rng, features)
    assert all(features[k] > 0 for k in ("seeds", "trees", "loops", "new")), features
    print("Decoded conjugators from seed pairs, loop parentheses and join distances.")


if __name__ == "__main__":
    main()
