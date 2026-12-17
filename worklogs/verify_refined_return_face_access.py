"""Trace the old gaps directly in the final ribbon maps and test the access condition."""
from itertools import combinations, permutations, product

from verify_clock_cycle_substitution import six_word_nullity
from verify_two_return_port_order_mass import cycles, inverse


class Components:
    def __init__(self, objects):
        self.parent = {x: x for x in objects}

    def find(self, x):
        while self.parent[x] != x:
            x = self.parent[x]
        return x

    def join(self, x, y):
        self.parent[self.find(x)] = self.find(y)


def arrow_sources(row, m):
    sources = {}
    for orbit in cycles(row):
        old = [x for x in orbit if x < m]
        if old:
            x = source = old[0]
            for _ in orbit:
                if x < m:
                    source = x
                else:
                    sources[x] = source
                x = row[x]
        else:
            for x in orbit:
                sources[x] = None
    return sources


def refine_pair(rows, m, i, j, sources, access):
    n = len(rows[0])
    turns = (inverse(rows[i]), rows[j])
    offset = 2*m

    def rotate(d):
        side = d % 2
        return 2*turns[side][d//2] + side

    succ, lengths = [], []
    for d in range(offset, 2*n):
        e = rotate(d)
        length = 0
        while e < offset:
            e = rotate(e ^ 1)
            length += 1
        succ.append(e-offset)
        lengths.append(length)

    def token(d):
        colour = (i, j)[d % 2]
        old = sources[colour][m + d//2]
        return None if old is None else (colour, old)

    faces = tuple(succ[d ^ 1] for d in range(len(succ)))
    face_id = {d: f for f, face in enumerate(cycles(faces)) for d in face}
    for vertex in cycles(succ):
        if token(vertex[0]) is None:
            assert all(token(d) is None for d in vertex)
            continue
        assert all(token(d) is not None for d in vertex)
        biggest = max(vertex, key=lambda d: lengths[d])
        owner = face_id[biggest ^ 1]
        for d in vertex:
            if face_id[d ^ 1] != owner:
                access.join(token(d), token(succ[d]))


def access_holds(rows, m):
    n = len(rows[0])
    sources = [arrow_sources(row, m) for row in rows]
    old_ports = [(i, x) for i, src in enumerate(sources) for x in src.values() if x is not None]
    access = Components(old_ports)
    for i, j in combinations(range(3), 2):
        refine_pair(rows, m, i, j, sources, access)
    patch = Components(range(m, n))
    for i, row in enumerate(rows):
        for x, source in sources[i].items():
            if source is None:
                patch.join(x, row[x])
    labels = {}
    for i, src in enumerate(sources):
        for x, source in src.items():
            if source is not None:
                labels.setdefault(patch.find(x), set()).add(access.find((i, source)))
    assert set(labels) == {patch.find(x) for x in range(m, n)}
    return all(len(group) == 1 for group in labels.values())


def first_return(row, m):
    out = []
    for x in range(m):
        y = row[x]
        while y >= m:
            y = row[y]
        out.append(y)
    return tuple(out)


def transitive(rows):
    group = Components(range(len(rows[0])))
    for row in rows:
        for x, y in enumerate(row):
            group.join(x, y)
    return len({group.find(x) for x in group.parent}) == 1


def check(n):
    passed = rejected = 0
    for rows in product(permutations(range(n)), repeat=3):
        if not transitive(rows):
            continue
        rank = six_word_nullity(rows)
        for m in range(1, n):
            if not transitive([first_return(row, m) for row in rows]):
                continue
            ok = access_holds(rows, m)
            if rank == 0:
                assert ok, (rows, m)
                passed += 1
            else:
                rejected += not ok
    print(f"{n} sheets: {passed} zero-rank restrictions passed; "
          f"{rejected} positive-rank restrictions failed access", flush=True)


if __name__ == "__main__":
    for degree in range(2, 5):
        check(degree)
    from verify_simultaneous_cube_insertions import cube_packet
    assert access_holds(cube_packet(range(3)), 8)
