"""Check the reference rank inequality and the quartet transposition estimate."""

from itertools import permutations
from random import Random

from verify_wheel_registration_counts import compose, cycles, rank


def orbits(rows):
    unseen = set(range(len(rows[0])))
    count = 0
    while unseen:
        stack = [unseen.pop()]
        count += 1
        while stack:
            i = stack.pop()
            for row in rows:
                j = row[i]
                if j in unseen:
                    unseen.remove(j)
                    stack.append(j)
    return count


def check_rank(rows, q):
    n = len(q)
    v = len(cycles(q))
    t = sum(n - len(cycles(row)) for row in rows) - (n - 1)
    total_orbits = twice_genus = 0
    vectors = []
    for row in rows:
        components = orbits((q, row))
        total_orbits += components
        faces = cycles(compose(row, q))
        genus_term = n + 2 * components - v - len(cycles(row)) - len(faces)
        assert genus_term >= 0 and genus_term % 2 == 0
        twice_genus += genus_term
        vectors.extend(sum(1 << i for i in face) for face in faces)
    delta = 2 * v - total_orbits + 1
    betti = n - rank(vectors)
    lower = delta + twice_genus - t
    assert delta >= 0 and lower <= betti
    return lower, betti


def quartets(m):
    n = 4 * m
    r = tuple(i ^ 1 for i in range(n))
    t = list(range(n))
    for start in range(0, n, 4):
        t[start] = start + 3
        t[start + 3] = (start + 4) % n
        t[start + 1], t[start + 2] = start + 2, start + 1
    return tuple(range(n)), r, tuple(t)


def check():
    rng = Random(17481)
    seen = sharp = positive = 0
    for n in range(2, 12):
        sites = tuple(range(n))
        for _ in range(380):
            rows = tuple(tuple(rng.sample(sites, n)) for _ in range(3))
            if orbits(rows) != 1:
                continue
            q = tuple(rng.sample(sites, n))
            lower, betti = check_rank(rows, q)
            seen += 1
            sharp += lower == betti
            positive += lower > 0
    assert positive and sharp
    print(f'{seen} transitive reference triples, {positive} positive obstructions, '
          f'{sharp} exact mod-two ranks.')

    for m in (1, 2):
        rows = quartets(m)
        n = 4 * m
        minimum = min(
            sum(n - len(cycles(compose(row, d))) for row in rows) - (n - 1)
            for d in permutations(range(n))
        )
        assert 2 * minimum >= m
        print(f'{m} quartets, minimum reference excess {minimum}.')


if __name__ == '__main__':
    check()
