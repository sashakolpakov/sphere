"""Verify rank-zero promotion, based reconstruction and the whole first slice."""

from collections import Counter
from itertools import permutations, product
from math import factorial

from regina import engine as regina

from verify_fixed_group_six_return_counts import orbit_count
from verify_flag_origami_realization import flag_matchings
from verify_full_wreath_native_doubling import compose, cycles, group_order, inverse, triangulation
from verify_one_marked_symmetric_sheet import table, transport
from verify_prime_block_symmetric_monodromy import insert_melon


def promote(tri):
    rows = [list(range(12 * tri.size())), *map(list, flag_matchings(tri))]
    insert_melon(rows, 2, 0)
    return tuple(tuple(rows[i]) for i in (2, 1, 3))


def components(generators):
    remaining = set(range(len(generators[0])))
    result = []
    while remaining:
        root = min(remaining)
        mapping = transport(generators, generators, root, root)
        result.append(sorted(mapping))
        remaining.difference_update(mapping)
    return result


def same_retained_pair(source, target):
    left = sorted(components(source), key=len)
    right = sorted(components(target), key=len)
    return len(left) == len(right) and all(
        len(a) == len(b) and any(transport(source, target, a[0], j) is not None for j in b)
        for a, b in zip(left, right))


def recover(u, v, image_u):
    moves = (u, v, image_u)
    e, = (i for i, j in enumerate(v) if i == j)
    labels = transport(moves, (image_u, inverse(v), u), e, e)
    assert labels is not None and len(labels) == len(u)
    return tuple(labels[i] for i in range(len(u)))


def check_fixture(tri):
    u, v, x = promote(tri)
    ident = tuple(range(len(u)))
    assert same_retained_pair((u, v), table(tri, True)[:2])
    assert compose(x, x) == ident and compose(x, compose(v, x)) == inverse(v)
    assert recover(u, v, compose(x, compose(u, x))) == x
    encoded = triangulation((ident, u, v, x))
    assert encoded.isValid() and encoded.isSphere() == tri.isSphere()
    assert encoded.homology() == tri.homology()
    if len(u) <= 37:
        assert group_order((u, v, x)) == factorial(len(u))


def check_first_slice():
    u, v, _ = promote(regina.Example3.threeSphere())
    ident = tuple(range(len(u)))
    triples = [tuple(c) for c in cycles(v) if len(c) == 3]
    iv = inverse(v)
    inventory = Counter()
    accepted = set()
    spheres_by_fold_count = Counter()
    for order in permutations(range(4)):
        for phases in product(range(3), repeat=4):
            row = list(ident)
            for source, dest, offset in zip(triples, order, phases):
                target = triples[dest]
                for i, flag in enumerate(source):
                    row[flag] = target[(offset - i) % 3]
            x = tuple(row)
            assert compose(v, x) == compose(x, iv)
            score = sum(1 for p in (v, x, compose(iv, x)) for _ in cycles(p)) - len(u)
            planar = score == 2 * orbit_count((v, x))
            assert planar == (compose(x, x) == ident)
            inventory['all'] += 1
            if planar:
                inventory['planar'] += 1
                image_u = compose(x, compose(u, x))
                assert image_u not in accepted and recover(u, v, image_u) == x
                accepted.add(image_u)
                tri = triangulation((ident, u, v, x))
                if tri.isValid() and not tri.isIdeal() and tri.isSphere():
                    inventory['sphere'] += 1
                    spheres_by_fold_count[sum(i == j for i, j in enumerate(order))] += 1
    assert (inventory['all'], inventory['planar']) == (1944, 270)
    return dict(inventory), dict(sorted(spheres_by_fold_count.items()))


if __name__ == '__main__':
    examples = regina.Example3
    fixtures = (examples.threeSphere(), examples.lens(5, 2), examples.sphere(),
                examples.s2xs1(), examples.lens(3, 1), examples.lens(2, 1),
                examples.simplicialSphere(), examples.poincare())
    for fixture in fixtures:
        check_fixture(fixture)
    print('Verified retained pair, reconstruction and sphere recognition on', len(fixtures), 'fixtures')
    print('Full first slice and spheres by invariant face triples:', check_first_slice())
