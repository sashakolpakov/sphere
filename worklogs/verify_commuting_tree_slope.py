"""Check the commuting-tree slope from actual turns and labels in S3."""

from itertools import permutations, product

U, RHO, SIGMA = 1, 2, 3
BASE = ((U,), (-U, -SIGMA, -U, RHO), (RHO, SIGMA, -RHO, -SIGMA))


def compose(a, b):
    return tuple(a[j] for j in b)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def cycles(p):
    todo = set(range(len(p)))
    while todo:
        word = []
        x = min(todo)
        while x in todo:
            todo.remove(x)
            word.append(x)
            x = p[x]
        assert x == word[0]
        yield word


def count(p):
    return len(list(cycles(p)))


def maps(u, k):
    n = len(u)
    rho = tuple((i + k) % n for i in range(n))
    sigma = tuple((i + k + 1) % n for i in range(n))
    tau = compose(rho, inverse(u))
    f = compose(tau, inverse(sigma))
    delta = compose(f, inverse(u))
    assert count(f) == 1 and count(delta) + count(u) == n + 1
    assert compose(u, compose(inverse(tau), compose(delta, tau))) == compose(
        inverse(compose(tau, tau)), compose(f, compose(tau, tau))
    )
    return rho, sigma, tau, delta


def level_word(k):
    level = 0
    steps = []
    for _ in range(2 * k + 1):
        step = RHO if level <= k else -SIGMA
        steps.append((step, level))
        level += k if step == RHO else -k - 1
    assert level == 0
    assert sorted(z for _, z in steps) == list(range(2 * k + 1))
    return steps


def check_turns(u, k):
    n = len(u)
    rho, sigma, _, delta = maps(u, k)
    action = {U: u, RHO: rho, SIGMA: sigma}
    action.update({-j: inverse(p) for j, p in list(action.items())})
    levels = level_word(k)
    mate = {}
    ends = {}

    def walk(site, steps):
        path = []
        start = site
        for index, (letter, role) in enumerate(steps):
            dest = action[letter][site]
            occurrence = len(mate) // 2 + len(path)
            for j, (vertex, end) in enumerate(((site, -letter), (dest, letter))):
                slot = occurrence, j
                key = vertex, end
                direction = -1 if (end > 0) == (abs(end) == U) else 1
                if role is not None:
                    insertion = (2 * role * direction, 0)
                else:
                    # Both ends use the gap between roles 1 and 2.
                    value = levels[(index + j) % len(levels)][1]
                    insertion = (3 * direction, value if j else -value)
                ends.setdefault(key, []).append((insertion, slot))
            path.append(occurrence)
            site = dest
        assert site == start
        for i, t in enumerate(path):
            a = (path[i - 1], 1)
            b = (t, 0)
            mate[a] = b
            mate[b] = a

    roles = [0] * 4
    for word, permutation in zip(BASE, (u, delta, tuple(range(n))), strict=True):
        decorated = []
        for letter in word:
            decorated.append((letter, roles[abs(letter)]))
            roles[abs(letter)] += 1
        for cycle in cycles(permutation):
            walk(cycle[0], decorated * len(cycle))
    assert roles == [0, 3, 3, 3]
    walk(0, [(x, None) for x, _ in levels])
    assert len(mate) == 2 * (9 * n + 2 * k + 1)
    rotation = {}
    by_site = [set() for _ in range(n)]
    ordered = {}
    for (i, end), slots in ends.items():
        order = [s for _, s in sorted(slots)]
        ordered[i, end] = [s[0] for s in order]
        by_site[i].update(order)
        rotation.update(zip(order, order[1:] + order[:1], strict=True))

    for letter in (U, RHO, SIGMA):
        for i in range(n):
            assert ordered[i, -letter] == ordered[action[letter][i], letter][::-1]
    for slots in by_site:
        found = set()
        pending = [next(iter(slots))]
        while pending:
            s = pending.pop()
            if s not in found:
                found.add(s)
                pending.extend((rotation[s], mate[s]))
        assert found == slots
        remainder = set(slots)
        faces = 0
        while remainder:
            s = next(iter(remainder))
            faces += 1
            while s in remainder:
                remainder.remove(s)
                s = rotation[mate[s]]
        assert 6 - len(slots) // 2 + faces == 2


S3 = tuple(permutations(range(3)))
ONE = S3[0]


def word(factors):
    x = ONE
    for a in factors:
        x = compose(x, a)
    return x


def check_labels(u, k):
    n = len(u)
    rho, sigma, tau, delta = maps(u, k)
    image = set()
    for d in product(S3, repeat=n):
        a = tuple(d[u[i]] for i in range(n))
        w = tuple(compose(d[i], d[tau[i]]) for i in range(n))
        comm = all(
            compose(a[i], d[rho[i]]) == compose(d[i], a[sigma[i]]) for i in range(n)
        )
        tree = all(d[i] == d[delta[i]] and w[i] == w[u[i]] for i in range(n))
        assert comm == tree
        if not comm:
            continue

        def evaluate(start, steps, a=a, d=d):
            i = start
            value = ONE
            for t in steps:
                if t == RHO:
                    value = compose(value, a[i])
                    i = rho[i]
                else:
                    i = (i - k - 1) % n
                    value = compose(value, inverse(d[i]))
            assert i == start
            return value

        pin = evaluate(0, [t for t, _ in level_word(k)])
        assert pin == evaluate(0, [RHO, -SIGMA] * k + [RHO])
        if pin != ONE:
            continue
        z = tuple(compose(inverse(a[i]), d[i]) for i in inverse(rho))
        assert z not in image
        image.add(z)
    result = set()
    for z in product(S3, repeat=n):

        def window(i, j, z=z):
            return word(z[(i + h) % n] for h in range(j))

        via_u = all(window(i, k) == window(u[i], k + 1) for i in range(n))
        assert via_u == all(
            window(i, k) == window(delta[u[i]], k + 1) for i in range(n)
        )
        if via_u:
            result.add(z)
    assert image == result
    return len(image)


def main():
    total = 0
    for n in range(1, 11):
        for k in range(2 * n + 2):
            check_turns(tuple(range(n)), k)
            total += 1
    examples = (
        ((1, 2, 0), 1),
        ((1, 2, 0), 2),
        ((0, 2, 3, 1), 3),
        ((1, 3, 0, 4, 2), 2),
        ((0, 1, 4, 5, 2, 3), 1),
        ((1, 2, 0, 4, 5, 3), 3),
    )
    answers = []
    for u, k in examples:
        check_turns(u, k)
        answers.append(check_labels(u, k))
    print("Plane rotations and opposite end orders checked", total + len(examples))
    print("Agreed counts of S3 solutions", answers)


if __name__ == "__main__":
    main()
