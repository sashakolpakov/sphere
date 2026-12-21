"""Check continued folding for arbitrary rank, including both endpoints shared."""

from functools import cache
from itertools import combinations, permutations
from random import Random

from verify_commutator_comparison import move
from verify_residue_complements import cycles
from verify_seven_site_lifts import prod
from verify_signed_dual_pair import count, cycle_names
from verify_twin_tour import orb


def plane(a, t):
    return count(a) + count(t) + count(prod(t, a)) == len(t) + 2 * len(orb(a, t))


def pairs(t):
    for row in cycles(t):
        yield from combinations(row, 2)


def complete(a, b, t):
    # The terminal fold must have one lift of every target edge.
    x, y = [list(cycle_names(p)) for p in (a, b)]
    while True:
        for i, j in pairs(t):
            if (x[i] == x[j]) == (y[i] == y[j]):
                continue
            z = y if x[i] == x[j] else x
            z[:] = [z[i] if k == z[j] else k for k in z]
            break
        else:
            return all(x[i] == x[j] and y[i] == y[j] for i, j in pairs(t))


stats = [0] * 4


@cache
def verify(a, b, t):
    assert plane(a, t) and plane(b, t) and complete(a, b, t)
    stats[0] += 1
    assert len(orb(a, b)) == len(orb(a, b, t))
    if len(orb(a, b)) > 1:
        stats[3] += 1
    x, y = cycle_names(a), cycle_names(b)
    hits = 0
    for i, j in pairs(t):
        s = (x[i] == x[j]) + (y[i] == y[j])
        if not s:
            continue
        stats[s] += 1
        hits += 1
        w = move(len(t), i, j)
        at, bt, tt = prod(w, a), prod(w, b), prod(t, w)
        assert count(tt) == count(t) + 1
        for original, new in ((a, at), (b, bt)):
            assert prod(t, original) == prod(tt, new)
            assert len(orb(new, tt)) == len(orb(original, t)) + (
                count(new) > count(original)
            )
        verify(at, bt, tt)
    assert hits or count(t) == len(t)


def main():
    rng = Random(57022)
    for n in range(2, 9):

        def random_perm(n=n):
            return tuple(rng.sample(range(n), n))

        trials = (
            permutations(range(n)) if n <= 4 else [random_perm() for _ in range(170)]
        )
        for t in trials:
            bank = [
                a
                for a in (
                    permutations(range(n))
                    if n <= 4
                    else (random_perm() for _ in range(7))
                )
                if plane(a, t)
            ]
            for a in bank:
                for b in bank:
                    if complete(a, b, t):
                        verify(a, b, t)
        verify(
            tuple(range(1, n)) + (0,),
            tuple(range(1, n)) + (0,),
            (n - 1,) + tuple(range(n - 1)),
        )
    print("States, mixed moves, double splits, disconnected states", stats)
    assert min(stats) > 0


if __name__ == "__main__":
    main()
