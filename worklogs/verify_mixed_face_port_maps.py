"""Compare port conjugations to the physical four-dart-per-port rotations."""

from itertools import permutations
from random import Random

from verify_incidence_path_splices import cycles


def compose(*maps):
    result = list(range(len(maps[0])))
    for perm in reversed(maps):
        result = [perm[j] for j in result]
    return tuple(result)


def inverse(p):
    out = list(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def orbit(*maps):
    seen = {0}
    todo = [0]
    while todo:
        i = todo.pop()
        for p in maps:
            if p[i] not in seen:
                todo.append(p[i])
                seen.add(p[i])
    return len(seen)


def check(sigma, p, q, h):
    n = len(sigma)
    blue = compose(h, sigma, inverse(h))
    g = compose(sigma, inverse(h))
    assert compose(h, g) == blue
    charts = []
    for order, face in ((sigma, p), (blue, q)):
        r = tuple(range(n, 2*n)) + inverse(order)
        a = tuple(n+i for i in inverse(face)) + face
        f = compose(a, r)
        assert f[:n] == face
        assert tuple(v-n for v in f[n:]) == inverse(compose(order, face))
        assert orbit(a, r) == 2*n
        euler = len(cycles(r)) - n + len(cycles(f))
        assert euler == len(cycles(order)) - n + len(cycles(face)) + len(cycles(compose(order, face)))
        charts.append((a, r))
    a = charts[0][0] + tuple(2*n+i for i in charts[1][0])
    r = list(charts[0][1]) + [2*n+i for i in charts[1][1]]
    for i in range(n):
        r[i] = 3*n + h[i]
        r[2*n+i] = n + g[i]
    full = compose(a, r)
    assert len(cycles(r)) == len(cycles(sigma))
    m = compose(sigma, inverse(h), q, h, p)
    assert compose(full, full)[:n] == compose(p, m, inverse(p))


def main():
    rng = Random(997)
    total = 0
    for n in range(1, 8):
        stock = list(permutations(range(n)))
        for _ in range(260):
            sigma, p, q, h = (rng.choice(stock) for _ in range(4))
            blue = compose(h, sigma, inverse(h))
            if orbit(sigma, p) != n or orbit(blue, q) != n:
                continue
            check(sigma, p, q, h)
            total += 1
    print(total, "pairs checked against mixed rotations")


if __name__ == "__main__":
    main()
