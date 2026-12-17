"""Verify the two based peripheral words by elementary free-group elimination."""

from math import gcd

from verify_cubic_seed_packet_equations import check_quaternion

TRANSPORTS = ([5, 1, 3, 6, 2, 0, 4], [0, 6, 3, 2, 1, 4, 5], [5, 6, 2, 4, 0, 3, 1])
# Each step gives the row index (zero-based) and the generator (one-based).
ELIMINATIONS = [(19,4), (0,1), (17,11), (5,20), (16,3), (8,21), (1,16),
                (4,19), (14,6), (6,12), (20,14), (7,8), (9,17), (13,15),
                (12,10), (11,5), (15,7), (2,9), (18,2)]


def inverse(word):
    return tuple(-a for a in reversed(word))


def reduced(word):
    result = []
    for a in word:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return tuple(result)


def cyclic_reduce(word):
    while word and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def substitute(word, generator, replacement):
    return reduced(a for i in word for a in
                   (replacement if i == generator else inverse(replacement)
                    if i == -generator else (i,)))


def edge_words():
    rows = {}
    holes = {}
    for r, transport in enumerate(TRANSPORTS):
        for i, dst in enumerate(transport):
            e, f, g = 7*r+i+1, 7*((r+1) % 3)+dst+1, 7*((r-1) % 3)+i+1
            j = 7*r+i
            if j in (3, 10):
                holes[j] = (-f, -e, g)
            else:
                rows[j] = (e, f, -g)
    edges = {i: (i,) for i in range(1, 22)}
    for row_id, generator in ELIMINATIONS:
        rel = rows.pop(row_id)
        location, = [k for k, a in enumerate(rel) if abs(a) == generator]
        rest = rel[location+1:] + rel[:location]
        word = inverse(rest) if rel[location] > 0 else rest
        for j in rows:
            rows[j] = cyclic_reduce(substitute(rows[j], generator, word))
        for array in (holes, edges):
            for j in array:
                array[j] = substitute(array[j], generator, word)
    assert not rows
    a, b = 13, 18
    assert holes[3] == (a,a,-b,-b)
    assert holes[10] == ((-a,)*3 + (-b,)*3)*2 + (-a,)*2
    return [edges[j] for j in range(1,22)]


def cyclic_lift(words, m):
    lifted = []
    for r, transport in enumerate(TRANSPORTS):
        arrow = []
        for i, dst in enumerate(transport):
            exponent = sum(1 if x > 0 else -1 for x in words[7*r+i])
            arrow.extend(dst*m + (j+exponent) % m for j in range(m))
        lifted.append(arrow)
    assert check_quaternion(lifted) == (gcd(m, 14) == 1)
    return lifted


def klein_lift(words, horizontal, vertical):
    width = horizontal * vertical
    # Right action on the right cosets represented by A^j x^i.
    generators = {}
    for symbol, offset in ((13, 0), (18, -1)):
        forward = [((j+1) % vertical)*horizontal + (-i+offset) % horizontal
                   for j in range(vertical) for i in range(horizontal)]
        back = [0] * width
        for j, v in enumerate(forward):
            back[v] = j
        generators[symbol], generators[-symbol] = forward, back
    lifted = []
    for r, transport in enumerate(TRANSPORTS):
        arrow = []
        for i, dst in enumerate(transport):
            positions = list(range(width))
            for letter in words[7*r+i]:
                positions = [generators[letter][j] for j in positions]
            arrow.extend(dst*width + j for j in positions)
        lifted.append(arrow)
    assert check_quaternion(lifted) == (gcd(horizontal, 2*vertical) == gcd(vertical, 14) == 1)


if __name__ == '__main__':
    words = edge_words()
    for width in range(1, 32):
        cyclic_lift(words, width)
    for horizontal in range(1, 16, 2):
        for vertical in range(1, 16, 2):
            klein_lift(words, horizontal, vertical)
    print('19 Tietze moves, both based turns, 31 cyclic widths and 64 Klein actions passed.')
