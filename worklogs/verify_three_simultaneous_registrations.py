"""Decode the three plane pairs after independent flag renamings."""

from itertools import permutations
from random import Random


def mul(p, q):
    return tuple(p[j] for j in q)


def inverse(p):
    answer = [0] * len(p)
    for i, j in enumerate(p):
        answer[j] = i
    return tuple(answer)


def components(*maps):
    labels = [None] * len(maps[0])
    index = 0
    for i in range(len(labels)):
        if labels[i] is not None:
            continue
        labels[i] = index
        todo = [i]
        for j in todo:
            for p in maps:
                if labels[p[j]] is None:
                    labels[p[j]] = index
                    todo.append(p[j])
        index += 1
    return tuple(labels)


def axes(c):
    return (c + 1) % 3, (c + 2) % 3


def rename(p, names):
    return mul(names, mul(p, inverse(names)))


def fixture(r):
    base = (3, 4, 9, 11, 10, 0, 2, 7, 6, 8, 1, 5)
    pairs = [
        [(0, 2), (5, 7), (8, 10)],
        [(0, 1), (4, 5), (8, 9)],
        [(1, 2), (4, 7), (9, 10)],
    ]
    n = 36 * r
    ell = list(range(n))
    rotations = [[], [], []]
    seam = list(range(n))
    for u in range(3 * r):
        t = u % 3
        off = 12 * u
        for c in range(3):
            rotations[c].extend(off + base[i ^ ((t + c) % 3)] for i in range(12))
        for i, j in pairs[t]:
            ell[off + i], ell[off + j] = off + j, off + i
        seam[off + 7] = (off + 19) % n
    rotations = [mul(seam, x) for x in rotations]
    h, j, k = rotations
    z = mul(inverse(h), j)
    w = mul(z, mul(ell, z))
    p = mul(h, ell)
    assert all((ell[i] == i) != (w[i] == i) for i in range(n))
    assert len(set(components(p))) == 1
    assert mul(p, ell) == h and mul(p, w) == k
    return rotations


def chart_data(rotations):
    n = len(rotations[0])
    mates = []
    for i in range(3):
        a, b = axes(i)
        f = mul(inverse(rotations[a]), rotations[b])
        assert all(f[f[j]] == j and f[j] != j for j in range(n))
        assert len(set(components(f, rotations[a]))) == 1
        assert len(set(components(rotations[i]))) == n // 4 + 1
        mates.append(f)
    for a, b, c in permutations(range(3)):
        assert mul(mates[a], mates[b]) == mates[c]
    return mates


def roles(rotation, f, g):
    vertices = components(rotation)
    roles = [-1] * len(f)
    intermediate = list(range(len(f)))
    hard = []
    endpoint = list(range(len(f)))
    for start in range(len(f)):
        if roles[start] != -1:
            continue
        square = [start, f[start], f[g[start]], g[start]]
        for j, i in enumerate(square):
            u, v, w = (square[(j + r) % 4] for r in range(1, 4))
            if vertices[i] == vertices[u]:
                which = 0 if f[i] == u else 1
                roles[i] = roles[u] = 2 + which
                roles[v] = roles[w] = 4 + which
                intermediate[i], intermediate[u] = u, i
                endpoint[v], endpoint[w] = w, v
                break
        else:
            hard.append(tuple(square))
            for i in square:
                roles[i] = 0
    # Consecutive equal letters identify the two remaining letters.
    # Once three of the four are known equal, so is the fourth.
    return roles, intermediate, endpoint, hard


def template(rotation, mate, side, flags, local):
    # Use only this chart, its roles and loops supplied by the other chart.
    ans = list(range(len(mate)))
    for i, role in enumerate(flags):
        if role >= 4:
            if role - 4 == side:
                ans[i] = mate[i]
            else:
                ans[i] = mate[local[mate[i]]]
    assert all(ans[ans[i]] == i for i in ans)
    for v in set(classes := components(rotation)):
        i = classes.index(v)
        stack = []
        while True:
            if flags[i] in (2, 3) and flags[i] != side + 2:
                if stack and stack[-1] == i:
                    stack.pop()
                else:
                    stack.append(local[i])
            i = rotation[i]
            if i == classes.index(v):
                break
        assert not stack
    return tuple(ans)


def symbolic(rot, f, g, start, extra):
    _, _, endpoint, hard = roles(rot, f, g)
    parts = components(rot, endpoint)
    known = {parts[i] for i in start}
    size = -1
    while size != len(known):
        size = len(known)
        for sq in hard:
            missing = [parts[i] for i in sq if parts[i] not in known]
            if len(missing) == 1:
                known.add(missing[0])
            if extra:
                for i in sq:
                    if parts[i] in known and parts[f[i]] == parts[g[i]]:
                        known.add(parts[f[i]])
    return {i for i in range(len(rot)) if parts[i] in known}


def decode(charts, seeds, ordinals, mixed):
    maps = {(i, j): {} for i, j in permutations(range(3), 2)}

    def install(a, b, p, q):
        c = 3 - a - b
        agenda = [(p, q)]
        for i, j in agenda:
            if i in maps[a, b]:
                assert maps[a, b][i] == j
                continue
            assert j not in maps[b, a]
            maps[a, b][i] = j
            maps[b, a][j] = i
            for x, y in zip(charts[a][c], charts[b][c], strict=True):
                agenda.append((x[i], y[j]))

    for a, b, p, q in seeds:
        install(a, b, p, q)
    size = -1
    while size != sum(map(len, maps.values())):
        size = sum(map(len, maps.values()))
        for c in range(3):
            a, b = axes(c)
            f, g = charts[a]["matching"], charts[b]["matching"]
            for i, j in list(maps[a, b].items()):
                step = maps[b, a].get(g[j])
                if step is not None and f[step] in maps[a, b]:
                    install(a, b, f[i], g[maps[a, b][f[step]]])
                if (c, i) in ordinals:
                    label = components(*charts[b][c])
                    sites = [u for u in range(len(g)) if label[u] == label[g[j]]]
                    install(a, b, f[i], sites[ordinals[c, i]])
                if mixed and j in maps[b, c]:
                    install(a, c, i, maps[b, c][j])
    return maps


def check(rotations, rng, small=False):
    n = len(rotations[0])
    mates = chart_data(rotations)
    names = [tuple(rng.sample(range(n), n)) for _ in range(3)]
    charts = [
        {"matching": rename(mate, table)}
        for mate, table in zip(mates, names, strict=True)
    ]
    for c in range(3):
        a, b = axes(c)
        rot, f, g = rotations[c], mates[a], mates[b]
        flags, inter, end, _ = roles(rot, f, g)
        for side, chart in enumerate((a, b)):
            table = names[chart]
            local = [inter[i] if flags[i] == 3 - side else i for i in range(n)]
            labels = [flags[i] for i in inverse(table)]
            x = rename(rot, table)
            d = template(
                x, charts[chart]["matching"], side, labels, rename(local, table)
            )
            assert d == rename(end, table)
            charts[chart][c] = (x, d)
        if not small:
            # The separate closure cannot enter any bad copy from its root,
            # even granting every flag outside the copy as a seed.
            for u in range(n // 12):
                if (u + c) % 3:
                    continue
                local = set(range(12 * u, 12 * u + 12))
                start = (set(range(n)) - local) | {12 * u + 7}
                assert symbolic(rot, f, g, start, True) & local == {12 * u + 7}
            # Starting instead at the local occurrence of cycle zero
            # reaches the common root and recovers every cycle by rule 1.
            roots = [12 * u for u in range(n // 12) if not (u + c) % 3]
            assert len(symbolic(rot, f, g, roots, False)) == n
    if small:
        c = 0
        a, b = axes(c)
        p, q = names[a][0], names[b][0]
        seeds = [(a, b, p, q)]
        assert len(decode(charts, seeds, {}, False)[a, b]) < n
        parts = components(*charts[b][c])
        dest = parts[charts[b]["matching"][q]]
        sites = [i for i in range(n) if parts[i] == dest]
        index = sites.index(names[b][mates[a][0]])
        maps = decode(charts, seeds, {(c, p): index}, False)
        assert len(maps[a, b]) == n
    else:
        seeds = [(0, b, names[0][7], names[b][7]) for b in (1, 2)]
        maps = decode(charts, seeds, {}, True)
        assert all(len(t) == n for t in maps.values())
    for (a, b), table in maps.items():
        assert all(
            table[names[a][i]] == names[b][i] for i in range(n) if names[a][i] in table
        )


def main():
    rng = Random(24680)
    atom = (0, 2, 4, 5, 1, 7, 3, 6)
    small = [tuple(atom[i ^ j] for i in range(8)) for j in range(3)]
    for _ in range(10):
        check(small, rng, small=True)
    total = 0
    for r in (1, 2, 3, 5, 8):
        for _ in range(3):
            check(fixture(r), rng)
            total += 1
    print("Single-component ordinal tests", 10)
    print("Mixed chart registrations", total)
    print("Largest separate seed count", 8, "mixed seeds", 2)


if __name__ == "__main__":
    main()
