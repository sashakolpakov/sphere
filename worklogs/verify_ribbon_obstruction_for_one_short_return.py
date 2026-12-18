"""Compare the signed ribbon obstruction with the uncontracted native return matrix."""

from itertools import permutations
from random import Random


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return tuple(result)


def compose(p, q):
    return tuple(p[i] for i in q)


def orbits(points, *perms):
    unused = set(points)
    groups = []
    while unused:
        pending = [unused.pop()]
        component = []
        while pending:
            i = pending.pop()
            component.append(i)
            for p in perms:
                j = p[i]
                if j in unused:
                    unused.remove(j)
                    pending.append(j)
        groups.append(component)
    return groups


def capped_genus(a, w):
    n = len(a)
    fixed = [i for i in range(n) if a[i] == i]
    across = list(a) + fixed
    for j, i in enumerate(fixed, n):
        across[i] = j
    rotation = list(w) + list(range(n, len(across)))
    double_turn = compose(inverse(rotation), compose(across, compose(rotation, across)))
    twice_faces = len(orbits(range(len(across)), double_turn))
    assert twice_faces % 2 == 0
    components = len(orbits(range(n), a, w))
    vertices = len(orbits(range(n), w)) + len(fixed)
    return 2 * components - vertices + len(across) // 2 - twice_faces // 2


def native_betti(a, t):
    n = len(a)
    inverse_t = inverse(t)
    pivots = {}
    for word in ((1,), (2, 1, -2, 1, 2)):
        unused = set(range(n))
        while unused:
            i = start = min(unused)
            mask = 0
            while True:
                unused.remove(i)
                for symbol in word:
                    p = a if abs(symbol) == 1 else t
                    if symbol < 0:
                        i = inverse_t[i]
                    mask ^= 1 << ((abs(symbol) - 1) * n + i)
                    if symbol > 0:
                        i = p[i]
                if i == start:
                    break
            while mask and mask.bit_length() in pivots:
                mask ^= pivots[mask.bit_length()]
            if mask:
                pivots[mask.bit_length()] = mask
    return n + 1 - len(pivots)


def obstruction(a, t):
    n = len(a)
    w = compose(t, compose(a, compose(inverse(t), compose(a, t))))
    e = compose(inverse(w), compose(a, w))
    d = compose(inverse(t), compose(a, t))
    u_nodes = orbits(range(n), a, w)
    j_nodes = orbits(range(n), a, e)
    v_nodes = orbits(range(n), a, d)
    bound = 1 + len(j_nodes) - len(v_nodes) - len(u_nodes)
    for block in u_nodes:
        number = {point: i for i, point in enumerate(block)}
        plain = tuple(number[a[i]] if a[a[i]] == i else number[i] for i in block)
        turns = tuple(number[w[i]] for i in block)
        excess = 0
        for part in j_nodes:
            if part[0] not in number:
                continue
            if any(a[a[i]] != i or e[e[i]] != i for i in part):
                excess += len(part) + 1 - len(orbits(part, a)) - len(orbits(part, e))
        bound += max(0, capped_genus(plain, turns) - excess)
    return bound


def check(a, t):
    if len(orbits(range(len(a)), a, t)) != 1:
        return False
    b = native_betti(a, t)
    lower = obstruction(a, t)
    if not 0 <= lower <= b:
        raise AssertionError((a, t, lower, b))
    return True


if __name__ == "__main__":
    checked = 0
    for k in range(1, 5):
        for t in permutations(range(k)):
            for a in permutations(range(k)):
                checked += check(a, t)
    rng = Random(701)
    for k in (8, 17, 32):
        for trial in range(150):
            p = rng.sample(range(k), k)
            a = list(range(k))
            for i in range(0, k - 1, 2):
                if rng.randrange(4):
                    a[p[i]], a[p[i + 1]] = p[i + 1], p[i]
            if trial % 2:
                a[p[0]], a[p[2]] = a[p[2]], a[p[0]]
            t = tuple(rng.sample(range(k), k))
            checked += check(a, t)
    print("Verified the homology inequality on", checked, "transitive pairs.")
