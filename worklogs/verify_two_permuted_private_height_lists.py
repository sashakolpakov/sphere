"""Check the two private lists, literal disjoint caps, and native state returns."""

from itertools import permutations
from math import factorial
from random import Random

from verify_private_triple_height_ribbon import (
    build, cut_normal_ribbon, cycles, entries, inverse, right_word, skip_zero,
)


def verify(lambdas, rho):
    m = len(lambdas)
    k = 2 * m + 1
    evens = list(range(0, k, 2))
    selected = dict(zip(evens[:-1], lambdas))
    ending = dict(zip(evens, rho))
    alpha = {}
    blocks = []
    for i in range(k):
        blocks.append(("R", i))
        if i not in ending:
            continue
        chain = [ending[i]]
        if i in selected:
            middle = selected[i]
            alpha[i] = middle
            alpha[middle] = ending[i]
            chain.insert(0, middle)
        else:
            alpha[i] = ending[i]
        blocks.extend(("A", j) for j in chain)
        blocks.extend(("Q", j) for j in reversed(chain))
    places = {b: i for i, b in enumerate(blocks)}
    assert len(places) == len(blocks) == 3*k
    pi = tuple(places[{"A": "Q", "Q": "R", "R": "A"}[name], j] for name, j in blocks)

    exterior = []
    for i in range(k):
        exterior.append(("R", i))
        middle = ("A", alpha[i])
        exterior.extend([("Q", i), middle] if i in ending else [middle, ("Q", i)])
    for i, item in enumerate(exterior):
        assert (pi[places[item]] + 1) % (3*k) == places[exterior[(i+1) % (3*k)]]

    n = 9*k
    clock = tuple((i+1) % n for i in range(n))
    local = tuple(3*(i//3) + (i%3+1) % 3 for i in range(n))
    transfer = tuple(3*pi[i//3] + (i%3-1) % 3 for i in range(n))
    square = right_word(transfer, clock)
    root = list(range(n))
    for orbit in cycles(square):
        length = len(orbit)
        assert length % 2
        for s, i in enumerate(orbit):
            root[i] = orbit[(s + (length+1)//2) % length]
    root = tuple(root)
    assert right_word(root, root) == square
    phase = {"K": local, "D": root, "B": tuple(range(n)),
             "A": right_word(root, inverse(transfer), inverse(local))}

    def invert(word):
        return tuple(t if abs(t) > k else -t for t in reversed(word))

    def reduce_words(*words):
        out = []
        for word in words:
            for t in word:
                if out and out[-1] == invert((t,))[0]:
                    out.pop()
                else:
                    out.append(t)
        return tuple(out)

    heights, states = {}, {}
    for i in range(n):
        name, j = blocks[i//3]
        x = (j+1,)
        heights[i] = {"A": (), "R": invert(x), "Q": x}[name]
        if i % 3:
            y = ((i%3)*k+j+1,)
            states[i] = {"A": reduce_words(y, x), "R": y, "Q": reduce_words(invert(x), y)}[name]
    outer = [3*places[b] for b in exterior[-1:] + exterior[:-1]]
    prefixes = [()]
    for s in range(1, len(outer)+1):
        prefixes.append(reduce_words(prefixes[-1], heights[outer[s % len(outer)]]))
    assert not prefixes[-1] and all(len(v) <= 1 for v in prefixes)
    for s, i in enumerate(outer):
        last = (s + (len(outer)-1)//2) % len(outer)
        states[i] = reduce_words(invert(prefixes[s]), (3*k+1,), prefixes[last])
    for i, j in enumerate(root):
        assert invert(states[i]) == reduce_words(heights[j], states[j])

    table = entries()
    half = 60*n
    keep = [table[d//(4*n), d%4][0] not in (None, 3, 7) for d in range(half)]
    flag_rotation, _ = build(phase)
    boundary = skip_zero(flag_rotation, keep)
    darts = sorted(boundary)
    number = {d: i for i, d in enumerate(darts)}
    rotation = tuple(number[boundary[d]] for d in darts)
    partner = tuple(number[(d+half) % (2*half)] for d in darts)
    phase_address = inverse(phase["A"])

    def height_dart(name, j, f):
        address = 3*places[name, j] + f
        return number[half + 4*(2*n + phase_address[address]) + 1]

    caps = []
    for j in range(k):
        for f in (0, 1):
            caps.append(tuple(height_dart(name, j, f) for name in "AQR"))
        caps.append((height_dart("A", j, 2),))
    signs = tuple(1 if i < v else -1 for i, v in enumerate(partner))
    cut_normal_ribbon(rotation, partner, signs, caps)

    matches = tuple(j for name, j in blocks if name == "Q")
    decoding = iter(matches)
    for i in evens:
        assert next(decoding) == ending[i]
        if i in selected:
            assert next(decoding) == selected[i]
    assert next(decoding, None) is None
    return matches


if __name__ == "__main__":
    count = 0
    for m in (0, 1, 2):
        k = 2*m+1
        seen = set()
        for left in permutations(range(1, k, 2)):
            for right in permutations(range(0, k, 2)):
                seen.add(verify(left, right))
        assert len(seen) == factorial(m)*factorial(m+1)
        count += len(seen)
    rng = Random(71)
    for m in (3, 5, 8):
        k = 2*m+1
        verify(rng.sample(range(1, k, 2), m), rng.sample(range(0, k, 2), m+1))
    print(f"Verified all {count} inputs through five indices and three larger two-list inputs.")
