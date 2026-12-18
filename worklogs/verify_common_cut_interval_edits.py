"""Compare connected one-site edits to whole common-cut interval relocations."""
from itertools import permutations
from random import Random

from verify_complementary_positive_systems import below
from verify_tree_shore_positive_cycles import cycles


def rows(source, target):
    circle = sum(target, [])
    successor = dict(zip(circle, circle[1:] + circle[:1]))
    exchange = {x: y for a, b in zip(source, target) for x, y in zip(a, b)}
    return successor, exchange


def arcs(source, target, exchange):
    starts = {part[0]: a for a, part in enumerate(target)}
    names = {x: a for a, part in enumerate(source) for x in part}
    result = []
    for part in target:
        word = []
        x = part[0]
        while True:
            word.append(names[x])
            x = exchange[x]
            if x in starts:
                result.append((starts[x], word))
                break
    return result


def retained_set(target, perm):
    retained = set()
    for part in target:
        x = part[0]
        while x not in retained:
            retained.add(x)
            x = perm[x]
    return retained


def run(seed, rng, dormant=False):
    k = len(seed)
    width = [1]*k
    if dormant:
        for orbit in cycles(seed):
            for i in orbit:
                width[i] = 1 + max(orbit) % 3
    target = [list(range(sum(width[:a]), sum(width[:a+1]))) for a in range(k)]
    source = [target[seed.index(a)].copy() for a in range(k)]
    moves = remote = added = 0
    while True:
        z, perm = rows(source, target)
        n = len(z)
        at = {part[0]: a for a, part in enumerate(source)}
        options = []
        for a in range(k):
            p = at.get(z[target[a][-1]])
            b = at[z[source[a][-1]]]
            if p is not None and b != p and n + len(source[b]) <= 5*sum(width):
                options.append((a, b, p))
        if not options:
            return moves, remote, added
        a, b, p = rng.choice(options)
        old = arcs(source, target, perm)
        kept = retained_set(target, perm)
        short_source = [[i for i in s if i in kept] for s in source]
        short_target = [[i for i in s if i in kept] for s in target]
        v = source[a][-1]
        new = list(range(n, n + len(source[b])))
        short_new = [new[i] for i, x in enumerate(source[b]) if x in kept]
        short_source[a].extend(short_source[b])
        short_source[b] = short_new
        short_target[a].extend(short_new)
        for y in new:
            x, w = z[v], perm[v]
            perm[x], perm[y] = y, perm[x]
            z[w], z[y] = y, z[w]
            v = x
        source[a].extend(source[b])
        source[b] = new
        target[a].extend(new)
        assert (z, perm) == rows(source, target)
        new_kept = retained_set(target, perm)
        assert new_kept == kept.union(short_new)
        assert short_source == [[i for i in s if i in new_kept] for s in source]
        assert short_target == [[i for i in s if i in new_kept] for s in target]
        expected = [(r, [v for x in word for v in ([a, b] if x == b else [x])])
                    for r, word in old]
        assert arcs(source, target, perm) == expected
        moves += 1
        remote += a != p
        added += len(new)


def verify():
    rng = Random(33079)
    seeds = moves = remote = added = 0
    for k in range(2, 8):
        back = tuple((i-1) % k for i in range(k))
        for seed in permutations(range(k)):
            if below(back, seed):
                total, far, new = run(seed, rng)
                seeds += 1
                moves += total
                remote += far
                added += new
    assert remote and added > moves
    dormant = sum(run((2, 1, 0, 4, 3), rng, dormant=True)[0] for _ in range(30))
    assert dormant
    print(f"{seeds} noncrossing seeds, {moves} common-cut moves, "
          f"{remote} with different cut and winner labels, {added} one-site edits. "
          f"Also checked compression through {dormant} moves from padded seeds.")


if __name__ == "__main__":
    verify()
