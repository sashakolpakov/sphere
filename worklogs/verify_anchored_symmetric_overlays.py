"""Prime symmetric sphere examples with two long conjugates and six hard profiles."""

from collections import Counter
from math import isqrt


def compose(a, b):
    return [a[i] for i in b]


def inverse(a):
    result = [0] * len(a)
    for i, target in enumerate(a):
        result[target] = i
    return result


def orbits(*actions):
    unseen = set(range(len(actions[0])))
    components = []
    while unseen:
        vertices = [unseen.pop()]
        for i in vertices:
            for action in actions:
                j = action[i]
                if j in unseen:
                    unseen.remove(j)
                    vertices.append(j)
        components.append(vertices)
    return components


def plane(a, b):
    return (len(orbits(a)) + len(orbits(b)) + len(orbits(compose(inverse(a), b)))
            == len(a) + 2 * len(orbits(a, b)))


def family(p, additional_shifts):
    k = (p - 2) // 11
    assert k >= 3
    u, v, x = (list(range(p)) for _ in range(3))

    def join(i, j):
        assert x[i] == i and x[j] == j
        x[i], x[j] = j, i

    def right(j):
        return 5 + j % 2

    for j in range(k):
        left = 11 - right(j)
        shift = int(0 < j < k - 1 and (j % 3 == 1 or j in additional_shifts))
        for pos in range(11):
            v[11 * j + pos] = 11 * j + (pos + 1) % 11
            u[11 * j + pos] = 11 * j + (left - 1 + shift - pos) % 11
        if j + 1 < k:
            for pos in range(right(j)):
                join(11 * j + left + pos, 11 * (j + 1) + right(j) - 1 - pos)
    ends = [i for i in range(11 * k) if x[i] == i]
    root = 11 * k
    v[root], v[root + 1] = root + 1, root
    join(ends.pop(), root)
    for j in range(root + 2, p):
        join(root + 1 if j == root + 2 else ends.pop(), j)
    return u, v, x


def match_size(marked):
    # Runs of consecutive marked edges on a cycle contribute ceil(length/2).
    if all(marked):
        return len(marked) // 2
    cut = marked.index(False)
    length = total = 0
    for flag in marked[cut + 1:] + marked[:cut + 1]:
        if flag:
            length += 1
        else:
            total += (length + 1) // 2
            length = 0
    return total


def hard_counts(rows):
    p = len(rows[0])
    result = []
    for a in range(4):
        for b in range(a):
            clockwise = compose(inverse(rows[b]), rows[a])
            seen = set()
            residues = Counter()
            for start in range(p):
                if start in seen:
                    continue
                marked, site = [], start
                while site not in seen:
                    seen.add(site)
                    following = clockwise[site]
                    for c, launch in ((a, site), (b, following)):
                        marked.append(any(k not in (a, b) and rows[k][launch] == rows[c][launch]
                                          for k in range(4)))
                    site = following
                length = len(marked) // 2 - match_size(marked)
                if length >= 2:
                    residues[length] += 1
            result.append(residues)
    return result


def main():
    count = 0
    for p in range(79, 800):
        if any(p % i == 0 for i in range(2, isqrt(p) + 1)):
            continue
        k = (p - 2) // 11
        optional = [j for j in range(1, k - 1) if j % 6 == 5]
        for extra in (set(), set(optional), set(optional[::2])):
            u, v, x = family(p, extra)
            assert plane(v, x) and plane(u, v) and len(orbits(v, x)) == 1
            assert sorted(map(len, orbits(v))).count(2) == 1
            labels = {site: j for j, c in enumerate(orbits(v)) for site in c}
            exits = []
            for row in (u, v):
                conjugate = compose(x, compose(row, x))
                exits.append(sum(labels[j] != labels[i] for i, j in enumerate(conjugate)))
            assert exits[0] >= 2 * ((k - 2) // 3) and exits[1] >= 2 * (k - 2)
            hard = hard_counts((list(range(p)), u, v, x))
            assert min(max(profile.values()) for profile in hard) >= max(1, (k - 2) // 6)
            swapped_conjugate = compose(u, compose(v, u))
            assert swapped_conjugate == inverse(v)
            common = orbits(v, swapped_conjugate)
            assert len(common) == len(orbits(v, u))
            assert len(orbits(x, v, swapped_conjugate)) == 1
            count += 1
    print(f'{count} prime templates passed the planar, long-arrow and residual multiplicity checks')


if __name__ == '__main__':
    main()
