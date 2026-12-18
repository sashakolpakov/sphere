"""Check the cyclic words on modular stars, including their signs and order."""

from itertools import product

from periodic_full_clock_permutations import common_full_cycle, inverse
from verify_cycle_restriction_returns import cycles


def then(p, q):
    return tuple(q[j] for j in p)


def word_class(word):
    if not word:
        return ()
    reverse = tuple(-j for j in reversed(word))
    return min(w[k:] + w[:k] for w in (word, reverse) for k in range(len(w)))


def check_star_chart(host, matching):
    # Darts at one vertex are consecutive and retain their edge colour 0,1,2.
    h = len(matching)
    d = 6*h
    e, r, t = [0]*d, [0]*d, [0]*d
    signs = [0]*d
    for i, j in product(range(h), range(3)):
        left = 3*i+j
        edge_mate = 3*(h+host[j][i])+j
        e[left], e[edge_mate] = edge_mate, left
        pair_mate = 3*(h+matching[i])+j
        t[left], t[pair_mate] = pair_mate, left
        signs[left], signs[pair_mate] = i+1, -(i+1)
        r[left] = 3*i+(j+1) % 3
        r[3*(h+i)+j] = 3*(h+i)+(j-1) % 3

    assert then(then(t, r), t) == tuple(inverse(r))
    v = then(inverse(r), e)
    assert len(cycles(e))+len(cycles(r))+len(cycles(v)) == d+2
    clock = inverse(common_full_cycle(e, v))
    p = then(t, e)
    assert then(p, inverse(e)) == tuple(t)
    assert then(p, inverse(v)) == then(t, r)

    original = []
    for fixed_row in host:
        successor = then(matching, inverse(fixed_row))
        original.extend(word_class(tuple(i+1 for i in c)) for c in cycles(successor))
    actual = [word_class(tuple(signs[i] for i in c)) for c in cycles(p)]
    assert sorted(actual) == sorted(original*2)
    for orbit in cycles(then(p, clock)):
        letters = [signs[i] for i in orbit]
        assert len(letters) % 2 == 0
        assert all(a == -b for a, b in zip(letters, letters[1:]))


if __name__ == "__main__":
    identity = (0, 1, 2, 3)
    host = (identity, (1, 2, 3, 0), (1, 0, 3, 2))
    for moving in (identity, (2, 0, 3, 1), (1, 0, 3, 2)):
        check_star_chart(host, moving)
    print("Two involutions, all signed cycle words, and clock cancellation verified.")
