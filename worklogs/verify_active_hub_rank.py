"""Compare the active-hub compression with original Schreier rows on trees."""

from random import Random

from verify_folded_double_star_packets import count, mul, parts, restrict
from verify_one_sided_schreier_hub_compression import rank_quotient
from verify_two_step_matching_rotation import cycles, inverse


def random_tree(n, rng):
    black, white = [[0]], [[0]]
    for x in range(1, n):
        existing, fresh = (black, white) if rng.randrange(2) else (white, black)
        orbit = rng.choice(existing)
        orbit.insert(rng.randrange(len(orbit) + 1), x)
        fresh.append([x])

    def rotation(orbits):
        p = list(range(n))
        for rot in orbits:
            for x, y in zip(rot, rot[1:] + rot[:1]):
                p[x] = y
        return tuple(p)

    return rotation(black), rotation(white)


def tree_contour(r, s):
    h = list(mul(r, inverse(s)))
    r_edges = {x: i for i, orbit in enumerate(cycles(r)) for x in orbit}
    h_edges = {x: i + count(r) for i, orbit in enumerate(cycles(h)) for x in orbit}
    classes = list(range(count(r) + count(h)))
    for x in range(len(s)):
        left, right = classes[r_edges[x]], classes[h_edges[x]]
        if left == right:
            predecessor = h.index(x)
            assert predecessor != x
            h[predecessor], h[x] = h[x], h[predecessor]
        else:
            classes = [left if v == right else v for v in classes]
    reps = {}
    for x in range(len(s)):
        reps.setdefault(classes[r_edges[x]], x)
    base, *others = reps.values()
    for x in others:
        h[base], h[x] = h[x], h[base]
    contour = mul(inverse(h), r)
    assert count(contour) == 1
    assert count(r) + count(h) == len(s) + 1
    assert len(s) - count(mul(inverse(contour), s)) <= count(s) - 1
    return contour


def check(s, u, c):
    n = len(s)
    hub = [x for x in range(n) if s[x] != x]
    if not hub:
        return None
    if any(count(page) + count(c) + count(mul(c, inverse(page))) != n + 2 * parts(page, c)
           for page in (s, u)):
        return None
    t = mul(s, inverse(u))
    p = mul(c, inverse(s))
    actual = rank_quotient(n, (p, mul(t, p), mul(s, p), mul(mul(t, inverse(s)), p)))
    r = restrict(c, hub)
    a = restrict(mul(c, inverse(u)), hub)
    si = restrict(s, hub)
    b, w, k = parts(r, si), parts(c, u), parts(r, a)
    positive = rank_quotient(len(hub), (a, mul(inverse(r), a), mul(inverse(si), a)))
    assert actual + b + w - 1 == positive + k
    if actual:
        return False
    full = tree_contour(r, si)
    assert len(hub) + 1 - count(a) - count(mul(inverse(full), a)) <= 2 * (count(si) + b - 2)
    return True


if __name__ == '__main__':
    rng = Random(45439)
    gated = passed = 0
    for _ in range(18000):
        n = rng.randrange(2, 26)
        s, u = random_tree(n, rng)
        c = list(range(n))
        for _ in range(rng.randrange(n + 1)):
            i, j = rng.sample(range(n), 2)
            c[i], c[j] = c[j], c[i]
        result = check(s, u, c)
        if result is not None:
            gated += 1
            passed += result
    print(f'{gated} planar marginal checks with arbitrary tree, {passed} zero binary ranks.')
