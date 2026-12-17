"""Check the joint genus and common-piece inequality for triangle registrations."""

from collections import Counter
from itertools import chain, permutations
from random import Random


def orbits(actions):
    remaining = set(range(len(actions[0])))
    result = []
    while remaining:
        component = [remaining.pop()]
        for i in component:
            for action in actions:
                j = action[i]
                if j in remaining:
                    remaining.remove(j)
                    component.append(j)
        result.append(component)
    return result


def involutions(n):
    partial = list(range(n))

    def extend(unused):
        if not unused:
            yield tuple(partial)
            return
        head, *rest = unused
        yield from extend(rest)
        for k, item in enumerate(rest):
            partial[head], partial[item] = item, head
            yield from extend(rest[:k] + rest[k + 1:])
            partial[head], partial[item] = head, item

    yield from extend(list(range(n)))


def binary_rank(words):
    pivots = {}
    for word in words:
        value = 0
        for letter in word:
            value ^= 1 << letter
        while value and value.bit_length() in pivots:
            value ^= pivots[value.bit_length()]
        if value:
            pivots[value.bit_length()] = value
    return len(pivots)


def template(n):
    d = n // 3
    alpha, beta, short = (list(range(n)) for _ in range(3))
    for j in range(d):
        a, b = 3 * j, 3 * j + 1
        prev_b, prev_c = (a - 2) % n, (a - 1) % n
        alpha[a], alpha[prev_c], alpha[b] = prev_c, b, a
        beta[a], beta[prev_b], beta[prev_c] = prev_b, prev_c, a
        short[a], short[prev_c] = prev_c, a
    return alpha, beta, short


def verify(m):
    n = len(m)
    d = n // 3
    alpha, beta, short = template(n)
    pieces = orbits((short, m))
    e = sum(i < j for i, j in enumerate(m))
    h = sum(all(short[i] != i and m[i] != i for i in part) for part in pieces)
    assert len(pieces) == 2 * d - e + h
    components, genus, rows = [], [], []
    for rotation in (alpha, beta):
        count = len(orbits((rotation, m)))
        faces = orbits(([rotation[j] for j in m],))
        euler_defect = 2 * count - d + e - len(faces)
        assert euler_defect >= 0 and euler_defect % 2 == 0
        genus.append(euler_defect // 2)
        components.append(count)
        rows.extend([min(i, m[i]) for i in face if m[i] != i] for face in faces)
    betti = e - binary_rank(rows)
    excess = len(pieces) - sum(components) + 1
    assert excess >= 0 and excess + sum(genus) <= betti + 1
    return betti, excess, sum(genus)


def verify_arbitrary(m):
    n = len(m)
    d = n // 3
    alpha, beta, short = template(n)
    first_faces = orbits((m,))
    rows = first_faces.copy()
    components, genus = [], []
    for rotation in (alpha, beta):
        count = len(orbits((rotation, m)))
        other_faces = orbits(([rotation[j] for j in m],))
        euler_defect = 2 * count - d + n - len(first_faces) - len(other_faces)
        assert euler_defect >= 0 and euler_defect % 2 == 0
        genus.append(euler_defect // 2)
        components.append(count)
        rows.extend(other_faces)
    excess = len(orbits((short, m))) - sum(components) + 1
    betti = n - binary_rank(rows)
    assert 0 <= excess and excess + sum(genus) <= betti + 1
    return betti, excess, sum(genus)


def main():
    rng = Random(6089)
    for d in (1, 2, 3, 4, 5):
        n = 3 * d
        if d <= 3:
            samples = involutions(n)
        else:
            extras = []
            for _ in range(2000):
                supply = rng.sample(range(n), n)
                row = list(range(n))
                for j in range(rng.randrange(n // 2 + 1)):
                    u, v = supply[2 * j:2 * j + 2]
                    row[u], row[v] = v, u
                extras.append(row)
            samples = chain([list(range(n))], extras)
        profile = Counter(verify(m) for m in samples)
        sharp = sum(count for (b, k, g), count in profile.items() if k + g == b + 1)
        print(f'{n} flags: {sum(profile.values())} involutions, {sharp} sharp cases')
        if d <= 3:
            samples = permutations(range(n))
        else:
            samples = (rng.sample(range(n), n) for _ in range(2000))
        profile = Counter(verify_arbitrary(m) for m in samples)
        sharp = sum(count for (b, k, g), count in profile.items() if k + g == b + 1)
        print(f'{n} flags: {sum(profile.values())} permutations, {sharp} sharp cases')


if __name__ == '__main__':
    main()
