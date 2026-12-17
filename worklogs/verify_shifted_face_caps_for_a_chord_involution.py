"""Transfer a chord diagram to exposed odd-return cap disks, checking actual turns."""

from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon, disk_cycles
from verify_zero_path_pivots_in_the_mirror_bouquet import mirror_bouquet


def shifted_face_caps(partner):
    n = len(partner)
    if n < 1 or sorted(partner) != list(range(n)) or any(
        partner[j] != i for i, j in enumerate(partner)
    ):
        raise ValueError('Expected a nonempty chord involution')
    m = 2*n
    mu = tuple(2*j+1-parity for j in partner for parity in (0, 1))
    order = tuple(m-1-j for j in mu)
    rotation, across, letters = mirror_bouquet(order)
    shifted = tuple(mu[(s+1) % m] for s in range(m))
    returns = list(disk_cycles(shifted))

    def positive_dart(side, s):
        return side*(4*m) + 2*order[s]

    upper = [tuple(positive_dart(0, t) for t in (s, j)) for s, j in enumerate(mu) if s < j]
    lower = [tuple(positive_dart(1, s) for s in orbit) for orbit in returns if m-1 not in orbit]
    signs = tuple(1 if x < y else -1 for x, y in enumerate(across))
    cut_normal_ribbon(rotation, across, signs, upper+lower)

    even = [tuple(s//2 for s in orbit) for orbit in returns if not orbit[0] % 2]
    odd = [tuple(s//2 for s in orbit) for orbit in returns if orbit[0] % 2]
    assert even == [tuple(c) for c in disk_cycles(partner)]
    successor = tuple(partner[(j+1) % n] for j in range(n))
    assert odd == [tuple(c) for c in disk_cycles(successor)]
    assert all(letters[positive_dart(0,s)] == (s+1,) for s in range(m))
    return order, upper, lower, odd


def private_chords(order):
    """Insert one meridian on the first end of every variable-order chord."""
    g = len(order)
    if sorted(order) != list(range(g)):
        raise ValueError('Expected the order of the closing names')
    n = 4*g+2
    partner = [None]*n
    oriented = [None]*n

    def pair(a, b, letter):
        partner[a], partner[b] = b, a
        oriented[a], oriented[b] = letter, -letter

    pair(0, n-1, 2*g+1)
    for i in range(g):
        pair(3*i+1, 3*i+3, g+i+1)
    for j, i in enumerate(order):
        pair(3*i+2, 3*g+1+j, i+1)
    return partner, oriented


def check_private(order):
    partner, oriented = private_chords(order)
    _, _, _, faces = shifted_face_caps(partner)
    g = len(order)
    assert sorted(map(len, faces)) == [1, 4*g+1]
    giant, = [face for face in faces if len(face) > 1]
    expected = ([2*g+1] + [-g-i-1 for i in range(g)] +
                [x for j in order for x in (j+1, g+j+1, -j-1)])
    assert [oriented[t] for t in giant] == expected


if __name__ == '__main__':
    for k in range(1, 7):
        for order in permutations(range(k)):
            check_private(order)
    rng = Random(58132)
    for n in (11, 31, 99):
        for step in (2, 3):
            entries = list(range(n))
            rng.shuffle(entries)
            partner = list(range(n))
            for i in range(0, n-1, step):
                a, b = entries[i:i+2]
                partner[a], partner[b] = b, a
            shifted_face_caps(partner)
    print('Verified the shifted physical caps and the private-meridian giant-face words.')
