"""Verify the independent central phases in the six-sheet star."""

from itertools import permutations, product

from verify_prime_power_return_trees import rooted_code


def compose(first, second):
    return tuple(first[x] for x in second)


def inverse(perm):
    result = [0] * len(perm)
    for i, j in enumerate(perm):
        result[j] = i
    return tuple(result)


def lifts(base, sign, s):
    for phases in product(range(s), repeat=len(base)):
        yield tuple(s * base[i] + (sign * j + phases[i]) % s
                    for i in range(len(base)) for j in range(s))


def compare(s):
    blocks = list(permutations(range(3)))
    r = tuple(blocks.index(compose((1, 0, 2), g)) for g in blocks)
    y = tuple(blocks.index(compose((1, 2, 0), g)) for g in blocks)
    identity = tuple(range(len(blocks) * s))
    z = tuple(i * s + (j + 1) % s for i in range(len(blocks)) for j in range(s))
    xs = [p for p in lifts(r, 1, s) if compose(p, p) == z]
    ys = [p for p in lifts(y, 1, s) if compose(p, compose(p, p)) == z]
    aa = [p for p in lifts(r, -1, s) if compose(p, p) == identity]

    codes = set()
    for a in aa:
        for x in xs:
            w = compose(x, a)
            if compose(w, w) != identity:
                continue
            for rotation in ys:
                if compose(compose(a, rotation), a) != inverse(rotation):
                    continue
                t = compose(compose(inverse(rotation), x), a)
                native = compose(compose(compose(compose(t, a), inverse(t)), a), t)
                assert native == w
                code = rooted_code((t, a))
                assert code is not None
                codes.add(code)
    assert len(codes) == s ** 3
    return len(codes)


if __name__ == "__main__":
    for s in (1, 2, 3):
        print("central index", s, "rooted lifts", compare(s))
