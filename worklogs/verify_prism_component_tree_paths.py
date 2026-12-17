"""Verify the open prism paths and the native group after component-tree gauging."""

from random import Random

from regina import engine as regina
from verify_full_wreath_native_doubling import compose, inverse, triangulation
from verify_single_disk_prism_matching_words import (
    cycles, disk_chart, group_from_words, signed_words,
)


def cut_chart(matching):
    size = len(matching)
    r, edges, through, labels, old, caps, ports = disk_chart(matching, split=True)
    width = 3 * (size + 4)
    left, upper = [], []
    for site in range(size):
        free = 11 + 3 * site
        a, b = 3 * (free - 1) + 2, 3 * (3 * width + free - 3) + 2
        assert caps[a] == b and caps[b] == a
        caps[a], caps[b] = a, b
        left.append(a)
        upper.append(b)
    return r, edges, through, labels, old, caps, (*ports, *left, *upper)


def component_disks(size):
    # Positions are role * size + site, with roles x,X,y,Y,z,Z,L,U.
    indices = []
    for i in range(size):
        row = [i, 4*size+i, size+i, 6*size+i, 5*size+i, 2*size+i]
        if i + 1 < size:
            row.extend([3*size+i+1, 7*size+i+1])
        indices.append(row)
    return [[3*size, 7*size], *indices]


def native_table(edges, through, caps):
    darts = len(through)
    # The earlier registration is p=a q on the even slots.
    p = [3*(j//3)+(j+1)%3 for j in through]
    k = tuple(6*(i//6)+(i+1)%6 for i in range(2*darts))
    e = tuple(2*(edges[i//2] if i%2 == 0 else caps[i//2])+i%2
              for i in range(2*darts))
    root = tuple(2*(p[i//2] if i%2 == 0 else through[i//2])+i%2
                 for i in range(2*darts))
    return tuple(range(2*darts)), k, e, root


def normalize_cycle(seq):
    start = seq.index(min(seq))
    return tuple(seq[start:] + seq[:start])


def ordinary_check(table, ports, expected_disks=None):
    identity, rotation, edges, _ = table
    face = compose(inverse(rotation), edges)
    parent = list(identity)

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in identity:
        for j in (rotation[i], edges[i]):
            parent[find(i)] = find(j)
    components = len({find(i) for i in identity})
    assert sum(sum(1 for _ in cycles(v)) for v in (rotation, edges, face)) == len(identity) + 2*components
    if expected_disks is not None:
        named = {2*port+1: i for i, port in enumerate(ports)}
        actual = [[named[i] for i in orbit if i in named] for orbit in cycles(face)]
        assert {normalize_cycle(row) for row in actual if row} == {
            normalize_cycle(row) for row in expected_disks}
        assert components == len(expected_disks)
    return components


def paths(caps, through, labels, ports):
    index = {port: i for i, port in enumerate(ports)}
    result = {}
    for i, start in enumerate(ports):
        j = start
        letters = []
        while True:
            if labels[j]:
                letters.append(labels[j])
            j = through[j]
            if j in index:
                break
            assert caps[j] != j
            j = caps[j]
        result[i] = index[j], letters
    return result


def word(letters):
    result = regina.GroupExpression()
    for letter in letters:
        result.addTermLast(abs(letter)-1, 1 if letter > 0 else -1)
    return result


def raw_free_check(n, size, matching, rows, arrows):
    raw = regina.GroupPresentation(n)
    for row in rows:
        raw.addRelation(word(row))
    change = raw.simplify()
    assert raw.countGenerators() == 2*size and raw.countRelations() == 0
    free = []
    for role in (0, 6):
        for i in range(size):
            free.append(arrows[role*size+i][1])
    for i, j in enumerate(matching):
        expected = (
            (0, size+j, free[i]),
            (2, 3*size+j, free[i]+free[size+j]),
            (4, 5*size+i, free[i]+free[j]),
            (6, 7*size+i, free[size+i]),
        )
        for role, target, reading in expected:
            actual_target, actual = arrows[role*size+i]
            assert actual_target == target
            difference = [*actual, *(-x for x in reversed(reading))]
            reduced = change.evaluate(word(difference))
            reduced.simplify()
            assert reduced.countTerms() == 0


def abstract_group(matching, added_caps):
    size = len(matching)
    words = {}
    native = list(range(8*size))
    for i, j in enumerate(matching):
        for a, b, w in (
            (i, size+j, [i+1]),
            (2*size+i, 3*size+j, [i+1]),
            (4*size+i, 5*size+i, [i+1, j+1]),
            (6*size+i, 7*size+i, []),
        ):
            native[a], native[b] = b, a
            words[a], words[b] = w, [-x for x in reversed(w)]
    match = list(range(8*size))
    for a, b in added_caps:
        match[a], match[b] = b, a
    relators = [[x for i in orbit for x in words[i]]
                for orbit in cycles(compose(match, native))]
    return group_from_words(size, relators)


def check(matching, rng):
    size = len(matching)
    r, edges, through, labels, old, opened, ports = cut_chart(matching)
    disks = component_disks(size)
    ordinary_check(native_table(edges, through, opened), ports, disks)
    raw_free_check(len(r), size, matching, [*old, *signed_words(opened, through, labels)],
                   paths(opened, through, labels, ports))
    successes = 0
    for mode in range(4):
        pairs = []
        if mode:
            for disk in disks:
                remaining = disk[:]
                while len(remaining) >= 2:
                    j = rng.randrange(len(remaining))
                    a = remaining.pop(j)
                    if mode == 1 or rng.randrange(4):
                        pairs.append((a, remaining.pop(j % len(remaining))))
        if mode == 1 and size == 2:
            # A genuine sphere with N+1 separate ordinary components.
            pairs = [(disks[h][a], disks[h][b]) for h, local in enumerate((
                [(0, 1)], [(0, 1), (2, 3), (4, 7), (5, 6)],
                [(0, 1), (2, 3), (4, 5)])) for a, b in local]
        caps = opened[:]
        for a, b in pairs:
            u, v = ports[a], ports[b]
            caps[u], caps[v] = v, u
        table = native_table(edges, through, caps)
        assert ordinary_check(table, ports) == size + 1
        predicted = abstract_group(matching, pairs)
        native = triangulation(table)
        assert native.isValid() and native.isConnected()
        actual = regina.GroupPresentation(native.fundamentalGroup())
        actual.simplify()
        assert actual.abelianisation() == predicted.abelianisation()
        if actual.countRelations() == 0 and predicted.countRelations() == 0:
            assert actual.countGenerators() == predicted.countGenerators()
        if not predicted.countGenerators():
            assert not actual.countGenerators() and native.isClosed()
            successes += 1
    return successes


if __name__ == '__main__':
    random = Random(683)
    examples = [[1, 0], [2, 3, 0, 1], [3, 4, 5, 0, 1, 2]]
    successes = sum(check(p, random) for p in examples)
    assert successes >= 1
    print(f'12 connected native tables on three cut patterns; {successes} certified sphere(s).')
