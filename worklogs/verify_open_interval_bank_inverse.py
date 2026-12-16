"""Recover monotone bank assignments from anonymous guard-prefix endpoints."""

from collections import Counter
from itertools import product
from random import Random


def make_record(assignment, banks, renamed):
    width = len(assignment)
    lows = list(range(banks, 0, -1))
    highs = list(range(2*banks + width, banks + width, -1))
    visits = []
    roles = []
    for bank in range(banks):
        data = [banks + 1 + i for i, dest in enumerate(assignment) if dest == bank]
        visits.extend([lows[bank], *data, highs[bank]])
        roles.extend(["lower", *["data"] * len(data), "upper"])
    pairs = []
    for x, y in zip(visits, visits[1:]):
        lo, hi = sorted((x, y))
        a, b = renamed[lo], renamed[hi-1]
        pairs.append((a,b) if x < y else (b,a))
    return roles, pairs, visits


def decode(roles, pairs):
    path = {}
    bank = -1
    for i, role in enumerate(roles):
        if role == "lower":
            bank += 1
        if role == "data":
            source, target = pairs[i-1][1], pairs[i][0]
            assert source not in path
            path[source] = (target, bank)
    heads = set(path) - {v for v,_ in path.values()}
    head, = heads
    word = []
    while head in path:
        head, bank = path[head]
        word.append(bank)
    assert len(word) == len(path)
    return tuple(word)


def check():
    rng = Random(38439)
    words = separated = 0
    for q, k in ((2,4),(3,5),(4,6),(5,6)):
        valid = 0
        for assignment in product(range(q), repeat=k):
            names = list(range(2*q+k+1))
            rng.shuffle(names)
            roles, pairs, visits = make_record(assignment,q,names)
            assert decode(roles,pairs) == assignment
            degree = Counter(x for pair in pairs for x in pair)
            assert degree == Counter({i:2 for i in names[1:-1]})
            if (assignment[0] != 0 and assignment[-1] != q-1
                    and all(x != y for x,y in zip(assignment,assignment[1:]))):
                assert all(abs(x-y)>1 for x,y in zip(visits,visits[1:]))
                valid += 1
            words += 1
        assert valid >= (q-2)**k
        separated += valid
    print(f"{words} anonymous assignments decoded; {separated} tests without empty intervals.")


if __name__ == "__main__":
    check()
