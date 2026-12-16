"""Check three-role transporter word elimination and directed circuit coverage."""

from collections import Counter
from itertools import permutations, product

from verify_clock_cycle_substitution import cycles, inverse


def mul(a, b):
    return [a[j] for j in b]


def involution(p, first):
    a = list(range(p))
    for i in range(first, p-1, 2):
        a[i], a[i+1] = a[i+1], a[i]
    return a


def transporters(a, s):
    source = cycles(s)
    target = cycles(a)
    sa, = [c[0] for c in source if len(c) == 1]
    ta, = [c[0] for c in target if len(c) == 1]
    pairs = [c for c in source if len(c) == 2]
    for images in permutations(c for c in target if len(c) == 2):
        for reverse in product((0, 1), repeat=len(pairs)):
            pi = [None] * len(a)
            pi[sa] = ta
            for (u, v), pair, bit in zip(pairs, images, reverse, strict=True):
                pi[u], pi[v] = pair[bit], pair[1-bit]
            yield pi


def submatchings(a):
    pairs = [c for c in cycles(a) if len(c) == 2]
    for bits in product((0, 1), repeat=len(pairs)):
        r = list(range(len(a)))
        for (i, j), bit in zip(pairs, bits, strict=True):
            if bit:
                r[i], r[j] = r[j], r[i]
        yield r


def canonical(word):
    w = tuple(word)
    return min(w[j:] + w[:j] for j in range(len(w)))


def check_native(a, s, pi, r, names):
    p = len(a)
    one = list(range(p))
    t = mul(inverse(r), a)
    assert mul(pi, mul(s, inverse(pi))) == inverse(a)
    R = [j*p+k for j, perm in enumerate((r, s, t)) for k in perm]
    V = [((j+1) % 3)*p + k for j in range(3) for k in one]
    T = [((j-1) % 3)*p + k for j, perm in enumerate((one, pi, inverse(pi))) for k in perm]
    families = [T, mul(T, V), mul(T, inverse(R)), mul(mul(T, V), inverse(R))]
    by_family = []
    for phi in families:
        remaining = set()
        for circuit in cycles(phi):
            word = []
            for index in circuit:
                j, k = divmod(index, p)
                if j < 2:
                    v = names[k] if j == 0 else -names[pi[k]]
                    if word and word[-1] == -v:
                        word.pop()
                    else:
                        word.append(v)
            while len(word) > 1 and word[0] == -word[-1]:
                word = word[1:-1]
            if word:
                if word[0] < 0:
                    word = [-v for v in reversed(word)]
                assert all(x > 0 for x in word)
                remaining.add(canonical(word))
        by_family.append(remaining)
    def projected(z):
        return {canonical([names[i] for i in c]) for c in cycles(z)}
    assert by_family[0] == by_family[2] == set()
    assert by_family[1] == projected(pi)
    assert by_family[3] == projected(mul(pi, inverse(r))) | projected(mul(inverse(a), pi))


def check_circuits(a, pi, names, states):
    p = len(a)
    outgoing = {v: [] for v in names}
    for i in range(p):
        outgoing[names[i]].append(i)
    target = lambda i: names[pi[i]]
    # Keep dart IDs: parallel edges can impose different local transitions.
    witnessed = {canonical(c) for r in states for c in cycles(mul(r, pi))}
    def extend(start, current, walk, used):
        for dart in outgoing[current]:
            end = target(dart)
            if end == start:
                assert canonical(walk+(dart,)) in witnessed
            elif end not in used and end >= start:
                extend(start, end, walk+(dart,), used | {end})
    for v in outgoing:
        extend(v, v, (), {v})


def main():
    count = Counter()
    for p in (3, 5, 7, 9):
        a, s = involution(p, 0), involution(p, 1)
        number = {i: j for j, orbit in enumerate(cycles(a), 1) for i in orbit}
        names = [number[i] for i in range(p)]
        states = list(submatchings(a))
        for pi in transporters(a, s):
            check_circuits(a, pi, names, states)
            count['transporters'] += 1
            for r in states:
                check_native(a, s, pi, r, names)
                count['native tables'] += 1
    print(dict(count))


if __name__ == '__main__':
    main()
