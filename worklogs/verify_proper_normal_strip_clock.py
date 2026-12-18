"""Verify a normally generating immersed boundary and the full native strip presentation."""

from verify_recurrent_ear_relative_presentations import simplify
from verify_two_stem_rotation_transfers import circuits, compose, inverse

A = (1, 2, 0, 4, 3, 5, 7, 6, 9, 8)
B = (9, 0, 3, 2, 5, 6, 4, 8, 7, 1)
W = (7, 3, 9, 5, 0, 8, 2, 4, 1, 6)
SPLITS = ((0, 7), (1, 8), (2, 9), (1, 3), (4, 7), (3, 5), (6, 9))
NEUTRAL = ((0, 6), (1, 2), (3, 8))


def owners(p):
    return {i: min(cycle) for cycle in circuits(p) for i in cycle}


def switch(row, i, j):
    result = list(row)
    result[i], result[j] = result[j], result[i]
    return tuple(result)


def check_splits():
    left, right = owners(A), owners(B)
    for cycle in circuits(W):
        for own in (left, right):
            assert len({own[i] for i in cycle}) == len(cycle)
    w = W
    for step, (i, j) in enumerate(SPLITS):
        assert owners(w)[i] == owners(w)[j]
        assert (left[i] != left[j] and right[i] != right[j]) == (step == 0)
        for own in left, right:
            old, new = own[j], own[i]
            for k in own:
                if own[k] == old:
                    own[k] = new
        w = tuple(j if v == i else i if v == j else v for v in w)
    assert w == tuple(range(10))


def base():
    t = compose(A, inverse(B))
    assert len(set(owners(t).values())) == 1
    for rot in A, B:
        assert sum(len(set(owners(g).values())) for g in (rot, W, compose(rot, W))) == 12
    f, g = compose(A, W), compose(B, W)
    states = [switch(A, 0, 1), A, f]
    labels = [int(i in (2, 6, 9)) for i in range(10)]
    for i, j in NEUTRAL:
        u, v = owners(f), owners(g)
        assert (u[i] == u[j]) != (v[i] == v[j])
        distinct = v if u[i] == u[j] else u
        change = labels[i] - labels[j]
        labels = [z + change * (distinct[k] == distinct[j]) for k, z in enumerate(labels)]
        f, g = switch(f, i, j), switch(g, i, j)
        states.append(f)
    assert owners(f)[4] == owners(f)[9] and owners(g)[4] == owners(g)[9]
    assert labels == [0, 0, 0, -1, 0, 0, 0, 0, -1, 1]
    states.append(switch(f, 4, 9))
    return t, states


def direct_elimination(copies):
    t, states = base()

    def splice(row):
        return tuple(10 * ((h + 1) % copies if j == 5 else h) + j
                     for h in range(copies) for j in row)

    t, states = splice(t), list(map(splice, states))
    n = len(t)
    assert len(set(owners(t).values())) == 1
    # Collapse the identity anchor and remove the full clock by its one return.
    rows = []
    for k, f in enumerate(states):
        for rotation in (f, compose(inverse(t), f)):
            rows.extend(tuple(k * n + i + 1 for i in cyc) for cyc in circuits(rotation))
        if k:
            delta = compose(inverse(states[k - 1]), f)
            for cycle in circuits(delta):
                rows.append(tuple(term for i in cycle for term in
                                  (k * n + i + 1, -((k - 1) * n + delta[i] + 1))))
    relations, remaining, _ = simplify(rows, range(1, n * len(states) + 1))
    assert not relations and not remaining


if __name__ == '__main__':
    check_splits()
    for copies in (1, 2, 3):
        direct_elimination(copies)
    print('Verified both genus-zero caps, the primitive return and the complete signed strip quotients.')
