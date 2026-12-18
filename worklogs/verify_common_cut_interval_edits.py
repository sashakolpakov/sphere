"""Compare connected one-site edits to whole common-cut interval relocations."""
from itertools import permutations
from random import Random

from verify_complementary_positive_systems import below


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


def run(seed, rng):
    k = len(seed)
    source = [[seed.index(a)] for a in range(k)]
    target = [[a] for a in range(k)]
    moves = remote = added = 0
    while True:
        z, perm = rows(source, target)
        n = len(z)
        at = {part[0]: a for a, part in enumerate(source)}
        options = []
        for a in range(k):
            p = at.get(z[target[a][-1]])
            b = at[z[source[a][-1]]]
            if p is not None and b != p and n + len(source[b]) <= 5*k:
                options.append((a, b, p))
        if not options:
            return moves, remote, added
        a, b, p = rng.choice(options)
        old = arcs(source, target, perm)
        v = source[a][-1]
        new = list(range(n, n + len(source[b])))
        for y in new:
            x, w = z[v], perm[v]
            perm[x], perm[y] = y, perm[x]
            z[w], z[y] = y, z[w]
            v = x
        source[a].extend(source[b])
        source[b] = new
        target[a].extend(new)
        assert (z, perm) == rows(source, target)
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
    print(f"{seeds} noncrossing seeds, {moves} common-cut moves, "
          f"{remote} with different cut and winner labels, {added} one-site edits.")


if __name__ == "__main__":
    verify()
