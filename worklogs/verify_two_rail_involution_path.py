"""Compare the cut two-rail action to the independent Schreier presentation."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_folded_comparison_returns import cyclic, cycles, inverse, product, reverse


def word_class(word):
    return min(cyclic(word), cyclic(reverse(word)))


def rows(permutation, letters):
    return [tuple(letters[i] for i in cycle) for cycle in cycles(permutation)]


def reflection(target):
    n = len(target)
    return tuple(n + j for j in target) + inverse(target)


def after(permutation, *others):
    for other in others:
        permutation = product(permutation, other)
    return permutation


def check(p, origin=0):
    n = len(p)
    t = tuple((i + 1) % n for i in range(n))
    q = product(t, p)
    d = inverse(t)[origin]
    e = inverse(p)[d]
    v = n + 1
    ident = tuple(range(n))
    s = reflection(ident)
    c = reflection(p)
    u = list(reflection(inverse(t)))
    assert u[n + d] == origin
    u[n + d], u[origin] = n + d, origin
    u = tuple(u)
    clock = product(s, u)
    assert len(cycles(clock)) == 1
    moving = product(c, s)
    four = (moving, product(clock, moving), product(s, moving), after(clock, s, moving))
    sc, uc, cm, usc = [after(s, a, s) for a in four]
    assert (sc, uc, cm, usc) == (product(s, c), product(u, c), c, after(u, s, c))
    native_letters = tuple(i + 1 for i in ident) + tuple(-i - 1 for i in inverse(p))
    assert all(not cyclic(word) for word in rows(cm, native_letters))
    pos = tuple(i + 1 for i in ident)
    assert Counter(map(word_class, rows(sc, native_letters))) == Counter(
        {word_class(w): 2 for w in rows(p, pos)}
    )
    q_rows = [tuple(i + 1 for i in cycle) for cycle in cycles(q) if e not in cycle]
    expected_q = Counter({word_class(w): 2 for w in q_rows})
    expected_q[()] += 1
    assert Counter(map(word_class, rows(uc, native_letters))) == expected_q

    back_p, back_q = inverse(p), inverse(q)
    commutator = after(q, back_p, back_q, p)
    # Spell the four original Schreier edge steps in the t-path gauge.
    a = [(i + 1,) for i in ident]
    b = [(i + 1, v) if i == e else (i + 1,) for i in ident]
    mixed = []
    for cycle in cycles(commutator):
        word = []
        for i in cycle:
            j = back_q[p[i]]
            k = back_p[j]
            word.extend(a[i] + reverse(b[j]) + reverse(a[k]) + b[k])
        mixed.append(tuple(word))

    if any(origin in orbit and back_p[origin] in orbit for orbit in cycles(commutator)):
        return False
    ordinary = []
    seam = {}
    for word in mixed:
        if v in word or -v in word:
            sign = v if v in word else -v
            assert -sign not in word and word.count(sign) == 1
            cut = word.index(sign)
            seam[sign] = word[cut + 1:] + word[:cut]
        else:
            ordinary.append(word)
    ordinary.append(seam[v] + seam[-v])
    assert Counter(map(word_class, ordinary)) == Counter(map(word_class, rows(usc, native_letters)))
    return True


if __name__ == "__main__":
    total = separated = 0
    for n in range(1, 8):
        for p in permutations(range(n)):
            separated += check(p)
            total += 1

    rng = Random(20261218)
    triples = 0
    for m in range(1, 33):
        for _ in range(8):
            first = rng.sample(range(m), m)
            second = rng.sample(range(m), m)
            third = inverse(product(second, first))
            # This p lowers residues, so install 0->2, 2->1, 1->0.
            p = tuple(3 * (first, third, second)[j][i] + (j - 1) % 3
                      for i in range(m) for j in range(3))
            assert all(len(orbit) == 3 for orbit in cycles(p))
            assert check(p, rng.randrange(3 * m))
            triples += 1
    print(f"checked {total} arbitrary path registrations; {separated} separated seams")
    print(f"checked {triples} pure-triple registrations with separated seams")
