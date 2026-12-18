"""Read the two cycle families in one extended three-involution representation."""

from verify_detached_sextuple_returns import (
    add_returns, check_action, cyclic_reduce, cycles, detached, eliminate_short_rows, site, then,
)
from verify_pairing_triples_in_the_modular_count import word_class


def subgraph(registration, original, table):
    k = len(registration)
    e, r, t, labels = table
    j, b = then(r, t), then(r, e)
    old_j = then(original[1], original[2])
    vertices = cycles(b)
    at = {dart: v for v, vertex in enumerate(vertices) for dart in vertex}
    hub = next(f for f in cycles(then(original[1], original[0])) if 1 in f)
    origin = hub.index(1)
    hub = hub[origin:] + hub[:origin]
    junctions = [at[hub[0]]] + [at[hub[12*i+6]] for i in range(k)]
    occupied = set()
    branch_points = []
    interior = []
    roles = {}
    for i in range(k):
        def old(role, colour, sign):
            dart = 3 * site(role, i, registration) + colour
            return dart if sign > 0 else old_j[dart]

        stem = [old(17, 0, -1), old(1, 2, -1)]
        back = [old(22, 2, -1), old(1, 1, -1), 168*k + 14*i + 5,
                old(1, 0, -1), old(17, 2, -1), old(7, 2, -1)]
        arrow = [old(13, 2, 1)]
        branch = at[arrow[0]]
        branch_points.append(branch)
        assert at[stem[0]] == junctions[i+1] and at[j[stem[-1]]] == branch
        assert at[back[0]] == branch and at[j[back[-1]]] == junctions[i]
        assert at[j[arrow[-1]]] == junctions[registration[i]+1]
        for path, role in ((stem, "S"), (back, "N"), (arrow, "X")):
            roles[path[0]] = roles[j[path[-1]]] = role
            assert all(at[j[x]] == at[y] for x, y in zip(path, path[1:]))
            interior.extend(at[j[x]] for x in path[:-1])
            for dart in path:
                assert dart not in occupied and j[dart] not in occupied
                occupied.update((dart, j[dart]))
    all_vertices = interior + branch_points + junctions
    assert len(set(all_vertices)) == len(all_vertices)
    rotation = {}
    for v, vertex in enumerate(vertices):
        used = [d for d in vertex if d in occupied]
        if not used:
            continue
        if v in branch_points or v in junctions:
            actual = "".join(roles[d] for d in used)
            if v in branch_points:
                expected = "SNX"
            elif v == junctions[0]:
                expected = "N"
            elif v == junctions[-1]:
                expected = "SX"
            else:
                expected = "SXN"
            assert len(expected) == len(actual) and expected in actual * 2
        for i, dart in enumerate(used):
            rotation[dart] = used[(i+1) % len(used)]
    return rotation


def add_boundaries(table, rotation):
    e, r, t, labels = (list(row) for row in table)
    j = then(r, t)
    outgoing = {}
    incoming = {}
    for corner in sorted(rotation):
        first = len(r)
        outgoing[corner], incoming[corner] = first, first + 1
        r.extend((first + 1, r[corner]))
        r[corner] = first
        e.extend((None, None))
        t.extend((None, None))
        labels.extend((labels[corner], labels[corner]))
    for dart, next_corner in rotation.items():
        t[outgoing[dart]], t[incoming[j[dart]]] = incoming[j[dart]], outgoing[dart]
        e[incoming[dart]], e[outgoing[next_corner]] = outgoing[next_corner], incoming[dart]
    return e, r, t, labels


def check(registration):
    k = len(registration)
    original = detached(registration)
    source = add_returns(original, registration)
    e, r, t, labels = source
    rows = [cyclic_reduce(labels[d] for d in orbit) for orbit in cycles(then(t, e))]
    images, rest = eliminate_short_rows(max(labels), rows)
    assert not rest
    rename = {0: 0}
    for i in range(k):
        var = images[site(0, i, registration) + 1]
        rename[var], rename[-var] = i+1, -i-1

    rotation = subgraph(registration, original, source)
    final = add_boundaries(source, rotation)
    check_action(final)
    e2, r2, t2, labels2 = final
    assert len(r2) == 218*k
    actual = []
    for orbit in cycles(then(t2, e2)):
        if orbit[0] >= len(e):
            word = []
            for d in orbit:
                name = labels2[d]
                value = images[abs(name)] * (1 if name > 0 else -1)
                word.append(rename[value])
            actual.append(word_class(tuple(cyclic_reduce(word))))
    expected = []
    for perm in (registration, [(x+1) % k for x in registration]):
        expected.extend(word_class(tuple(i+1 for i in orb)) for orb in cycles(perm))
    assert sorted(actual) == sorted(expected * 2)


def check_shift_matching(f):
    m = len(f)
    assert f[0] == 0 and all(f[f[i]] == i for i in range(m))
    k = 2*m
    p = [0] * k
    for i in range(m):
        p[2*i], p[2*i+1] = 2*f[i]+1, 2*f[i]
    q = [(p[(i+1) % k]-1) % k for i in range(k)]
    ps = [(x+1) % k for x in p]
    assert len(cycles(then(p, q))) == 2 and ps[1] == 1
    rows = [[i+1 for i in orb] for perm in (p, ps, q) for orb in cycles(perm)]
    im, rest = eliminate_short_rows(k, rows)
    assert set(im) == {0} and not rest


if __name__ == "__main__":
    for perm in ([0], [1, 0], [1, 2, 0], [2, 0, 1], [3, 0, 4, 1, 2], [4, 6, 7, 8, 0, 1, 3, 5, 2]):
        check(perm)
    check_shift_matching([0, 3, 4, 1, 2])
    print("Verified both actual cycle families and the shifted-matching identity.")
