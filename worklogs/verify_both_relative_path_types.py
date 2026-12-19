"""Test both partial decoders for relative involutions of the cubic extension."""

from collections import Counter
from itertools import product
from random import Random

from verify_relative_involutions import binary_rank, components, compose, inverse, mixed


def pairs(p, sites):
    return [(i, p[i]) for i in sites if i < p[i]]


def masks(a, c, pi):
    """Only the encoder sees entire components. The decoder receives site types."""
    types = [None] * len(a)
    paths = {"h": [], "a": [], "8": []}
    for block in components(a, c):
        if pi[block[0]] == block[0]:
            assert all(pi[x] == x for x in block)
            for x in block:
                types[x] = "fixed"
        elif len(block) == 8:
            paths["8"].append(block)
            for x in block:
                types[x] = "8"
        else:
            assert len(block) == 4
            kind = "h" if any(c[x] == x for x in block) else "a"
            paths[kind].append(block)
            end_test = c if kind == "h" else a
            for x in block:
                types[x] = kind + ("-end" if end_test[x] == x else "-inner")
    return types, paths


class Decoder:
    """Unassigned entries of each partial involution are None."""

    def __init__(self, a, z, types):
        n = len(a)
        self.a, self.z, self.zi, self.types = a, z, inverse(z), types
        self.pi, self.c = [None] * n, [None] * n
        self.known = 0
        for x, kind in enumerate(types):
            if kind == "fixed":
                self.install(self.pi, x, x)
            elif kind == "h-end":
                self.install(self.c, x, x)
            elif kind == "a-inner":
                self.install(self.pi, x, a[x])

    def install(self, table, x, y):
        for u, v in ((x, y), (y, x)):
            if table[u] is None:
                table[u] = v
                self.known += 1
            else:
                assert table[u] == v

    def close(self):
        a, c, pi, z, zi = self.a, self.c, self.pi, self.z, self.zi
        # An identity circuit gives every single missing step by traversing
        # the rest from that step's head. All three letters are involutions.
        words = [(a, pi, a, pi), (c, pi, c, pi), (a, c, a, c, pi)]
        rules = []
        for word in words:
            for i, table in enumerate(word):
                if table is a:
                    continue
                rules.append((table, word[i + 1 :] + word[:i]))
        previous = -1
        while previous != self.known:
            previous = self.known
            for x, kind in enumerate(self.types):
                if pi[z[x]] is not None:
                    self.install(c, x, zi[pi[z[x]]])
                if c[x] is not None:
                    self.install(pi, z[x], z[c[x]])
                if kind == "h-inner":
                    if pi[x] is not None:
                        self.install(c, x, pi[x])
                    if c[x] is not None:
                        self.install(pi, x, c[x])
                for table, steps in rules:
                    if table[x] is not None:
                        continue
                    y = x
                    for step in steps:
                        y = step[y]
                        if y is None:
                            break
                    else:
                        self.install(table, x, y)


def decode(a, z, pi, c, types, paths, stats, both_halves):
    decoder = Decoder(a, z, types)
    for block in paths["8"]:
        x = block[0]
        decoder.install(decoder.pi, x, pi[x])
        if both_halves:
            first_half = {x, pi[x], a[x], pi[a[x]]}
            assert len(first_half) == 4
            y = next(i for i in block if i not in first_half)
            decoder.install(decoder.pi, y, pi[y])
    decoder.close()

    # Select all additional edges from the same snapshot of the closure.
    extra_paths, extra_eights = [], []
    for block in paths["a"]:
        outer = [x for x in block if a[x] == x]
        if all(decoder.c[x] is None and decoder.pi[x] is None for x in outer):
            extra_paths.append((outer[0], c[outer[0]]))
    for block in paths["8"]:
        missing = sum(decoder.pi[x] is None for x in block)
        assert missing in (0, 4)
        if missing:
            known_edges = sum(decoder.c[x] is not None for x in block) // 2
            assert known_edges in (0, 2)
            if known_edges == 0:
                x = block[0]
                extra_eights.append((x, c[x]))
            else:
                stats["partial eight"] += 1

    h, a_count, t = (len(paths[key]) for key in ("h", "a", "8"))
    b, e = len(extra_paths), len(extra_eights)
    assert b <= a_count and b + 2 * e <= h
    assert len(a) >= 4 * a_count + 6 * h + 8 * t
    if both_halves:
        assert e == 0 and b <= min(a_count, h)
        stats["first extra paths"] += b
    else:
        assert t + b + e <= t + (a_count + h) // 2 <= len(a) // 8
        stats["direct extra paths"] += b
        stats["direct extra eights"] += e
    for x, y in extra_paths + extra_eights:
        decoder.install(decoder.c, x, y)
    decoder.close()
    return decoder


def verify(a, z, pi, stats):
    n = len(a)
    c = compose(inverse(z), pi, z)
    assert inverse(a) == a and inverse(pi) == pi
    assert compose(a, c, a, c) == pi
    q = compose(z, a)
    k = compose(q, pi)
    y = compose(q, q, inverse(z), inverse(q))
    assert inverse(y) == y and compose(y, k, z) == compose(k, k)
    full_rank = binary_rank(k, z) == n
    stats["full rank" if full_rank else "rank deficient"] += 1
    if full_rank and binary_rank(q, z) < n:
        stats["only K full rank"] += 1
    types, paths = masks(a, c, pi)
    for both_halves in (True, False):
        decoder = decode(a, z, pi, c, types, paths, stats, both_halves)
        assert all(v is None or v == pi[i] for i, v in enumerate(decoder.pi))
        assert all(v is None or v == c[i] for i, v in enumerate(decoder.c))
        u = [int(x is None) for x in decoder.pi]
        v = [u[j] for j in z]
        assert v == [int(x is None) for x in decoder.c]
        assert all(u[i] == (v[i] ^ v[a[pi[i]]]) for i in range(n))
        if full_rank:
            assert decoder.pi == pi and decoder.c == c
        elif any(u):
            stats["nonzero character"] += 1


def prescribed_orbits(rng, h, a_paths, t, send_eight_to_h=False):
    """Build the dihedral orbits first, then choose Z carrying C to pi."""
    a, c = [], []

    def add(local_a, local_c):
        base = len(a)
        a.extend(base + i for i in local_a)
        c.extend(base + i for i in local_c)

    for _ in range(h):
        add([1, 0, 3, 2], [0, 2, 1, 3])
    for _ in range(a_paths):
        add([0, 2, 1, 3], [1, 0, 3, 2])
    for _ in range(t):
        add([1, 0, 3, 2, 5, 4, 7, 6], [7, 2, 1, 4, 3, 6, 5, 0])
    # Each h path needs one further C pair on the pi-fixed set.
    deficit = h
    while deficit:
        if deficit >= 2 and rng.randrange(2):
            add([1, 0, 3, 2], [2, 3, 0, 1])
            deficit -= 2
        else:
            add(rng.choice(([0, 1], [1, 0])), [1, 0])
            deficit -= 1
    pi = compose(a, c, a, c)
    sites = range(len(a))
    sources, targets = pairs(c, sites), pairs(pi, sites)
    z = [None] * len(a)

    def send(source, target):
        x, y = source
        u, v = target
        z[x], z[y] = (u, v) if rng.randrange(2) else (v, u)

    if send_eight_to_h:
        assert h >= 2 and t
        start = 4 * (h + a_paths)
        for source, target in zip(pairs(c, range(start, start + 8)), targets[:4]):
            assert target[0] < 4 * h
            send(source, target)
            sources.remove(source)
            targets.remove(target)
    rng.shuffle(targets)
    for source, target in zip(sources, targets, strict=True):
        send(source, target)
    fixed = [x for x in sites if pi[x] == x]
    rng.shuffle(fixed)
    for i in sites:
        if c[i] == i:
            z[i] = fixed.pop()
    assert compose(inverse(z), pi, z) == c
    return a, z, pi


def main():
    stats = Counter()
    # Transitive plane instances with native group checks in the original verifier.
    for m in range(1, 5):
        for bits in product((0, 1), repeat=m):
            q, _, z, k = mixed(bits)
            verify(compose(inverse(z), q), list(z), compose(inverse(q), k), stats)
    verify(
        [1, 0, 3, 2, 5, 4, 7, 6],
        [2, 4, 0, 7, 3, 5, 1, 6],
        [4, 5, 6, 7, 0, 1, 2, 3],
        stats,
    )
    # The closure and character identity require no Euler or transitivity test.
    rng = Random(580031)
    for h, a_paths, t in [
        (1, 0, 0),
        (0, 3, 0),
        (2, 3, 0),
        (0, 0, 3),
        (1, 2, 2),
        (2, 1, 3),
        (4, 5, 4),
    ]:
        for i in range(48):
            force = h >= 2 and t and i % 2 == 0
            verify(*prescribed_orbits(rng, h, a_paths, t, force), stats)
    for key in (
        "first extra paths",
        "direct extra paths",
        "direct extra eights",
        "partial eight",
        "only K full rank",
        "nonzero character",
    ):
        assert stats[key] > 0, key
    print("Both partial decoders verified.", dict(stats))


if __name__ == "__main__":
    main()
