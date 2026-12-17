"""Check the alternating-prism criterion against the native return group."""

from collections import Counter
from itertools import permutations

from verify_clock_cycle_substitution import cycles
from verify_matching_conjugates_on_six_site_faces import graph_group
from verify_refined_return_face_access import Components
from verify_simultaneous_cube_insertions import material


def involutions(n):
    r = [i ^ 1 for i in range(n)]
    s = [(i + (1 if i % 2 else -1)) % n for i in range(n)]
    return r, s


def permutations_on_darts(pi, right, left):
    n = len(pi)
    u, s, v = ([-1] * (6 * n) for _ in range(3))
    for i in range(n):
        for lane, step in enumerate((range(n), right, left)):
            a, b = 6 * i + 3 + lane, 6 * step[i] + lane
            s[a], s[b] = b, a
            a, b = 6 * i + lane, 6 * pi[i] + 3 + lane
            v[a], v[b] = b, a
            u[6 * i + lane] = 6 * i + (lane + 1) % 3
            u[6 * i + 3 + lane] = 6 * i + 3 + (lane - 1) % 3
    return s, u, v


def sector(pi, matching):
    components = Components(range(len(pi)))
    for i, j in enumerate(pi):
        components.join(i, j)
        components.join(i, matching[i])
    vertices = len(cycles(pi))
    count = len({components.find(i) for i in range(len(pi))})
    faces = len(cycles([matching[j] for j in pi]))
    genus = (2 * count - vertices + len(pi) // 2 - faces) // 2
    return count, genus


def criterion(pi, right, left):
    kr, gr = sector(pi, right)
    ks, gs = sector(pi, left)
    if gr + gs:
        return False
    parts = cycles(pi)
    excess = len(parts) + 1 - kr - ks
    assert excess >= 0
    if excess != 1:
        return excess == 0
    # Off the unique cycle the signed flow is zero. Around the cycle every
    # nonzero flow coordinate is the same winding, up to the edge orientation.
    winding = max(abs(sum(1 - 2 * (i % 2) for i in part)) for part in parts)
    return winding == 1


def main():
    for n in (2, 4, 6):
        right, left = involutions(n)
        result = Counter()
        for pi in permutations(range(n)):
            s, u, v = permutations_on_darts(pi, right, left)
            expected = criterion(pi, right, left)
            group = graph_group(s, u, v)
            group.simplify()
            if expected:
                assert group.countGenerators() == 0
            else:
                assert not group.abelianisation().isTrivial()
            if n <= 4:
                assert material((s, u, v)).isSphere() == expected
            result[expected] += 1
        print(n, dict(sorted(result.items())))


if __name__ == '__main__':
    main()
