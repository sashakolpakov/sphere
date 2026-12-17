"""Verify the modular cycle graph and its binary circulation inequality."""

from collections import defaultdict
from itertools import permutations

from verify_four_comparisons_for_paired_doublets import compose, cycles, inverse


def ranks_and_paths(y):
    n = len(y)
    x = [(i+1) % n for i in range(n)]
    t = compose(inverse(x), y)
    u = compose(inverse(x), t)
    a = compose(t, compose(t, t))
    b = compose(u, u)
    z = compose(inverse(t), compose(y, t))
    assert z == compose(inverse(u), compose(t, t))
    delta = {i for i in range(n) if a[i] != b[i]}
    defect = n-len(cycles(compose(x, z)))
    assert len(delta) <= 2*defect

    def owners(cycle_list):
        return {i: k for k, cyc in enumerate(cycle_list) for i in cyc}

    tc, uc = cycles(t), cycles(u)
    tv, uv = owners(tc), owners(uc)
    ac, bc = cycles(a), cycles(b)
    marked = set().union(*(set(c) for c in ac if delta.intersection(c)))
    assert marked == set().union(*(set(c) for c in bc if delta.intersection(c)))
    edges = [(tv[c[0]], len(tc)+uv[c[0]]) for c in ac if c[0] not in marked]
    count = len(tc)+len(uc)
    join = {}
    for i in sorted(marked):
        if i in join:
            continue
        todo = [i]
        join[i] = count
        while todo:
            j = todo.pop()
            for k in (a[j], b[j]):
                if k not in join:
                    join[k] = count
                    todo.append(k)
        count += 1
    ordinary = len(edges)
    for charts, label, offset in ((ac, tv, 0), (bc, uv, len(tc))):
        for c in charts:
            if c[0] in marked:
                edges.append((offset+label[c[0]], join[c[0]]))
    slots = len(edges)-ordinary
    assert slots <= 2*len(delta)
    adj = defaultdict(list)
    for i, j in edges:
        adj[i].append(j)
        adj[j].append(i)
    reached, todo = {0}, [0]
    while todo:
        for j in adj[todo.pop()]:
            if j not in reached:
                reached.add(j)
                todo.append(j)
    assert len(reached) == count
    graph_rank = len(edges)-count+1
    pivots = {}
    for i in range(n):
        row = (1 << i) ^ (1 << t[i]) ^ (1 << z[i])
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    native_rank = n-len(pivots)
    assert graph_rank <= native_rank+slots

    def open_paths(perm):
        paths = []
        for last in sorted(delta):
            i = perm[last]
            path = [i]
            while i not in delta:
                i = perm[i]
                path.append(i)
            paths.append(tuple(path))
        return sorted(paths)

    assert open_paths(a) == open_paths(b)
    return defect, graph_rank, native_rank


if __name__ == '__main__':
    for n in range(1, 8):
        count = 0
        for y in permutations(range(n)):
            ranks_and_paths(y)
            count += 1
        print(f"degree {n}, {count} named actions")
