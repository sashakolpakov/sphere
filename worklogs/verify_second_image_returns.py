"""Read second-image cosets in the four-block action by folding free words."""

from collections import Counter
from random import Random

from verify_five_directed_returns import parts
from verify_four_block_full_return import chart, path
from verify_four_block_tree_paths import long_chain, sample
from verify_square_zero_tree_returns import decode, nested, reduce_linear
from verify_uniform_eight_cycle import inv, inverse


def folded(generators):
    # Labelled wedge at vertex zero, with an inverse for each step.
    edges = []
    parent = [0]
    for word in generators:
        if not word:
            continue
        at = 0
        for j, x in enumerate(word):
            if j + 1 < len(word):
                dest = len(parent)
                parent.append(dest)
            else:
                dest = 0
            edges.extend([(at, x, dest), (dest, -x, at)])
            at = dest

    def find(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    while True:
        step = {}
        for a, x, b in edges:
            a, b = find(a), find(b)
            c = step.setdefault((a, x), b)
            if c != b:
                parent[max(c, b)] = min(c, b)
                break
        else:
            break
    vertices = {0} | {i for i, _ in step}
    rank = len(step) // 2 + 1 - len(vertices)
    initial = {-x for i, x in step if i == 0}
    assert all(v > 0 for v in initial) and len(initial) <= 2 * rank

    def accepts(word):
        at = 0
        for x in reduce_linear(word):
            at = step.get((at, x), -1)
        return at == 0

    assert all(accepts(w) for w in generators)
    return initial, rank, accepts


def check(p, q, x, stats):
    n = len(p)
    s = path(q, x)
    v = {i: min(c) + 1 for c in parts(x) for i in c}
    a = [v[i] for i in inv(p)]
    f = {v[0]: ()}
    i = 0
    for _ in range(n):
        j = s[i]
        w = reduce_linear((*f[v[i]], -a[i], a[q[i]]))
        assert f.setdefault(v[j], w) == w
        i = j
    assert i == 0 and len(f) == len(set(v.values()))

    def phi(w):
        return reduce_linear(i for h in w for i in (f[h] if h > 0 else inverse(f[-h])))

    initial, rank, accepts = folded([phi(w) for w in f.values()])

    def same(i, j):
        return accepts((*inverse(f[v[i]]), *f[v[j]]))

    other = path(p, q, inv(p))
    assert all(same(i, other[i]) for i in s)
    back = inv(x)
    tau = []
    for i in range(n):
        j = s[i]
        while not same(i, j):
            j = s[j]
        k = back[j]
        tau.append(k)
        if a[i] != a[k]:
            assert {a[i], a[k]} <= initial
            stats["changed"] += 1
    assert decode(p, x, tuple(tau), list(map(frozenset, parts(other)))) == q
    stats["positive rank" if rank else "zero rank"] += 1
    if len(initial) < rank:
        stats["fewer first letters than rank"] += 1


def main():
    rng = Random(6490)
    stats = Counter()
    for k in range(1, 12):
        check(*nested(k), stats)
        for t in range(120):
            x, q, p = sample(k, rng) if t else long_chain(k)
            if chart(p, x):
                check(p, q, x, stats)
    assert stats["positive rank"] and stats["zero rank"] and stats["changed"]
    print(dict(stats))


if __name__ == "__main__":
    main()
