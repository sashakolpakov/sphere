"""Read the six-site transports and compare their exact surviving free words with the layer formula."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_complementary_matching_forests import number
from verify_cyclic_involution_word import independent
from verify_four_port_matching_grammar import normalized
from verify_free_words_at_full_matching_minor import eliminate
from verify_positive_tree_branch_extension import cycles, inverse
from verify_seven_block_lifts import mul


def words(p, labels):
    return Counter(
        w for row in cycles(p) if (w := normalized([a for v in row for a in labels[v]]))
    )


def transports(s, h):
    layers, m = len(s), len(s[0])
    n = 2 * m * layers

    def site(shore, p, k):
        return (shore * layers + p % layers) * m + k

    perm = {name: [0] * n for name in "ABC"}
    label = [()] * n
    for p in range(layers):
        i = (2 - p) % layers
        a = mul(s[i], inverse(h[i]))
        for k in range(m):
            l, r = site(0, p, k), site(1, p, k)
            perm["B"][l], perm["B"][r] = site(0, p + 1, k), site(1, p + 1, k)
            other = site(1, -p, s[p][k])
            perm["C"][l], perm["C"][other] = other, l
            perm["A"][l], perm["A"][r] = site(0, p - 2, k), site(1, p - 2, a[k])
            label[r] = (1 + i * m + k,)
    perm["a"], perm["b"] = inverse(perm["A"]), inverse(perm["B"])

    def word_system(word):
        dest, out = [], []
        for k in range(n):
            z = ()
            for letter in word:
                if letter == "A":
                    z += label[k]
                k = perm[letter][k]
                if letter == "a":
                    z += tuple(-v for v in label[k])
            dest.append(k)
            out.append(z)
        return words(dest, out)

    got = word_system("BBA") + word_system("Cab") + word_system("CabA")
    expected = Counter()
    for i, here in enumerate(h):
        k = (i + 1) % layers
        zi = [(1 + i * m + u,) for u in range(m)]
        inc = [(-row[0], 1 + k * m + u) for u, row in enumerate(zi)]
        for anchor in (s[i], s[i - 1]):
            expected.update(words(mul(anchor, inverse(here)), zi))
        expected.update(words(mul(here, inverse(h[k])), inc))
    assert got == expected


def binary(s, H):
    m = len(H)
    r = [mul(a, inverse(H)) for a in s]
    rows = [(sum(1 << v for v in orbit), orbit) for a in r for orbit in cycles(a)]
    rank = len(independent([v for v, _ in rows]))
    splits = genus = 0
    for i, a in enumerate(r):
        b = r[(i + 1) % len(r)]
        letters = m - len(cycles(mul(b, inverse(a))))
        oa, ob = len(cycles(a)), len(cycles(b))
        g = letters - oa - ob + 2 * number(a, b)
        assert g >= 0 and not g % 2
        genus += g // 2
        splits += (letters + ob - oa) // 2
    assert splits == m - 1 and rank <= m - genus
    return rank, genus, [[v + 1 for v in orbit] for _, orbit in rows]


def tree_test():
    for m in (4, 5, 6, 7):
        ident = tuple(range(m))
        t = [list(ident), list(ident)]
        for i in range(m - 1):
            a = t[i % 2]
            a[i], a[i + 1] = i + 1, i
        s = [ident, *t[:1], ident, *t[1:]]
        for tail in permutations(range(1, m)):
            cycle = (0,) + tail
            h = list(ident)
            for i, v in enumerate(cycle):
                h[v] = cycle[(i + 1) % m]
            rank, genus, relators = binary(s, h)
            assert (rank == m) == (genus == 0)
            if rank == m:
                assert eliminate(m, relators) == (set(), [])


def main():
    rng = Random(831)
    tests = 0
    for m in range(1, 11):
        for length in range(2, 10):
            for _ in range(3):
                s = [rng.sample(range(m), m) for _ in range(length)]
                h = [rng.sample(range(m), m) for _ in range(length)]
                transports(s, h)
                tests += 1
    tree_test()
    print(
        f"{tests} exact signed layer systems; full orders through seven names on the two-batch tree."
    )


if __name__ == "__main__":
    main()
