"""Recover the actual double-prefix native price from signed straight-segment crossings."""

from itertools import pairwise, permutations

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_single_use_donor_prefixes import donor_words
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def strips(p):
    n = len(p)
    time = tuple(p.index(i) + 1 for i in range(n))
    prefixes = [
        tuple(s for s in range(1, t) if p[s - 1] < i) for i, t in enumerate(time)
    ]
    basis = {t: (-(t - 1), t) if t > 1 else (t,) for t in range(1, n + 1)}
    old = [evaluate(w, basis) for w in prefixes]
    proper = endpoints = 0
    for i, (a, b) in enumerate(pairwise(time)):
        lo, hi = sorted((a, b))
        available = []
        if lo > 1 and p[lo - 1] <= i:
            available.append(-(lo - 1))
            endpoints += 1
        for t in range(1, n):
            if lo <= t < hi - 1 and min(p[t - 1], p[t]) <= i < max(p[t - 1], p[t]):
                available.append(t if p[t - 1] < p[t] else -t)
                proper += 1
        if p[hi - 2] <= i:
            available.append(hi - 1)
            endpoints += 1
        predicted = tuple(available) if a < b else inverse(available)
        assert predicted == multiply(inverse(old[i]), old[i + 1])
        assert len(predicted) == len({abs(z) for z in predicted})
    return proper, endpoints


def native_words(p):
    n = len(p)
    positions = [2 * j for j in reversed(range(n))] + [2 * j + 1 for j in p]
    order, raw, donors, strict = donor_words(2 * n, positions)
    by_site = dict(zip(positions, donors, strict=True))
    by_label = dict(zip(donors, strict, strict=True))
    images = {j: (j,) for j in range(1, len(order) + 1)}
    genuine = [by_site[2 * rank + 1] for rank in p]
    for y, z in pairwise(genuine):
        images[z] = (-y, z)
    prev = ()
    for i in range(n):
        t = p.index(i)
        e = evaluate(tuple(genuine[s] for s in range(t) if p[s] < i), images)
        v = by_site[2 * i]
        current = multiply((v,), inverse(e))
        images[v] = multiply(current, inverse(prev))
        prev = current
    for y in donors:
        g = evaluate(by_label[y], images)
        h = multiply(g, images[y])
        for w in (g, h, images[y]):
            assert len(w) == len({abs(z) for z in w})
    return tuple(i + 1 for i in order), {b: evaluate(w, images) for b, w in raw.items()}


if __name__ == "__main__":
    count = audited = compiled = 0
    for n in range(1, 8):
        for number, p in enumerate(permutations(range(n))):
            proper, endpoints = strips(p)
            count += 1
            if n <= 4 or number in (0, 13, 72):
                outer, words = native_words(p)
                assert price(words) == 40 * n - 10 + 5 * (proper + endpoints)
                audited += 1
                if n < 5 and (number == 0 or proper > 0):
                    compile_certificate(outer, words)
                    compiled += 1
    print(
        f"{count} layouts, {audited} native word tables, {compiled} compiled disk systems"
    )
