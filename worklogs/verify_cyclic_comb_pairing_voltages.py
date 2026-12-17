"""Symbolic path voltages of the correlated comb in J = <p,n | n^2=1>."""

from collections import Counter
from itertools import permutations

from verify_full_wreath_native_doubling import cycles
from verify_modular_socket_chain import EDGE, LEAVES, OUTER, ROTATION
from verify_two_block_cubic_six_words import SIX


# A p letter is 1, its inverse is -1, and the involution n is 0.
def inverse_word(word):
    return tuple(-i for i in reversed(word))


def multiply(*words):
    result = []
    for word in words:
        for letter in word:
            if result and result[-1] == -letter:
                result.pop()
            else:
                result.append(letter)
    return tuple(result)


def cyclic_word(word):
    word = multiply(word)
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def path(*steps):
    result = []
    for start in range(len(steps[0])):
        site, word = start, ()
        for step in steps:
            site, letter = step[site]
            word = multiply(word, letter)
        result.append((site, word))
    return result


def reverse(step):
    result = [None] * len(step)
    for i, (j, word) in enumerate(step):
        result[j] = (i, inverse_word(word))
    return result


def returns(step):
    for orbit in cycles([j for j, _ in step]):
        yield orbit, cyclic_word(multiply(*(step[i][1] for i in orbit)))


def build():
    a = [(i, ()) for i in ROTATION]
    b = [(i, ()) for i in EDGE]
    r = [None] * len(a)
    for j, i in enumerate(OUTER):
        r[i] = (OUTER[(2-j) % len(OUTER)], (0,))
    for j, i in enumerate(LEAVES):
        r[i] = (LEAVES[j ^ 1], (-1 if j % 2 else 1,))
    s = path(r, b, r)
    h = path(reverse(a), s)
    return a, b, r, s, h


def native_images(r, s, h):
    n = len(h)
    p = [(n+i, ()) for i in range(n)] + h
    x = path(r, h) + [(n+j, w) for j, w in r]
    square = s + [(n+j, w) for j, w in s]
    y = path(p, x)
    z = path(square, reverse(p))
    # SIX uses native left-to-right path notation.
    gens = {'x': x, 'y': y, 'z': reverse(z)}
    gens.update({name.upper(): reverse(step) for name, step in gens.items()})
    return gens


def schreier_voltages(steps):
    paths = {0: ()}
    stack = [0]
    words = set()
    while stack:
        i = stack.pop()
        for step in steps.values():
            j, word = step[i]
            candidate = multiply(paths[i], word)
            if j not in paths:
                paths[j] = candidate
                stack.append(j)
            else:
                loop = multiply(candidate, inverse_word(paths[j]))
                words.update((loop, inverse_word(loop)))
    assert len(paths) == len(next(iter(steps.values())))
    return words


def long_conjugator_count(k):
    free = k - 1
    nu = tuple(i ^ 1 if i != free else i for i in range(k))
    conjugators = 0
    for tail in permutations(range(1, k)):
        order = (0,) + tail
        tau = [0] * k
        for i, j in zip(order, order[1:] + order[:1]):
            tau[i] = j
        other = tuple(tau[nu[tau.index(i)]] for i in range(k))
        alternating = tuple(nu[v] for v in other)
        if len(next(cycles(alternating))) == k:
            conjugators += 1
    return conjugators


def main():
    a, b, r, s, h = build()
    [(contour, voltage)] = list(returns(h))
    assert len(contour) == 18
    expected = (-1,-1,0,1,1,0) * 2
    assert voltage == expected

    second_edge = path(reverse(h), b, h)
    faces = sorted((len(c), w) for c, w in returns(path(a, second_edge)))
    windings = Counter(w for _, w in faces if w)
    assert windings == Counter({(1,)*4: 1, (-1,)*4: 1})
    assert [length for length, _ in faces] == [2, 2, 2, 2, 2, 4, 4]

    gens = native_images(r, s, h)
    assert {(-1,0), (0,-1,0)} <= schreier_voltages(gens)
    printed = {}
    for peripheral in SIX:
        step = path(*(gens[letter] for letter in peripheral))
        counts = Counter(min(w, inverse_word(w)) for _, w in returns(step) if w)
        printed[peripheral] = counts
    assert printed == {'x': {(0,): 2}, 'y': {}, 'xzXZ': {(-1,)*4: 2},
                       'yzYZ': {}, 'xYz': {}, 'XyZ': {}}
    print('Contour word', voltage)
    print('Second chart face voltages', faces)
    print('Six native peripheral voltage inventories', printed)
    print('Long conjugators at degrees 3, 5 and 7',
          [long_conjugator_count(k) for k in (3, 5, 7)])


if __name__ == '__main__':
    main()
