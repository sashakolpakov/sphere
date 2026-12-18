"""Check the signed split words when five independent planar anchor clocks are joined."""

from itertools import permutations

from verify_cycle_restriction_returns import cycles, permutation, raw_betti


def compose(a, b):
    return tuple(a[i] for i in b)


def invert(word):
    return tuple(-j for j in reversed(word))


def reduce_word(word):
    result = []
    for j in word:
        if result and result[-1] == -j:
            result.pop()
        else:
            result.append(j)
    return tuple(result)


def segment(sigma, weights, start, end):
    # For start == end make one full turn.
    word = []
    site = start
    while True:
        word.extend(weights[site])
        site = sigma[site]
        if site == end:
            return reduce_word(word)


def run():
    # Components are distinct three-site paths; bridge transpositions of p form
    # a tree on them. The old stabilizer is trivial after its p-square reversals.
    m = 5
    d = 3*m
    u = permutation([(3*i, 3*i+1) for i in range(m)], d)
    v = permutation([(3*i+1, 3*i+2) for i in range(m)], d)
    p = permutation([(3*i+2, 3*i+3) for i in range(m-1)], d)
    r = permutation([(3*i, 3*i+1, 3*i+2) for i in range(m)], d)
    tested = 0
    reductions = 0

    for count in range(m, 1, -1):
        old_blocks = cycles(r)
        assert len(old_blocks) == count
        owner = {site: i for i, block in enumerate(old_blocks) for site in block}
        values = [() if owner[i] == 0 else (owner[i],) for i in range(d)]
        weights = [reduce_word(invert(values[i])+values[p[i]]) for i in range(d)]
        sigma = compose(r, p)
        choices = []
        for face in cycles(sigma):
            assert segment(sigma, weights, face[0], face[0]) == ()
            for x, y in permutations(face, 2):
                if owner[x] == owner[y]:
                    continue
                swap = permutation([(x, y)], d)
                joined = compose(swap, r)
                split = compose(joined, p)
                expected = reduce_word(invert(values[x])+values[y])
                assert expected
                assert segment(sigma, weights, x, y) == expected
                assert segment(split, weights, x, x) == expected
                assert segment(split, weights, y, y) == invert(expected)
                assert len(cycles(joined)) == count-1
                assert len(cycles(split)) == len(cycles(sigma))+1
                for q in (u, v):
                    # q <= joined^{-1}; lengths add on these several cycles.
                    assert len(cycles(q))+len(cycles(compose(joined, q))) == d+len(cycles(joined))
                tested += 1
                # Prefer segments traversing many nontrivial arrows before cancellation.
                turns = 0
                site = x
                while site != y:
                    turns += len(weights[site])
                    site = sigma[site]
                if turns > len(expected):
                    reductions += 1
                choices.append((turns-len(expected), x, y, joined))
        assert choices
        r = max(choices)[-1]

    one = tuple(range(d))
    backward = tuple(r.index(i) for i in range(d))
    assert raw_betti([one, backward, p, u, v]) == 0
    assert reductions > 0
    return tested, reductions


if __name__ == "__main__":
    tested, reductions = run()
    print(f"Five anchor components, four free potentials: {tested} directed splits verified, "
          f"including {reductions} with internal free cancellation; final nine-row Betti rank zero.")
