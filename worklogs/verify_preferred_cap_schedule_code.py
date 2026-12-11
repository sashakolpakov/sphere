"""Encode and reconstruct balanced one-use schedules from their preferred cap tails."""

from collections import defaultdict
from itertools import chain, groupby, pairwise, product

from single_ancestral_cut_family import generate_balanced
from verify_dynamic_portal_packets import inverse, multiply


def right_levels(superleaf, d):
    return [h for h in range(1, d + 1) if superleaf & (1 << (h - 1))]


def exterior(leaf, h, d, groups):
    levels = right_levels(leaf // (d * groups), d)
    return not levels or h <= levels[0] or h > levels[-1]


def fixed(value, bound):
    width = (bound - 1).bit_length()
    assert 0 <= value < bound
    return [(value >> b) & 1 for b in range(width)]


def read_fixed(stream, bound):
    value = sum(next(stream) << b for b in range((bound - 1).bit_length()))
    assert value < bound
    return value


def encode(d, groups, ratings):
    data = {}
    history = defaultdict(dict)

    def observe(lo, h, side, packets, *_):
        if not side:
            return
        for i, packet in enumerate(packets):
            cap = ("C", lo, h, i)
            frame = [cap, *packet]
            data[cap] = frame
            for x in frame:
                history[x][h] = cap

    generate_balanced(d, groups, choices=ratings, packet_observer=observe)
    free = {}
    known = set()
    stream = []
    weight = 0
    for leaf, h in enumerate(ratings):
        if exterior(leaf, h, d, groups):
            free[leaf // d, h] = leaf % d
            known.add(leaf)
    for key in sorted(free):
        stream.extend(fixed(free[key], d))
    for cap, frame in data.items():
        _, lo, h, _ = cap
        receiving = [j for j in right_levels(lo, d) if j > h]
        if not receiving:
            continue
        k = receiving[0]
        successors = [history[x][k] for x in frame]
        assert all(c[1:3] == successors[0][1:3] for c in successors)
        assert successors == sorted(successors)
        sizes = [len(list(items)) for _, items in groupby(successors)]
        best = sizes.index(max(sizes))
        a, b = sum(sizes[:best]), sum(sizes[best + 1 :])
        weight += a + b
        positions = [*range(1, a + 1), *range(len(frame) - b, len(frame))]
        chosen = []
        for gap, (x, y) in enumerate(pairwise(frame), 1):
            if (
                x[0] == "D"
                and x[2] == 1
                and y == ("D", x[1], 2)
                and h < ratings[x[1]] <= k
            ):
                assert gap in positions and successors[gap - 1] != successors[gap]
                chosen.append((gap, ratings[x[1]] - h - 1))
                assert x[1] not in known
                known.add(x[1])
        stream.extend([1] * a + [0] + [1] * b + [0])
        chosen = dict(chosen)
        for gap in positions:
            stream.append(int(gap in chosen))
            if gap in chosen:
                stream.extend(fixed(chosen[gap], k - h))
    assert known == set(range(len(ratings)))
    return stream, weight


def decode(d, groups, bits):
    stream = iter(bits)
    assigned = {}
    width = groups * d
    for group in range(groups * (1 << d)):
        for level in range(1, d + 1):
            if exterior(group * d, level, d, groups):
                assigned[group * d + read_fixed(stream, d)] = level

    def read_unary():
        total = 0
        while next(stream):
            total += 1
        return total

    def build(lo, h):
        if not h:
            word = [
                ("D", leaf, part)
                for leaf in range(lo * width, (lo + 1) * width)
                for part in range(4)
            ]
            return word, word

        def partition(child):
            ranks, events = child
            idx = {x: i for i, x in enumerate(ranks)}
            packs = [[]]
            for i, x in enumerate(events):
                packs[-1].append(x)
                forced = x[0] == "D" and x[2] == 1 and assigned.get(x[1]) == h
                if i + 1 < len(events) and (forced or idx[x] > idx[events[i + 1]]):
                    packs.append([])
            return ranks, packs

        lr, left = partition(build(lo, h - 1))
        rr, right = partition(build(lo + (1 << (h - 1)), h - 1))
        caps, events = [], []
        for i, (lp, rp) in enumerate(zip(left, right, strict=True)):
            cap = ("C", lo, h, i)
            caps.append(cap)
            frame = [cap, *rp]
            events.extend([*lp, *frame])
            receiving = [j for j in right_levels(lo, d) if j > h]
            if receiving:
                a, b = read_unary(), read_unary()
                for gap in [*range(1, a + 1), *range(len(frame) - b, len(frame))]:
                    if next(stream):
                        _, leaf, part = frame[gap - 1]
                        assert (
                            part == 1
                            and frame[gap] == ("D", leaf, 2)
                            and leaf not in assigned
                        )
                        assigned[leaf] = h + 1 + read_fixed(stream, receiving[0] - h)
        return lr + caps + rr, events

    build(0, d)
    assert next(stream, None) is None
    return [assigned[i] for i in range(width * (1 << d))]


def check(d, a, ratings):
    bits, cost = encode(d, a, ratings)
    assert decode(d, a, bits) == ratings
    assert len(bits) <= 10 * len(ratings) + 2 * cost


def check_caterpillar(assigned):
    n, d = len(assigned), max(assigned)
    batches = [
        [s for s, label in enumerate(assigned, 1) if label == t]
        for t in range(1, d + 1)
    ]
    assert min(map(len, batches)) > 0
    next_name = 2 * n + 1
    coords = []
    for batch in batches:
        q = len(batch) + 1
        caps = list(range(next_name, next_name + q))
        right = list(range(next_name + q, next_name + 2 * q))
        coords.append((caps, right))
        next_name += 2 * q
    original = {x: (x,) for x in range(2 * n + 1)}
    original[0] = ()
    for t, batch in enumerate(batches):
        for s in batch:
            factors = []
            for i in range(t):
                preceding = [j for j, x in enumerate(batches[i]) if x < s]
                if preceding:
                    j = preceding[-1]
                    factors.append(
                        (coords[i][1][j], coords[i][0][j], -(2 * batches[i][j] - 1))
                    )
            correction = multiply(*reversed(factors))
            original[2 * s - 1] = multiply(inverse(correction), (2 * s - 1,))
            assert len(original[2 * s - 1]) == 1 + 3 * len(factors)
    word = [
        (x, multiply(inverse(original[x - 1]), original[x]))
        for x in range(1, 2 * n + 1)
    ]
    for batch, (caps, right) in zip(batches, coords, strict=True):
        sites = {2 * s - 1 for s in batch}
        runs = [[]]
        prefix = ()
        seen = []
        for x, w in word:
            runs[-1].append((x, w))
            prefix = multiply(prefix, w)
            if x in sites:
                assert prefix == (x,)
                seen.append(x)
                runs.append([])
        assert seen == sorted(sites)
        word = []
        for i, run in enumerate(runs):
            c, r = caps[i], right[i]
            whole = multiply(*(w for _, w in run))
            assert len(whole) <= 3
            prior = (-caps[i - 1],) if i else ()
            stream = multiply((-right[i - 1],) if i else (), (r,))
            word.extend(run)
            word.append((c, multiply(inverse(whole), prior, (c,))))
            word.append((r, multiply((-c,), stream, (c,))))
        assert multiply(*(w for _, w in word)) == (right[-1], caps[-1])
    labels = [x for x, _ in word]
    inverse_batches = {c: i for i, (caps, _) in enumerate(coords, 1) for c in caps}
    assert [
        inverse_batches[labels[labels.index(2 * s - 1) + 1]] for s in range(1, n + 1)
    ] == list(assigned)


def main():
    from random import Random

    cases = 0
    for parts in product(((1, 2), (2, 1)), repeat=4):
        check(2, 1, list(chain.from_iterable(parts)))
        cases += 1
    for d in range(1, 8):
        for a in (1, 2, 3):
            rng = Random(d * 13 + a)
            ratings = []
            for _ in range(a * (1 << d)):
                perm = list(range(1, d + 1))
                rng.shuffle(perm)
                ratings.extend(perm)
            check(d, a, ratings)
            cases += 1
    caterpillars = 0
    for assigned in product(range(1, 4), repeat=6):
        if all(assigned.count(i) == 2 for i in range(1, 4)):
            check_caterpillar(assigned)
            caterpillars += 1
    print(
        f"Decoded {cases} complete balanced hierarchies and verified {caterpillars} triangular caterpillar preparations."
    )


if __name__ == "__main__":
    main()
