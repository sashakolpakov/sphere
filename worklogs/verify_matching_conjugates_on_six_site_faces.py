"""Exhaust the first fixed face template and recover the involution from its conjugate."""
from collections import Counter
from math import factorial

from regina import engine as regina

from verify_clock_cycle_substitution import cycles, inverse, transitive
from verify_flag_origami_realization import decode_triangulation, flag_matchings
from verify_induced_opposite_cycle_actions import compose, induced
from verify_prime_block_symmetric_monodromy import centralizer_size, insert_melon, recover
from verify_refined_return_face_access import Components
from verify_simultaneous_cube_insertions import material


def promoted(tri):
    flags = flag_matchings(tri)
    rows = [list(range(len(flags[0]))), *map(list, flags)]
    insert_melon(rows, 1, 0)
    counts, old = recover(rows)
    assert counts == {1: 1}
    assert decode_triangulation(old[1:]).isoSig() == tri.isoSig()
    _, u, s, v = map(tuple, rows)
    return s, u, v


def conjugate(s, row):
    return compose(s, compose(row, s))


def read_matching(u, v, other_u, other_v):
    n = len(u)
    e, = (i for i in range(n) if v[i] == i)
    source = (u, v, other_u, other_v)
    target = (other_u, other_v, u, v)
    image = {e: e}
    queue = [e]
    for i in queue:
        for g, h in zip(source, target):
            j, k = g[i], h[image[i]]
            if j not in image:
                image[j] = k
                queue.append(j)
            elif image[j] != k:
                return None
    if len(image) != n:
        return None
    result = tuple(image[i] for i in range(n))
    if len(set(result)) != n or compose(result, result) != tuple(range(n)):
        return None
    return result


def matchings(sites):
    if not sites:
        yield ()
        return
    first, *tail = sites
    for j, other in enumerate(tail):
        for remainder in matchings(tail[:j] + tail[j + 1:]):
            yield ((first, other), *remainder)


def check_flags(tri):
    s, u, v = promoted(tri)
    n = tri.size()
    m = len(s)
    assert m == 12 * n + 1
    assert Counter(map(len, cycles(u))) == {4: 1, 3: 4 * n - 1}
    assert Counter(map(len, cycles(v))) == {1: 1, 2: 6 * n}
    w = compose(inverse(v), u)
    assert Counter(map(len, cycles(compose(w, w)))) == {1: m - 3, 3: 1}
    assert centralizer_size(u, v) == 6 ** (2 * n - 1) * factorial(2 * n - 1)
    a, b, c = induced(s, u, v)
    assert conjugate(b, a) == a
    y = conjugate(b, c)
    assert read_matching(u, v, y[:m], [x - m for x in y[m:]]) == s
    assert material((a, b, c)).isSphere() == tri.isSphere()


def graph_group(s, u, v):
    chart = Components(range(len(s)))
    for i in range(len(s)):
        chart.join(i, u[i])
        chart.join(i, v[i])
    vertices = len({chart.find(i) for i in range(len(s))})
    labels = [0] * len(s)
    rank = 0
    for i, j in enumerate(s):
        if i < j:
            if chart.find(i) != chart.find(j):
                chart.join(i, j)
            else:
                rank += 1
                labels[i], labels[j] = rank, -rank
    assert rank == len(s) // 2 - vertices + 1
    group = regina.GroupPresentation(rank)
    occurrences = Counter()
    for turn in (u, v):
        seen = set()
        for orbit in cycles(compose(turn, s)):
            if orbit[0] in seen:
                continue
            if turn is v:
                seen.update(s[i] for i in orbit)
            word = regina.GroupExpression()
            for i in orbit:
                name = labels[i]
                if name:
                    occurrences[abs(name)] += 1
                    word.addTermLast(abs(name) - 1, 1 if name > 0 else -1)
            group.addRelation(word)
    assert occurrences == {i: 3 for i in range(1, rank + 1)}
    return group


def census():
    _, u, v = promoted(regina.Example3.threeSphere())
    m = len(u)
    e = m - 1
    assert m == 13 and v[e] == e
    old_u, _, old_v = flag_matchings(regina.Example3.threeSphere())
    counts = Counter()
    reduced_to_trivial = 0
    records = set()
    for pairs in matchings(list(range(e))):
        row = list(range(m))
        for i, j in pairs:
            row[i], row[j] = j, i
        s = tuple(row)
        if not transitive((s, u, v)):
            counts["disconnected"] += 1
            continue
        record = conjugate(s, u), conjugate(s, v)
        assert read_matching(u, v, *record) == s
        assert record not in records
        records.add(record)
        tri = material((s, u, v))
        sphere = tri.isSphere()
        word_group = graph_group(s[:-1], old_u, old_v)
        assert word_group.abelianisation() == tri.group().abelianisation()
        word_group.simplify()
        if word_group.countGenerators() == 0:
            assert sphere
            reduced_to_trivial += 1
        counts["sphere" if sphere else "other"] += 1
    print("first template", counts, "distinct connected records", len(records))
    print("short presentations simplified to trivial", reduced_to_trivial)
    assert counts == {"disconnected": 225, "other": 7932, "sphere": 2238}
    assert sum(counts.values()) == 10395
    assert len(records) == 10170 and counts["sphere"] % 6 == 0


if __name__ == "__main__":
    for fixture in (regina.Example3.threeSphere, lambda: regina.Example3.lens(5, 2),
                    regina.Example3.sphereBundle, regina.Example3.threeTorus):
        check_flags(fixture())
    census()
