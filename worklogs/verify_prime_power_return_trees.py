"""Check the return-tree formula by rooted enumeration in Sylow subgroups."""

from collections import deque
from itertools import product
from math import prod


def sylow_binary(height):
    if height == 0:
        return [(0,)]
    lower = sylow_binary(height - 1)
    half = len(lower[0])
    return [
        tuple(x + shift for x in left) + tuple(x + half - shift for x in right)
        for left, right in product(lower, repeat=2)
        for shift in (0, half)
    ]


def cycle_count(perm):
    seen = set()
    count = 0
    for start in range(len(perm)):
        if start not in seen:
            count += 1
            i = start
            while i not in seen:
                seen.add(i)
                i = perm[i]
    return count


def rooted_code(perms):
    labels = {0: 0}
    pending = deque([0])
    output = []
    while pending:
        x = pending.popleft()
        for perm in perms:
            y = perm[x]
            if y not in labels:
                labels[y] = len(labels)
                pending.append(y)
            output.append(labels[y])
    if len(labels) == len(perms[0]):
        return tuple(output)
    return None


def compare(group, prime, exponent, rank):
    k = prime ** exponent
    deficits = {s: k - cycle_count(s) for s in group}
    codes = set()
    for perms in product(group, repeat=rank):
        if sum(deficits[s] for s in perms) == k - 1:
            code = rooted_code(perms)
            if code is not None:
                codes.add(code)
    expected = prod((rank - 1) * prime ** j + 1 for j in range(exponent))
    if len(codes) != expected:
        raise AssertionError((k, rank, len(codes), expected))
    return len(codes)


if __name__ == "__main__":
    for rank, height in ((2, 1), (2, 2), (2, 3), (3, 2), (4, 2)):
        print("binary", 2 ** height, rank, compare(sylow_binary(height), 2, height, rank))
    for p in (3, 5):
        cyclic = [tuple((x + offset) % p for x in range(p)) for offset in range(p)]
        print("prime", p, 3, compare(cyclic, p, 1, 3))
