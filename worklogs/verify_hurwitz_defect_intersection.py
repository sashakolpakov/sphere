"""Check the three-branch Hurwitz defect intersection convention.

Dependencies: Python 3 standard library only. Run directly; no input or output
files are required. All permutations on an isolated alphabet of size at most
six are checked. This finite check supplements the all-size ribbon proof.

Sheet rotations are (A, Z, B); branch rotations follow the monodromy cycles.
Reversing every rotation reverses all intersection signs. Reversing only the
sheet rotations describes a different ribbon surface and is not a valid
calibration of the same branched cover.
"""

from itertools import permutations


def cycles(perm):
    seen = set()
    answer = []
    for start in range(len(perm)):
        if start in seen:
            continue
        cycle = []
        current = start
        while current not in seen:
            seen.add(current)
            cycle.append(current)
            current = perm[current]
        answer.append(cycle)
    return answer


def compose(left, right):
    return [left[right[index]] for index in range(len(left))]


def inverse(perm):
    result = [0] * len(perm)
    for index, value in enumerate(perm):
        result[value] = index
    return result


def local_twice(first, second, order):
    return sum(first[a] * second[b] - second[a] * first[b]
               for index, a in enumerate(order) for b in order[index + 1:])


def cycle_basis(y_cycles, z_cycles, sites):
    y_owner = {site: ('Y', index) for index, cycle in enumerate(y_cycles) for site in cycle}
    z_owner = {site: ('Z', index) for index, cycle in enumerate(z_cycles) for site in cycle}
    forest = {}
    output = []
    for site in sites:
        start, target = y_owner[site], z_owner[site]
        forest.setdefault(start, [])
        forest.setdefault(target, [])
        stack = [(target, [])]
        seen = set()
        found = None
        while stack:
            vertex, path = stack.pop()
            if vertex == start:
                found = path
                break
            if vertex in seen:
                continue
            seen.add(vertex)
            for neighbour, edge in forest[vertex]:
                if neighbour not in seen:
                    sign = 1 if vertex[0] == 'Y' else -1
                    stack.append((neighbour, path + [(edge, sign)]))
        if found is None:
            forest[start].append((target, site))
            forest[target].append((start, site))
        else:
            vector = {value: 0 for value in sites}
            vector[site] = 1
            for edge, sign in found:
                vector[edge] = sign
            output.append(vector)
    return output


def lift_old(flow, degree):
    return {(role, index): (flow.get(index, 0) if role == 'B' else -flow.get(index, 0) if role == 'Z' else 0)
            for role in ('A', 'B', 'Z') for index in range(degree)}


def lift_new(flow, y, degree, sites):
    y_inverse = inverse(y)
    result = {(role, index): 0 for role in ('A', 'B', 'Z') for index in range(degree)}
    for site in sites:
        value = flow[y_inverse[site]]
        predecessor = (site - 1) % degree
        result['A', predecessor] += value
        result['A', site] -= value
        result['B', site] += value
        result['Z', predecessor] -= value
    return result


def intersection(first, second, rotations, degree):
    total = 0
    for index in range(degree):
        order = [(role, index) for role in ('A', 'Z', 'B')]
        assert sum(first[halfedge] for halfedge in order) == 0
        assert sum(second[halfedge] for halfedge in order) == 0
        total += local_twice(first, second, order)
    for role, perm in rotations.items():
        for cycle in cycles(perm):
            order = [(role, index) for index in cycle]
            assert sum(first[halfedge] for halfedge in order) == 0
            assert sum(second[halfedge] for halfedge in order) == 0
            # Reversing every halfedge sign at a branch vertex leaves its bilinear term unchanged.
            total += local_twice(first, second, order)
    assert total % 2 == 0
    return total // 2


def boundary_count(rotations, degree):
    rotation = {}
    for index in range(degree):
        roles = ('A', 'Z', 'B')
        for position, role in enumerate(roles):
            rotation['sheet', role, index] = ('sheet', roles[(position + 1) % 3], index)
    for role, perm in rotations.items():
        for index in range(degree):
            rotation['branch', role, index] = ('branch', role, perm[index])
    boundary = {}
    for shore, role, index in rotation:
        other_shore = 'branch' if shore == 'sheet' else 'sheet'
        boundary[shore, role, index] = rotation[other_shore, role, index]
    seen = set()
    count = 0
    for start in boundary:
        if start in seen:
            continue
        count += 1
        current = start
        while current not in seen:
            seen.add(current)
            current = boundary[current]
    return count


def difference_cycles(y, degree, sites):
    """Return the short cycles P_j, including fixed-point four-edge cycles."""
    result = []
    for site in sites:
        unit = {value: int(value == site) for value in sites}
        old = lift_old(unit, degree)
        new = lift_new(unit, y, degree, sites)
        difference = {edge: new[edge] - old[edge] for edge in old}

        target = y[site]
        preceding = (target - 1) % degree
        expected = dict.fromkeys(old, 0)
        expected['A', preceding] += 1
        expected['A', target] -= 1
        expected['B', target] += 1
        expected['B', site] -= 1
        expected['Z', site] += 1
        expected['Z', preceding] -= 1
        assert difference == expected
        assert sum(bool(value) for value in difference.values()) == (
            4 if target == site else 6
        )

        # Q_j = A'_preceding - A'_site + Z_site - Z_preceding.
        # A'_i pulls back along the actual B access path:
        # B_i - B_Y(i) + A_Y(i).  This retains its nontrivial B segment.
        pulled_top = dict.fromkeys(old, 0)
        for index, sign in ((preceding, 1), (site, -1)):
            pulled_top['B', index] += sign
            pulled_top['B', y[index]] -= sign
            pulled_top['A', y[index]] += sign
        pulled_top['Z', site] += 1
        pulled_top['Z', preceding] -= 1
        assert pulled_top == difference
        result.append(difference)
    return result


def assert_noncrossing_pairs(order):
    """Check curve germs in one actual vertex disk, with band banks split."""
    positions = {}
    for index, curve in enumerate(order):
        positions.setdefault(curve, []).append(index)
    assert all(len(pair) == 2 for pair in positions.values())
    for first, first_pair in positions.items():
        left, right = first_pair
        for second, second_pair in positions.items():
            if first < second:
                assert sum(left < position < right for position in second_pair) != 1


def check_difference_banks(y, z, degree, sites):
    """Check simultaneous simple disjoint representatives of all P_j.

    A and Z bands have one curve lane each.  A nonfixed B_j band has
    two lanes: P_j and P_(Y^-1 j).  Their order reverses at the other
    end of the oriented band.  Every disk pairing must be noncrossing.
    """
    y_inverse = inverse(y)
    sheet_lanes = {(role, index): [] for role in ('A', 'B', 'Z')
                   for index in range(degree)}
    for site in sites:
        target = y[site]
        preceding = (target - 1) % degree
        for role, index in (('A', preceding), ('A', target),
                            ('Z', preceding), ('Z', site)):
            sheet_lanes[role, index].append(site)
    for site in sites:
        if y[site] != site:
            sheet_lanes['B', site] = [site, y_inverse[site]]

    for index in range(degree):
        order = []
        for role in ('A', 'Z', 'B'):
            order.extend(sheet_lanes[role, index])
        assert_noncrossing_pairs(order)

    c = [(index + 1) % degree for index in range(degree)]
    for role, perm in (('A', c), ('B', y), ('Z', z)):
        for cycle in cycles(perm):
            order = []
            for index in cycle:
                order.extend(reversed(sheet_lanes[role, index]))
            assert_noncrossing_pairs(order)


def check_width(width):
    degree = 2 * width + 1
    sites = list(range(1, 2 * width, 2))
    c = [(index + 1) % degree for index in range(degree)]
    checks = 0
    positive_defect = 0
    difference_checks = 0
    for values in permutations(sites):
        y = list(range(degree))
        for site, value in zip(sites, values):
            y[site] = value
        z = compose(inverse(y), c)
        rotations = {'A': c, 'B': y, 'Z': z}
        assert boundary_count(rotations, degree) == 1
        short_cycles = difference_cycles(y, degree, sites)
        check_difference_banks(y, z, degree, sites)
        for first in short_cycles:
            for second in short_cycles:
                assert intersection(first, second, rotations, degree) == 0
                difference_checks += 1

        # Both top rotations have the same consecutive pair
        # (Y(j)-1, j), so Q_j is also an outer top-defect meridian.
        top_a = compose(compose(inverse(y), c), y)
        shifted_y = compose(compose(inverse(c), y), c)
        top_boundary = compose(shifted_y, z)
        for site in sites:
            preceding = (y[site] - 1) % degree
            assert top_a[preceding] == top_boundary[preceding] == site
            assert shifted_y[site] == site

        basis = cycle_basis(cycles(y), cycles(z), sites)
        if basis:
            positive_defect += 1
        for first in basis:
            for short_cycle in short_cycles:
                assert intersection(lift_old(first, degree), short_cycle,
                                    rotations, degree) == 0
            for second in basis:
                old_first = lift_old(first, degree)
                old_second = lift_old(second, degree)
                new_first = lift_new(first, y, degree, sites)
                new_second = lift_new(second, y, degree, sites)
                omega = intersection(old_first, old_second, rotations, degree)
                assert intersection(old_first, new_second, rotations, degree) == omega
                assert intersection(new_first, new_second, rotations, degree) == omega
                checks += 1
    print({'width': width, 'positive_defect_permutations': positive_defect,
           'basis_pairs': checks, 'difference_pairs': difference_checks,
           'ribbon_banks': 'pass', 'status': 'pass'})


def main():
    # Theta-spine calibration: equal cyclic orders give intersection +1.
    first = {0: 1, 1: -1, 2: 0}
    second = {0: 0, 1: 1, 2: -1}
    assert local_twice(first, second, [0, 1, 2]) == 1
    assert local_twice(first, second, [2, 1, 0]) == -1
    print('Calibration: two equal theta-vertex orders give intersection +1.')
    for width in range(2, 7):
        check_width(width)


if __name__ == '__main__':
    main()
