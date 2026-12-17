"""Count sphere connectors by the planar faces of their retained core."""
from argparse import ArgumentParser
from functools import cache
from math import gcd

from verify_hamilton_pair_sphere_atoms import cycle_count, noncrossing_permutations
from verify_two_return_port_order_mass import compose, cycles, inverse


def first_return(permutation, m):
    result = []
    for x in range(m):
        y = permutation[x]
        while y >= m:
            y = permutation[y]
        result.append(y)
    return tuple(result)


@cache
def face_weight(tokens, weight):
    """Sum weight**(number of blocks without a white anchor)."""
    size = len(tokens)
    # all_parts[i][j] counts completed partitions of the half-open interval.
    all_parts = [[0]*(size+1) for _ in range(size+1)]
    # continuation[a][i][j] continues an open block already holding a anchors.
    continuation = [[[0]*(size+1) for _ in range(size+1)] for _ in range(2)]
    for i in range(size, -1, -1):
        all_parts[i][i] = 1
        continuation[0][i][i] = weight
        continuation[1][i][i] = 1
        for j in range(i+1, size+1):
            all_parts[i][j] = continuation[tokens[i]][i+1][j]
            for a in range(2):
                ways = (weight if a == 0 else 1)*all_parts[i][j]
                for k in range(i, j):
                    if a+tokens[k] <= 1:
                        ways += all_parts[i][k]*continuation[a+tokens[k]][k+1][j]
                continuation[a][i][j] = ways
    return all_parts[0][size]


def face_tokens(black, core_black, core_white):
    m = len(core_black)
    backward = inverse(black)
    face_order = compose(core_white, inverse(core_black))
    for face in cycles(face_order):
        tokens = []
        for x in face:
            y = backward[x]
            while y >= m:
                tokens.append(0)
                y = backward[y]
            tokens.append(1)
        yield tuple(tokens)


def extension_counts(black, m):
    """Return named sphere counts by sign of C for (1,A,B,C)."""
    n = len(black)
    if not 2 <= m <= n or sorted(black) != list(range(n)):
        raise ValueError("expected a single moving cycle of length 2..n and a permutation")
    if any(min(orbit) >= m for orbit in cycles(black)):
        raise ValueError("each cycle of B must meet the moving cycle of A")
    core_black = first_return(black, m)
    if cycle_count(core_black)+cycle_count(tuple((x-1)%m for x in core_black)) != m+1:
        return 0, 0
    total = signed = 0
    for core_white in noncrossing_permutations(m):
        ways = 1
        sign_sum = (-1)**(n-cycle_count(core_white))
        for face in face_tokens(black, core_black, core_white):
            ways *= face_weight(face, 1)
            sign_sum *= face_weight(face, -1)
        total += ways
        signed += sign_sum
    return (total+signed)//2, (total-signed)//2


def retained_centralizer(black, m):
    # The image of one core site fixes the rotation on M. Extend along B.
    valid = 0
    for k in range(m):
        relabel = {x:(x+k)%m for x in range(m)}
        pending = list(relabel)
        for x in pending:
            y, image = black[x], black[relabel[x]]
            if y not in relabel:
                relabel[y] = image
                pending.append(y)
            elif relabel[y] != image:
                break
        else:
            valid += len(relabel) == len(black) == len(set(relabel.values()))
    return valid


def symmetric_counts(black, m):
    n = len(black)
    h = n-m
    if h < 3 or m <= h or gcd(m,h) != 1:
        raise ValueError("this automatic full-image test needs h>=3, m>h, gcd(m,h)=1")
    even, odd = extension_counts(black, m)
    named = even+odd if m%2 == 0 or (n-cycle_count(black))%2 else odd
    classes, rem = divmod(named, retained_centralizer(black,m))
    assert rem == 0
    return named, classes


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("moving", type=int, help="length of the initial cycle (1 ... m)")
    parser.add_argument("black", type=int, nargs="+", help="1-based images of B")
    parser.add_argument("--symmetric", action="store_true", help="use the automatic primitivity range")
    args = parser.parse_args()
    black = tuple(x-1 for x in args.black)
    if args.symmetric:
        named, classes = symmetric_counts(black, args.moving)
        print(f"{named} named full symmetric completions, {classes} simultaneous classes")
    else:
        even, odd = extension_counts(black, args.moving)
        print(f"{even} even sphere connectors, {odd} odd sphere connectors")
