"""Check the simultaneous splice and the planar permutation encoding on flags."""

from math import isqrt

from verify_prime_block_symmetric_monodromy import (
    cycle_type,
    insert_melon,
    recover,
    signs_of_two_colour_returns,
    simplex_chambers,
    two_colour_return,
)


def returns(matchings):
    return tuple(two_colour_return(matchings, i, j) for i, j in ((0, 2), (1, 3)))


def components(r, v):
    representatives = {}
    for start in range(len(r)):
        if start in representatives:
            continue
        representatives[start] = start
        frontier = [start]
        while frontier:
            point = frontier.pop()
            for new in (r[point], v[point]):
                if new not in representatives:
                    representatives[new] = start
                    frontier.append(new)
    return representatives


def check_plane(r, v):
    vinv = [0] * len(v)
    for i, j in enumerate(v):
        vinv[j] = i
    faces = [r[vinv[i]] for i in range(len(r))]
    total = sum(sum(cycle_type(w).values()) for w in (r, v, faces))
    assert total - len(r) == 2 * len(set(components(r, v).values()))


def splice_white(matchings, white):
    r, v = returns(matchings)
    sources = [row.index(white) for row in matchings]
    new = len(r)
    for colour, row in enumerate(matchings):
        if colour < 2:
            row[sources[colour]] = new
            row.append(white)
        else:
            row.append(new)
    for word, source in ((r, sources[0]), (v, sources[1])):
        word.append(word[source])
        word[source] = new
    assert (r, v) == returns(matchings)
    check_plane(r, v)
    # The new white has incoming arrows of both types to the new black.
    return new


def check():
    original = simplex_chambers()
    matchings = [row.copy() for row in original]
    original_size = len(matchings[0])
    r, v = returns(matchings)
    assert all(word[word[i]] == i and word[i] != i for word in (r, v) for i in range(len(r)))
    check_plane(r, v)
    used = []
    for white in range(original_size):
        r, v = returns(matchings)
        ids = components(r, v)
        first = matchings[0].index(white)
        second = matchings[1].index(white)
        if ids[first] != ids[second]:
            used.append(splice_white(matchings, white))
    tree_edges = len(used)
    if tree_edges % 2:
        used.append(splice_white(matchings, used[0]))
    r, v = returns(matchings)
    assert len(set(components(r, v).values())) == 1
    reserved = next(i for i in range(original_size) if r[i] != i and r[r[i]] == i)
    assert max(cycle_type(r)) <= 5
    s = len(r)
    n = original_size // 12
    p = next(t for t in range(18 * n + 15, 36 * n + 28)
             if all(t % q for q in range(2, isqrt(t) + 1)))
    initial = [row.copy() for row in matchings]
    counts = {0: 5, 1: 2, 3: p - s - 7}
    for colour, count in counts.items():
        for _ in range(count):
            insert_melon(matchings, colour, reserved)
    r, v = returns(matchings)
    check_plane(r, v)
    assert len(set(components(r, v).values())) == 1
    assert cycle_type(r)[7] == 1 and all(a <= 5 or a == 7 for a in cycle_type(r))
    assert signs_of_two_colour_returns(matchings) == [1, 1, 1, 0, 0, 0]
    assert recover(matchings) == (counts, initial)
    t = two_colour_return(matchings, 3, 2)
    assert [two_colour_return(matchings, i, 2) for i in range(4)] == [
        r, [t[i] for i in v], list(range(p)), t
    ]
    for centre in reversed(used):
        w, other = initial[0][centre], initial[2][centre]
        assert centre == len(initial[0]) - 1
        assert initial[1][centre] == w and initial[3][centre] == other
        for colour, row in enumerate(initial):
            row.pop()
            if colour < 2:
                row[row.index(other)] = w
    assert initial == original
    return tree_edges, p


if __name__ == "__main__":
    print("Tree splices and final prime degree:", check())
