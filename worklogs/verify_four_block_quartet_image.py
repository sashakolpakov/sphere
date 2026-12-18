"""Verify the fixed wreath image in GAP and compare the native sphere tests."""

from itertools import permutations
from math import factorial
from random import Random
from subprocess import run

from verify_fixed_paired_prefix_transfer import fixed_prefixes, native_positive
from verify_four_phase_quartet_transfer import quartet
from verify_tree_shore_positive_cycles import cycles


def calibrate(row):
    old_size = len(row)
    a, c = fixed_prefixes(old_size // 4)
    size = old_size + 3
    names = [0, *range(2, old_size + 1)]

    def extend(perm):
        lifted = list(range(size))
        for i, j in enumerate(perm):
            lifted[names[i]] = names[j]
        return lifted

    a, b, c = map(extend, (a, row, c))
    a[:3] = [1, 2, 0]
    if sum(size - len(cycles(p)) for p in (a, b, c)) % 2 == 0:
        a[-2:] = a[-2:][::-1]
    back = tuple((i - 1) % size for i in range(size))
    return quartet(back, a, b, c), (a, b, c), names


def gap_row(row):
    return "PermList(" + str([i + 1 for i in row]) + ")"


def verify():
    rng = Random(4971)
    rows = list(permutations(range(4)))
    for n in (2, 3, 4):
        old = list(range(4 * n))
        rows.append(tuple(old))
        for _ in range(3):
            rng.shuffle(old)
            rows.append(tuple(old))

    commands = []
    expected = []
    passed = 0
    for old in rows:
        (r, t, q), (a, _, _), names = calibrate(old)
        size = len(a)
        back = {j: i for i, j in enumerate(names)}
        assert tuple(back[q[4 * j + 1] // 4] for j in names) == old
        assert [tuple(v) for v in cycles(a) if len(v) == 3] == [(0, 1, 2)]
        old_r, old_t = fixed_prefixes(len(old) // 4)
        old_passes = native_positive(old_r, old_t, old).isSphere()
        assert native_positive(r, t, q).isSphere() == old_passes
        passed += old_passes
        generators = ",".join(map(gap_row, (r, t, q)))
        commands.append(f'Print(Size(Group({generators})), "\\n");')
        expected.append(4 * factorial(size) ** 4)

    proc = run(["gap", "-q", "-b", "-x", "512"], text=True,
               input="\n".join(commands + ["QUIT;"]), capture_output=True, check=True)
    assert [int(order) for order in proc.stdout.split()] == expected, proc.stderr
    assert 0 < passed < len(rows)
    print(f"{len(rows)} full wreath group orders, {passed} passing native comparisons "
          f"and {len(rows) - passed} failing native comparisons.")


if __name__ == "__main__":
    verify()
