"""Check the complete square-root action and the horizontal leaf equations."""

from itertools import product
from math import gcd


def cycles(mapping):
    unseen = set(range(len(mapping)))
    result = []
    while unseen:
        point = min(unseen)
        component = []
        while point in unseen:
            unseen.remove(point)
            component.append(point)
            point = mapping[point]
        result.append(component)
    return result


def matchings(sites):
    if not sites:
        yield {}
        return
    i = sites[0]
    for j in sites[1:]:
        rest = [s for s in sites[1:] if s != j]
        for small in matchings(rest):
            yield {i: j, j: i, **small}


def crosses(pairs):
    return any(i < k < j < l or k < i < l < j for i, j in pairs for k, l in pairs)


def check(blocks, length, stride, partner, offsets):
    size = blocks * length
    pairs = sorted((i, j) for i, j in partner.items() if i < j)
    p = [None] * size
    letter = [None] * size

    def site(block, phase):
        return (block + phase * blocks * stride) % size

    # The recorded word of L_j, after summing exponents of z, has one
    # occurrence of a pair generator. Conjugating powers of z affect neither
    # this sum nor the signed number of pair letters.
    for edge, ((i, j), offset) in enumerate(zip(pairs, offsets), start=1):
        for t in range(length):
            left, right = site(i, t), site(j, t + offset)
            p[left] = right
            p[right] = site(i, t + 1)
            letter[left] = (edge, 0)
            letter[right] = (-edge, 1)
    fixed = [i for i in range(blocks) if partner[i] == i]
    assert len(fixed) <= 1
    singleton = len(pairs) + 1
    for block in fixed:
        assert length % 2
        for t in range(length):
            point = site(block, t)
            p[point] = site(block, t + (length + 1) // 2)
            letter[point] = (singleton, 0)
    u = [p[p[i]] for i in range(size)]
    v = [p[(i - 1) % size] for i in range(size)]
    assert u == [(i + blocks * stride) % size for i in range(size)]
    assert all(u[v[i]] == v[u[i]] for i in range(size))
    paired = [i for i in range(size) if i % blocks not in fixed]
    assert all(letter[p[i]][0] == -letter[i][0] for i in paired)
    assert all(letter[p[i]][1] + letter[i][1] == 1 for i in paired)

    down = [partner[(i - 1) % blocks] for i in range(blocks)]
    components = cycles(down)
    assert (len(components) == len(pairs) + 1) == (not crosses(pairs))
    if crosses(pairs):
        return False
    if fixed:
        root = next(i for i, component in enumerate(components) if fixed[0] in component)
        components[0], components[root] = components[root], components[0]
    rows = []
    sum_displacements = 0
    total = 0
    for component in components:
        start = component[0]
        point = start
        walk = []
        weight = 0
        for block in component:
            assert point % blocks == block
            point = v[point]
            edge, central = letter[point]
            walk.append(edge)
            weight += central
        displacement = 0
        target = start
        while point != target:
            displacement += 1
            target = u[target]
            assert displacement < length
        sum_displacements += displacement
        total += len(component) + displacement
        rows.append((walk, weight - displacement))
    assert total <= 2 * size
    known = {}
    pending = rows[1:]
    while pending:
        for ix, (walk, base) in enumerate(pending):
            unknown = [edge for edge in walk if abs(edge) not in known]
            if len(unknown) != 1:
                continue
            edge = unknown[0]
            base += sum(
                known[abs(h)] * (1 if h > 0 else -1)
                for h in walk if abs(h) in known
            )
            known[abs(edge)] = -base if edge > 0 else base
            pending.pop(ix)
            break
        else:
            raise AssertionError("a nonroot leaf and its unique letter must remain")
    assert len(known) == len(pairs)
    if fixed:
        walk, base = rows[0]
        assert [h for h in walk if abs(h) not in known] == [singleton]
        exponent = -base - sum(
            known[abs(h)] * (1 if h > 0 else -1)
            for h in walk if abs(h) in known
        )
        assert exponent == sum_displacements - len(pairs)
        shift = pow(stride, -1, length) if length > 1 else 0
        assert (exponent - (length + 1) // 2 + shift) % length == 0
        can_fill = any((exponent - choice) % length == 0 for choice in (0, 1))
        assert can_fill == (stride % length in {2 % length, -2 % length})
        return can_fill
    return True


if __name__ == "__main__":
    tested = passed = 0
    for blocks, length in ((2, 1), (4, 1), (6, 1), (8, 1), (10, 1),
                           (4, 2), (4, 3), (4, 4), (4, 5), (6, 2), (6, 3)):
        for stride in range(1, length + 1):
            if gcd(stride, length) != 1:
                continue
            for partner in matchings(list(range(blocks))):
                for offsets in product(range(length), repeat=blocks // 2):
                    tested += 1
                    passed += check(blocks, length, stride, partner, offsets)
    print(f"Checked {tested} perfectly paired roots, including {passed} planar fillings.")
    tested = passed = 0
    for blocks, length in ((3, 1), (5, 1), (7, 1), (5, 3), (5, 5), (3, 7), (3, 9)):
        for stride in range(1, length + 1):
            if gcd(stride, length) != 1:
                continue
            for single in range(blocks):
                rest = [i for i in range(blocks) if i != single]
                for partner in matchings(rest):
                    partner[single] = single
                    for offsets in product(range(length), repeat=blocks // 2):
                        tested += 1
                        passed += check(blocks, length, stride, partner, offsets)
    print(f"Checked {tested} one-singleton roots, including {passed} horizontal fillings.")
