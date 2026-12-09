"""Compare the corner-word sphere test and the registration product to Regina."""

from itertools import permutations, product
from random import Random

import regina

from verify_planar_anchor_schreier_lifts import connected_planar, relative, sphere
from verify_two_planar_pages import cycles


def potential_group(a, d):
    """Consecutive dart pairs form J. The first pair has potential one."""
    group = regina.GroupPresentation(len(a) // 2 - 1)
    for cycle in cycles(relative(a, d)):
        relator = regina.GroupExpression()
        for dart in cycle:
            for edge, sign in ((a[dart] // 2, 1), (dart // 2, -1)):
                if edge:
                    relator.addTermLast(edge - 1, sign)
        group.addRelation(relator)
    group.simplify()
    return group


def splice(left, right, source, target):
    right_start = len(left)
    row = list(left) + [right_start + p for p in right]
    before_target = right_start + right.index(target)
    row[source], row[before_target] = row[before_target], row[source]
    return tuple(row)


def check():
    rng = Random(5043)
    approved = []
    total = 0
    for m in (1, 2, 3):
        identity = tuple(range(2 * m))
        pairing = tuple(p ^ 1 for p in identity)
        maps = [s for s in permutations(identity) if connected_planar((identity, pairing, s))]
        candidates = (product(maps, repeat=2) if m < 3 else
                      ((rng.choice(maps), rng.choice(maps)) for _ in range(2000)))
        for a, d in candidates:
            rows = (identity, pairing, a, d)
            group = potential_group(a, d)
            if sphere(rows):
                assert group.countGenerators() == 0, rows
                approved.append((a, d))
            else:
                # All negative cases in this check have an abelian obstruction.
                assert not group.abelianisation().isTrivial(), rows
            total += 1
    print(f"{total} pairs checked, including {len(approved)} sphere registrations")
    for _ in range(150):
        a1, d1 = rng.choice(approved)
        a2, d2 = rng.choice(approved)
        u, v = rng.randrange(len(a1)), rng.randrange(len(a2))
        a, d = splice(a1, a2, u, v), splice(d1, d2, u, v)
        identity = tuple(range(len(a)))
        pairing = tuple(p ^ 1 for p in identity)
        assert all(connected_planar((identity, pairing, s)) for s in (a, d))
        assert potential_group(a, d).countGenerators() == 0
        assert sphere((identity, pairing, a, d))
    print("150 rooted products recognized as spheres")


if __name__ == "__main__":
    check()
