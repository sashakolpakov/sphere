"""Check inverse template multiplicities against all switches and Euler characteristic."""
import random
from collections import Counter
from itertools import product

from invert_plane_pairing_presentation import planar_realizations, reference_table, rotation_at_bits
from verify_growing_common_power_roots import cycles
from verify_odd_central_pairing_certificate import quartet_rows
from verify_plane_edge_pairing_commutator_transfer import edge_pairings, small_plane_maps


def is_plane(a, c):
    seen = {0}
    todo = [0]
    for i in todo:
        for j in (a[i], c[i]):
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return (len(seen) == len(a)
            and len(cycles(a)) + len(cycles(tuple(a[j] for j in c))) == 2 + len(c)//2)


def check_template(rows, required):
    a, c, owner = reference_table(rows)
    m = len(c) // 4
    expected = sum(is_plane(rotation_at_bits(a, c, owner, bits), c)
                   for bits in product((0, 1), repeat=m))
    count, witness = planar_realizations(rows)
    assert count == expected
    if required:
        assert count > 0
    if witness:
        r, c, h = witness
        assert is_plane(r, c)
        predecessors = [0] * len(r)
        for i, j in enumerate(r):
            predecessors[j] = i
        labels = [s for row in rows for x, _ in row for s in (-x, x)]
        medial = Counter(tuple(sorted((labels[i], labels[j]))) for i, j in enumerate(r))
        whitehead = Counter()
        for row in rows:
            letters = tuple(x for pair in row for x in pair)
            for x, y in zip(letters, letters[1:] + letters[:1]):
                whitehead[tuple(sorted((-x, y)))] += 1
        assert whitehead == medial
        t = 0
        for row in rows:
            start = t
            for left, right in row:
                d = 2*t
                assert (-labels[d], labels[predecessors[d]]) == (left, right)
                t += 1
                nxt = start if t == start + len(row) else t
                assert h[r[h[predecessors[d]]]] == 2*nxt
    return bool(count)


def random_template(m, rng):
    left = list(range(1, m + 1)) * 2
    right = left[:]
    rng.shuffle(left)
    rng.shuffle(right)
    rows = [[]]
    for u, v in zip(left, right):
        if rows[-1] and rng.randrange(3) == 0:
            rows.append([])
        rows[-1].append((rng.choice((-u, u)), rng.choice((-v, v))))
    return rows


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--edges", type=int, choices=(2, 4, 6), default=4)
    for n, maps in small_plane_maps(parser.parse_args().edges):
        c = tuple(i ^ 1 for i in range(n))
        hs = tuple(edge_pairings(c))
        tested = set()
        for a in maps:
            for h in hs:
                template = tuple(tuple(zip(w[::2], w[1::2])) for w in quartet_rows(a, c, h))
                if template not in tested:
                    check_template(template, True)
                    tested.add(template)
        print(n//2, "edges,", len(maps)*len(hs), "inputs,", len(tested),
              "distinct named templates checked", flush=True)
    rng = random.Random(73)
    positives = sum(check_template(random_template(m, rng), False)
                    for m in range(1, 9) for _ in range(125))
    print(positives, "of 1000 random input templates had a planar realization")
