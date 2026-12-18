"""Route a positive turn graph on the free matching and test its literal permutations."""

from collections import defaultdict
from itertools import permutations

from verify_dyadic_dispatch import Array, dispatch
from verify_matching_word_insertions import comm, cut, direct, reduced
from verify_nielsen_permutation import count, cycles, inverse


def turn_bundles(t, v, columns):
    first = {col[0] for col in columns}
    has_next = {i for i in range(len(t))
                if t[v[i]] == v[t[i]] and v[i] not in first and v[t[i]] not in first}
    prev = inverse(v)
    bundles = {}
    owner = {}
    for i in range(len(t)):
        if prev[i] in has_next:
            continue
        run = [i]
        while run[-1] in has_next:
            run.append(v[run[-1]])
        bundles[i] = run
        owner.update({j: i for j in run})
    assert len(owner) == len(t)
    return bundles, owner


def contour(t, columns, bundles, owner):
    """Contour of the spanning tree with two bend stubs per remaining bundle."""
    alpha, turn, vertex = {}, {}, {}
    prev = inverse(t)
    for name, col in enumerate(columns):
        for end, occurrences in [(0, col), (1, [prev[i] for i in reversed(col)])]:
            darts = [('dart', end, i) for i in occurrences if owner[i] == i]
            tip, tag = ('name', name, end), ('tag', name, end)
            darts.append(tag)
            alpha[tag], alpha[tip], turn[tip] = tip, tag, tip
            vertex.update({d: (name, end) for d in darts})
            turn.update(zip(darts, darts[1:] + darts[:1]))

    parent = {node: node for node in vertex.values()}

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    tree = set()
    for i in bundles:
        a, b = ('dart', 0, i), ('dart', 1, i)
        x, y = root(vertex[a]), root(vertex[b])
        if x != y:
            parent[x] = y
            tree.add(i)
            alpha[a], alpha[b] = b, a
        else:
            for d in [a, b]:
                tip = ('bend', d[1], i)
                alpha[d], alpha[tip], turn[tip] = tip, d, tip

    order = []
    seen = set()
    cur = next(iter(turn))
    while cur not in seen:
        seen.add(cur)
        if cur[0] in ('name', 'bend'):
            order.append(cur)
            if cur[0] == 'bend':
                order.append(('cap', cur[1], cur[2]))
        cur = turn[alpha[cur]]
    assert len(seen) == len(turn)
    return order, tree


def wheel(t, v):
    columns = cycles(v)
    bundles, owner = turn_bundles(t, v, columns)
    order, tree = contour(t, columns, bundles, owner)
    pos = {e: i for i, e in enumerate(order)}

    def mate(e):
        kind, a, b = e
        if kind == 'name':
            return ('name', a, 1-b)
        return ('bend' if kind == 'cap' else 'cap', a, b)

    matching = [pos[mate(e)] for e in order]
    # D = B L B; the physical D-order begins at B(0).
    physical = {e: matching[i] for i, e in enumerate(order)}
    tr = [physical[e] for e in order if e[0] == 'bend' or (e[0] == 'name' and e[2] == 1)]
    table, letters, values = cut(matching, tr)
    m = 2*len(matching)
    xvy = lambda i: 6*m+2*i+1
    xvx = lambda i: 6*m+2*i
    lists = defaultdict(list)
    labels = {}
    rows = []

    def allocate(g):
        site = len(labels)
        labels[site] = g
        lists[g].append(site)
        return site

    # Allocate in forward column order, including all members of each bundle.
    routes = {}
    for name, col in enumerate(columns):
        out = pos['name', name, 0]
        before = physical[order[(out-1) % len(order)]]
        g = 5*m + 2*before + 1
        for i in col:
            route = [allocate(g)]
            if owner[i] not in tree:
                p = physical['bend', 0, owner[i]]
                r = physical['bend', 1, owner[i]]
                route.extend(allocate(h) for h in
                             (xvy(p), xvx(p), table[xvx(r)], table[xvy(r)]))
            routes[i] = route
            word = reduced([x for h in route for x in values[labels[h]]])
            assert word == [tr.index(physical['name', name, 1]) + 1]
    for row in cycles(t):
        rows.append([h for i in row for h in routes[i]])
    for e in order:
        if e[0] == 'cap':
            h = allocate(table[xvy(physical[e])])
            assert values[labels[h]] == [tr.index(physical[mate(e)]) + 1]
            rows.append([h])
    lam = [None]*len(labels)
    for row in rows:
        for i, j in zip(row, row[1:]+row[:1]):
            lam[i] = j
    new_t, new_v = direct(table, letters, lists, lam)
    assert count(new_t) == count(new_v)
    assert count(comm(new_t, new_v)) == len(new_t)+2-2*count(new_t)
    return len(matching)//2, len(labels)


def check_variable_arity(order, arity):
    reads = dispatch(order)
    data = Array(reads)
    owners = {x: i for i in range(len(order)) for x in (2*i, 2*i+1)}
    for t, i in enumerate(order):
        owners[2*len(order)+2*t+1] = i

    def compile_span(lo, hi):
        width = hi-lo
        step = (width+arity-1)//arity
        children = [(a, min(a+step, hi)) for a in range(lo, hi, step)] if width > 1 else []
        for a, b in children:
            compile_span(a, b)
        copies = []

        def flush():
            if copies:
                reps = data.replace(copies)
                for (row, _), site in zip(copies, reps):
                    data.tokens[row, lo, hi] = [site]
                copies.clear()

        for row, read in enumerate(reads):
            if row and read.state[lo:hi] != reads[row-1].state[lo:hi]:
                flush()
            event = any(lo <= owners.get(x, -1) < hi for x in read.protected)
            event |= any(lo < gap < hi for part in read.pieces for gap in (part[0], part[-1]+1))
            if event:
                flush()
            if any(part[0] <= lo < hi <= part[-1]+1 for part in read.pieces):
                tokens = ([x for a, b in children for x in data.tokens[row, a, b]]
                          if children else data.tokens[row, lo, hi])
                copies.append((row, tokens))
            if event:
                flush()
        flush()

    compile_span(0, len(order))
    for row in data.rows:
        assert len(row) == len({data.names[i] for i in row})
    v, t, _ = data.permutations()
    return wheel(t, v)


if __name__ == '__main__':
    cases = 0
    for d in range(2, 6):
        for p in permutations(range(d-1)):
            v, t, _ = Array(dispatch((*p, d-1))).permutations()
            wheel(t, v)
            cases += 1
    for arity in [2, 3, 4]:
        check_variable_arity((1, 3, 0, 4, 2, 5), arity)
    print(f'{cases} raw dispatches and three variable-arity compilations passed')
