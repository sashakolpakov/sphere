"""Compare the second parity return families and the quaternion specialization."""

from itertools import permutations, product
from random import Random

from verify_cubic_prism_sphere_actions import components
from verify_mixed_face_port_maps import inverse
from verify_six_sheet_three_page_returns import cycles, path
from verify_two_block_cubic_six_words import SIX, compare, cross, filled_group

# Upper case denotes inverse letters, including T = t^{-1}.
C, D = "aB", "Ab"
FOUR = ("aat", "bbt", C+D+"t", C+"T"+D)
QUATERNION = ("bbAA", "aBab")


def count(p):
    return len(list(cycles(p)))


def ncomponents(*perms):
    remaining = set(range(len(perms[0])))
    total = 0
    while remaining:
        todo = [remaining.pop()]
        while todo:
            i = todo.pop()
            for p in perms:
                if p[i] in remaining:
                    remaining.remove(p[i])
                    todo.append(p[i])
        total += 1
    return total


def quaternion_case(a, b, full):
    n = len(a)
    native = filled_group({"a": a, "b": b}, QUATERNION)
    rank = native.abelianisation().rank()
    compare(native, full)
    reversal = cross(a)
    rotation = tuple(b)+tuple(n+j for j in inverse(b))
    faces = count(path(reversal, rotation))
    assert faces == count(path(a, inverse(b), a, b))
    k = ncomponents(reversal, rotation)
    assert k <= 2
    chi = 2*count(b)-n+faces
    assert (2*k-chi) % 2 == 0 and chi <= 2*k
    odd = sum(len(c) % 2 for c in cycles(b))
    assert rank >= n+1-count(path(b, b))-faces == 1+odd-chi
    if rank == 0:
        assert 2*k-chi+1+odd <= 2*k <= 4


def main():
    rng = Random(66386)
    tested = quaternion = 0
    for n in range(1, 7):
        unit = tuple(range(n))
        stock = tuple(permutations(range(n)))
        pairs = (product(stock, repeat=2) if n <= 3 else
                 ((rng.choice(stock), rng.choice(stock)) for _ in range(90)))
        for a, b in pairs:
            if not components((a, b)):
                continue
            six = filled_group({"x": cross(a), "y": cross(b), "z": cross(unit)}, SIX)
            four = filled_group({"a": a, "b": b, "t": unit}, FOUR)
            compare(six, four)
            tested += 1
            if path(a, a) == unit:
                quaternion_case(a, b, four)
                quaternion += 1
    flexible = 0
    for n in range(1, 7):
        unit = tuple(range(n))
        stock = tuple(permutations(range(n)))
        for _ in range(24):
            a, b = rng.choice(stock), rng.choice(stock)
            if not components((a, b)):
                continue
            for t in (rng.choice(stock), inverse(path(a, a))):
                z = tuple(n+i for i in unit)+tuple(t)
                six = filled_group({"x": cross(a), "y": cross(b), "z": z}, SIX)
                four = filled_group({"a": a, "b": b, "t": t}, FOUR)
                compare(six, four)
                if t == inverse(path(a, a)):
                    compare(four, filled_group({"a": a, "b": b}, QUATERNION))
                flexible += 1
    print(flexible, "flexible third-image comparisons.")
    print(tested, "second parity presentations;", quaternion, "quaternion specializations.")


if __name__ == '__main__':
    main()
