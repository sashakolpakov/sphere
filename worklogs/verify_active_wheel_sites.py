"""Check simultaneous suppression and the first-return encoding on active sites."""

from itertools import combinations, permutations
from random import Random

from verify_complementary_positive_systems import below, positive_group
from verify_fixed_paired_prefix_transfer import native_positive
from verify_four_phase_quartet_transfer import quartet
from verify_tree_shore_positive_cycles import compose, cycles, inverse
from verify_wheel_registration_counts import components


def restricted(p, sites):
    number = {i: j for j, i in enumerate(sites)}
    row = []
    for i in sites:
        j = p[i]
        while j not in number:
            j = p[j]
        row.append(number[j])
    return tuple(row)


def circuits(p, q):
    return cycles(compose(p, inverse(q)))


def is_plane(rows):
    faces = sum(len(circuits(p, q)) for p, q in combinations(rows, 2))
    return faces == len(rows[0]) + 2 * components(rows)


def deletable(rows):
    eligible = set()
    for p, q in combinations(rows, 2):
        for circle in circuits(p, q):
            shore = set(circle)
            eligible.update(i for i in circle if p[i] in shore)
    return eligible


def clock_order(a, c):
    for tail in permutations(range(1, len(a))):
        order = (0,) + tail
        clock = tuple(order[(order.index(i) + 1) % len(a)] for i in range(len(a)))
        if below(clock, a) and below(clock, c):
            return order
    raise AssertionError((a, c))


def check_native(rows, old_sites, rng):
    u, v, w = [restricted(row, old_sites) for row in rows]
    a, c = compose(v, inverse(u)), compose(w, inverse(u))
    size = len(u)
    order = clock_order(a, c)
    names = inverse(order)
    perm = list(range(size))
    rng.shuffle(perm)
    b = compose(u, perm)
    words = (b, compose(a, b), compose(c, b))
    large = list(range(len(rows[0])))
    for j, i in enumerate(old_sites):
        large[i] = old_sites[perm[j]]
    for row, expected in zip(rows, words):
        assert restricted(compose(row, large), old_sites) == expected
    group = positive_group(words)
    aa, bb, cc = (compose(names, compose(row, order)) for row in (a, b, c))
    back = tuple((i - 1) % size for i in range(size))
    native = native_positive(*quartet(back, aa, bb, cc))
    assert group.abelianisation() == native.homology()
    if positive_group(tuple(compose(row, large) for row in rows)).countGenerators() == 0:
        assert native.isSphere()
    if group.countGenerators() == 0:
        assert native.isSphere()
    return native.isSphere()


def verify():
    rng = Random(61935)
    anchors = masks = nonfixed = bad_controls = 0
    answers = []
    for n in range(3, 9):
        sites = tuple(range(n))
        native_at_size = 0
        for _ in range(280):
            rows = tuple(tuple(rng.sample(sites, n)) for _ in range(3))
            if not all(is_plane(triple) for triple in combinations((sites,) + rows, 3)):
                continue
            anchors += 1
            eligible = deletable(rows)
            for count in range(1, min(len(eligible), n - 2) + 1):
                for delete in combinations(sorted(eligible), count):
                    keep = tuple(i for i in sites if i not in delete)
                    short = tuple(restricted(row, keep) for row in rows)
                    assert is_plane(short)
                    masks += 1
                    nonfixed += any(all(row[i] != i for row in rows) for i in delete)
            for i in set(sites) - eligible:
                retained = tuple(j for j in sites if j != i)
                bad_controls += not is_plane(tuple(restricted(row, retained) for row in rows))
            retain = set(sites) - eligible
            target = min(n - 1, 4)
            if len(retain) <= target and native_at_size < 16:
                retained_count = target - len(retain)
                retain.update(rng.sample(sorted(eligible), retained_count))
                if 2 <= len(retain) <= 4:
                    answers.append(check_native(rows, tuple(sorted(retain)), rng))
                    native_at_size += 1
    assert nonfixed and bad_controls and 0 < sum(answers) < len(answers)
    print(f"{anchors} planar inputs, {masks} simultaneous restrictions, "
          f"{nonfixed} with a deleted site moved by all rows; "
          f"{bad_controls} noncofacial negative controls.")
    print(f"{len(answers)} active permutations compared to native tables, "
          f"including {sum(answers)} spheres.")


if __name__ == "__main__":
    verify()
