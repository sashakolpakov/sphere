"""Check quarter-turn edge registrations and the elimination to cyclic triples."""

from random import Random

from verify_quartic_rail_equation import inv, matching, quartic
from verify_quartet_return_trees import noncrossing
from verify_rail_tree_quotient import pairs


def compose(p, q):
    return [p[i] for i in q]


def cycles(p):
    seen = set()
    out = []
    for start in range(len(p)):
        if start in seen:
            continue
        orbit = []
        i = start
        while i not in seen:
            seen.add(i)
            orbit.append(i)
            i = p[i]
        out.append(orbit)
    return out


def binary_rank(rows):
    pivots = {}
    for row in rows:
        mask = 0
        for generator in row:
            mask ^= 1 << generator
        while mask:
            bit = mask.bit_length()
            if bit not in pivots:
                pivots[bit] = mask
                break
            mask ^= pivots[bit]
    return len(pivots)


def free_inverse(word):
    return [-x for x in reversed(word)]


def reduce_word(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def local_words(length, sources, step):
    """Evaluate the free local substitutions before joining any edge."""
    v = [(i + step) % length for i in range(length)]
    vinv = inv(v)
    actual = []
    predicted = []
    for e in range(3):
        if length == 15:
            actual.append([e + 1])
            predicted.append(free_inverse([(e - 1) % 3 + 1, (e + 1) % 3 + 1, e + 1]))
        else:
            actual.append(free_inverse([(e + 1) % 3 + 1, (e - 1) % 3 + 1, e + 1]))
            predicted.append([e + 1])
    values = [None] * length
    for e, source in enumerate(sources):
        i = v[source]
        gap = []
        while True:
            gap.append(i)
            if i in sources:
                break
            i = v[i]
        if length == 15:
            block = [actual[e], predicted[(e + 1) % 3], actual[(e + 1) % 3], actual[(e - 1) % 3]]
        else:
            block = [actual[e], [e + 1], [(e - 1) % 3 + 1], predicted[(e + 1) % 3]]
        for i, site in enumerate(gap):
            values[site] = block[i % 4]
    for i in range(length):
        prediction = free_inverse(reduce_word(values[i] + values[vinv[i]] + values[vinv[vinv[i]]]))
        if i in sources:
            e = sources.index(i)
            assert values[v[i]] == actual[e] and prediction == predicted[e]
        else:
            assert prediction == values[v[i]]


def check(positive_cycles, negative_cycles, subdivide):
    positives = [c.copy() for c in positive_cycles]
    negatives = [c.copy() for c in negative_cycles]
    edge_count = 3 * len(positives)
    if subdivide:
        old_negative = next(c for c in negatives if 0 in c)
        old_negative[old_negative.index(0)] = edge_count + 1
        positives.append([edge_count, edge_count + 1])
        negatives.append([0, edge_count])

    w = []
    v = []
    positive_ports = {}
    negative_ports = {}
    origin = None
    for length, step, sources, banks, marks in (
        (15, 4, [0, 5, 10], positives, positive_ports),
        (17, -4, [4, 10, 16], negatives, negative_ports),
    ):
        for edges in banks:
            offset = len(w)
            w.extend(offset + (i + 1) % length for i in range(length))
            v.extend(offset + (i + step) % length for i in range(length))
            marks.update((edge, offset + site) for edge, site in zip(edges, sources))
            if length == 15 and len(edges) == 2:
                origin = offset + 14
    n = len(w)
    alpha = list(range(n))
    for e, i in positive_ports.items():
        j = negative_ports[e]
        alpha[i], alpha[j] = j, i
    p = inv(v)
    delta = compose(v, compose(alpha, p))
    r = compose(delta, w)
    assert len(cycles(r)) == len(cycles(compose(r, compose(p, p)))) == 1
    origin = origin if subdivide else 0
    order = [origin]
    while len(order) != n:
        order.append(r[order[-1]])
    names = inv(order)
    pnum = [names[p[i]] for i in order]
    bnum = [names[alpha[i]] for i in order]
    assert [pnum[(pnum[pnum[pnum[i]]] + 1) % n] for i in range(n)] == bnum
    closed = matching(bnum)
    assert noncrossing(closed, list(range(2 * n + 1)))
    if subdivide:
        pos = 2 * pnum[0] + 1
        left = closed[pos]
        assert left < pos and not any(i < left < pos < j for i, j in pairs(closed))
        quartic(pnum, list(range(n)))
    else:
        rows = [[v[alpha[i]], i, p[i], p[p[i]]] for i in range(n)]
        assert n - binary_rank(rows) == len(positives) + 2


def sample(k, rng):
    q = 3 * k
    p = [i // 3 * 3 + (i + 1) % 3 for i in range(q)]
    while True:
        s = rng.sample(range(q), q)
        m = compose(s, compose(p, inv(s)))
        if len(cycles(compose(m, p))) == 1:
            return cycles(p), cycles(m)


if __name__ == "__main__":
    local_words(15, [0, 5, 10], 4)
    local_words(17, [4, 10, 16], -4)
    rng = Random(12632)
    for k in (1, 3, 5, 7):
        positive, negative = sample(k, rng)
        for subdivide in (False, True):
            check(positive, negative, subdivide)
    print("Local free words, four trivalent groups, and four exposed registrations verified")
