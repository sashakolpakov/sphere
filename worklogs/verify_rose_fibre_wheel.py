"""Check the oriented ribbon fibres of a free group map on the split square table."""

from itertools import permutations

from verify_removed_exceptional_cycle import orbit_sets
from verify_split_ternary_return_folds import split
from verify_ternary_square_triangle_test import anchored_wheel, compose, inverse


def ordinary_weights(order):
    k = len(order)
    addresses = [(bank, i) for i in range(k) for bank in range(3)]
    fields = [(side, addr, role) for side in "AB" for addr in addresses for role in (0, 1)]
    fields += [("S", addr, 0) for addr in addresses]
    position = {site: j for j, site in enumerate(fields)}
    w, v, p = anchored_wheel(order)
    q = compose(p, compose(compose(w, v), p))
    back = inverse(order)
    z = [0] * len(fields)
    for bank, i in addresses:
        j = position["A", (bank, i), 0]
        z[j] = (i + 1, 0, -back[i] - 1)[bank]
        z[p[j]] = -z[j]
    for bank, i in addresses:
        j = position["A", (bank, i), 1]
        mirror = (0 if bank == 0 else 3 - bank, i)
        z[j] = z[position["B", mirror, 0]]
        z[p[j]] = -z[j]
    labels = [0] * len(fields)
    for j, value in enumerate(z):
        labels[q[j]] = value
    return [v for j in range(len(fields)) for v in (0, labels[p[j]], labels[j], labels[q[j]])]


def reduced(letters):
    stack = []
    for letter in letters:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def pairings(crossings):
    """All noncrossing inverse-letter pairings, first partner in increasing order."""
    if not crossings:
        return [()]
    pos, letter = crossings[0]
    result = []
    for j in range(1, len(crossings), 2):
        end, partner = crossings[j]
        if letter != -partner:
            continue
        for inside in pairings(crossings[1:j]):
            for outside in pairings(crossings[j+1:]):
                result.append(((pos, end), *inside, *outside))
    return result


def ribbon_profile(c, words):
    bands = {}
    for start in range(0, len(c), 4):
        corners = []
        for j in range(start, start+4):
            letters = list(enumerate(words[j]))
            if j % 2:
                letters = [(r, -x) for r, x in reversed(letters)]
            corners += [((j, r), x) for r, x in letters]
        assert not reduced(x for _, x in corners)
        for left, right in pairings(corners)[-1]:
            bands[left] = right
            bands[right] = left

    flags = sorted(bands)
    index = {v: j for j, v in enumerate(flags)}
    ci = inverse(c)
    rot = tuple(index[(c[j] if words[j][v] > 0 else ci[j], v)] for j, v in flags)
    pairs = tuple(index[bands[flag]] for flag in flags)
    cells = []
    for permutation in (rot, pairs, compose(rot, pairs)):
        cells.append({i: a for a, cc in enumerate(orbit_sets([permutation])) for i in cc})
    result = []
    for cc in orbit_sets([rot, pairs]):
        v, e, f = [len({part[j] for j in cc}) for part in cells]
        genus = (2-v+e-f)//2
        assert v-e+f == 2-2*genus
        colours = {abs(words[flags[j][0]][flags[j][1]]) for j in cc}
        assert len(colours) == 1
        result.append((colours.pop(), genus, f, len(cc)))
    return sorted(result)


def check(order):
    k = len(order)
    c, _, _, _ = split(order)
    labels = ordinary_weights(order)
    assert all(labels[j] == labels[c[j]] for j in range(len(c)))
    for active in range(k+1):
        def gauge(letter):
            if not letter:
                return (-1,)
            colour = 1 if abs(letter) <= active else abs(letter) + 1
            return reduced((-1, colour if letter > 0 else -colour))
        words = [gauge(t) for t in labels]
        profile = ribbon_profile(c, words)
        expected = [(1, 0, 14*k+1, 60*k)]
        expected += [(j+1, 0, 6, 24) for j in range(active+1, k+1)]
        assert profile == expected, (order, active, profile)


if __name__ == "__main__":
    for k in range(1, 6):
        cases = 0
        for order in permutations(range(k)):
            check(order)
            cases += 1
        print(f"k={k}: {cases} permutations and all {k+1} initial active sets verified")
