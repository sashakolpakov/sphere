"""Check the factorial word stock and the exact homology cost of its circuit joins."""

from itertools import permutations
from random import Random

from verify_cyclic_involution_word import form, independent
from verify_free_words_at_full_matching_minor import eliminate
from verify_matching_free_product import factors
from verify_positive_tree_branch_extension import cycles, inverse
from verify_seven_block_lifts import mul


def clock(ell, order, subdivide=()):
    h = 2 * ell + 1
    private = {v: h + i for i, v in enumerate(subdivide)}
    e = [0, *order, 1]
    h1 = [1, *range(2, ell + 1), 0]
    h2 = [1, *range(ell + 1, h), 0]

    def departures(path, role):
        for v in path[:-1]:
            yield v, role, v in private
            if v in private:
                yield private[v], role, False

    e0 = list(departures(e, 0))
    e1 = list(departures(e, 1))
    left = list(departures(h1, 2))
    right = list(departures(h2, 2))
    assert len(left) + 1 == len(right)
    walk = e0 + left + e1 + right
    d = len(walk)
    n = 2 * d
    symbol = [-1] * n
    j = [-1] * n
    ports = {v: [-1] * 6 for v in private}
    for t, (v, role, shared) in enumerate(walk):
        for half in range(2):
            i = (2 * t + half * d) % n
            symbol[i] = v
            if role == 2:
                j[i] = (i + d) % n
            if role == 0:
                pred = (i - 1) % n
                j[i], j[pred] = pred, i
            if shared:
                ports[v][2 * role + half] = i
    return tuple(symbol), tuple(j), ports


def native(j):
    n = len(j)
    d = tuple((i + 1) % n for i in range(n))
    q = mul(j, d, d, j, inverse(d), inverse(d))
    return factors(mul(d, j), j, q)


def binary_rank(word):
    x = 0
    for v in word:
        x ^= 1 << (abs(v) - 1)
    return x


def check_joins(s, j, ports, choices):
    n = len(j)
    changed = list(j)
    u = [(v + 1) % n for v in j]
    orbit = {v: c for c in cycles(tuple(u)) for v in c}
    cut = {}
    for v, option in zip(ports, choices):
        if option == 0:
            continue
        at = ports[v]
        pairs = ((0, 1), (2, 5), (3, 4)) if option == 1 else ((0, 5), (1, 4), (2, 3))
        for a, b in pairs:
            changed[at[a]], changed[at[b]] = at[b], at[a]
        for a, b in ((2, 4), (3, 5)):
            cut[at[a]], cut[at[b]] = at[b], at[a]
    noncrossing = all(orbit[a] == orbit[b] for a, b in cut.items())
    if noncrossing:
        for c in cycles(tuple(u)):
            stack = []
            for v in c:
                if v not in cut:
                    continue
                if stack and stack[-1] == v:
                    stack.pop()
                else:
                    stack.append(cut[v])
            noncrossing &= not stack

    generators, rows = native(tuple(changed))
    deficit = generators - len(independent([binary_rank(w) for w in rows]))
    assert deficit == len(j) // 2 + 1 - len(
        cycles(tuple((v + 1) % n for v in changed))
    ) - max(s)
    assert (deficit == 0) == noncrossing


def main():
    rng = Random(6451)
    words, matchings = set(), set()
    for order in permutations(range(2, 7)):
        s, j, _ = clock(3, order)
        words.add(s)
        matchings.add(j)
        assert len(independent(form(s, max(s)))) == max(s)
    assert len(words) == 120 and len(matchings) == 1
    tests = 0
    for ell in range(3, 11):
        order = list(range(2, 2 * ell + 1))
        rng.shuffle(order)
        names = [*range(2, ell + 1), *range(ell + 1, 2 * ell)]
        s, j, ports = clock(ell, order, names)
        assert len(independent(form(s, max(s)))) == max(s)
        assert eliminate(*native(j)) == (set(), [])
        for _ in range(20):
            check_joins(s, j, ports, [rng.randrange(3) for _ in ports])
            tests += 1
    print(f"120 word certificates on one matching; {tests} simultaneous repair checks")


if __name__ == "__main__":
    main()
