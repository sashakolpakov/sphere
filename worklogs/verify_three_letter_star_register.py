"""Check every outward order through seven hubs with two closing paths."""

from itertools import permutations


def rotate(word):
    return dict(zip(word, word[1:] + word[:1]))


def check(order, use_alternate):
    m = len(order)
    assert order[0] == 0
    z = ("z", 0)
    a, y, b = ([(role, j) for j in range(m)] for role in "ayb")
    base = [z, *(u for j in range(m) for u in (a[j], y[j], b[j]))]
    phys = rotate(base)
    phub = rotate(b)
    hub_sites = {z, *b[:-1]}
    to_numeric = {z: b[-1], **{v: v for v in b[:-1]}}
    bset = set(b)
    parents = {v: v for v in base}
    count = 0
    read = []

    def root(x):
        while parents[x] != x:
            x = parents[x]
        return x

    def switch(i, j):
        nonlocal count
        count += 1
        parents[root(i)] = root(j)
        phys[i], phys[j] = phys[j], phys[i]

    def hub_step(i, j):
        assert {i, j} <= hub_sites
        switch(i, j)
        u, v = to_numeric[i], to_numeric[j]
        phub[u], phub[v] = phub[v], phub[u]
        verify_hub()

    def verify_hub():
        assert phys[b[-1]] == z
        for start in b:
            stop = phys[start]
            while stop not in bset:
                stop = phys[stop]
            assert stop == phub[start]

    def singleton(prev, v):
        switch(prev, v)
        assert phys[v] == v
        switch(prev, v)

    singleton(b[-1], z)
    for j in range(m):
        singleton(a[j], y[j])

    outward = []
    for j in order:
        if j:
            pair = (z, b[j - 1])
            hub_step(*pair)
            outward.append(pair)
        switch(b[-1], y[j])
        assert (phys[z], phys[a[j]], phys[y[j]]) == (a[j], y[j], z)
        read.append(base.index(phys[phys[z]]) // 3)
        switch(b[-1], y[j])
    assert tuple(read) == order
    if use_alternate:
        baseline = rotate(base)
        for p in sorted(hub_sites):
            if phys[p] != baseline[p]:
                q = next(q for q in hub_sites if phys[q] == baseline[p])
                hub_step(p, q)
    else:
        for pair in reversed(outward):
            hub_step(*pair)
    assert phys == rotate(base)
    assert count == 6 * m
    assert len({root(v) for v in base}) == 1


def check_two_clocks(order, alternating, use_private, numerical=None):
    m = len(order)
    z, q = ("z", 0), ("q", 0)
    a = [("a", i) for i in range(1, m + 1)]
    x = [z] + [("b", i) for i in range(1, m + 1)]
    y = [q] + [("y", i) for i in range(1, m + 1)]
    numerical = numerical or tuple(range(2, m+1)) + (1,)
    c = dict(enumerate(numerical, start=1))
    cut = next(i for i in c if c[i] == order[0])
    c[cut], c[0] = 0, order[0]
    cinv = {j:i for i,j in c.items()}
    p = {}
    for i in range(m+1):
        j = c[i]
        if use_private and j:
            p[x[i]], p[a[j-1]] = a[j-1], y[j]
        else:
            p[x[i]] = y[j]
        p[y[i]] = x[i]
    initial = p.copy()
    steps = 2*(m + 2) if use_private else 4  # singleton excursions
    reads = []
    def swap(i, j):
        nonlocal steps
        p[i], p[j] = p[j], p[i]
        steps += 1

    last = 0
    for i in order:
        if last:
            swap(z, x[cinv[i]])
        swap(y[last], y[i])
        assert p[y[i]] == z
        if use_private:
            assert p[z] == a[i-1] and p[a[i-1]] == y[i]
        else:
            assert p[z] == y[i]
        reads.append(i)
        last = i
    assert tuple(reads) == order
    swap(y[0], y[last])
    u = rotate(list(order))
    v = u.copy()
    h = list(range(1, m + 1))

    def check_rows():
        vinv = {v[i]: i for i in h}
        for i in h:
            j = p[x[i]]
            while j not in x[1:]:
                j = p[j]
            assert j == x[u[vinv[numerical[i-1]]]]
    check_rows()
    events = [(side, i) for i in h for side in (0, 1)]
    if not alternating:
        events = sorted(events, reverse=True)
    for side, i in events:
        cur = (u,v)[side]
        if cur[i] == i:
            continue
        j = next(j for j in h if cur[j] == i)
        if side == 0:
            swap(y[i], y[j])
        else:
            # Inverting a right swap interchanges the two current image
            # names as sources. Conjugation by C moves each to its predecessor.
            swap(x[cinv[cur[i]]], x[cinv[cur[j]]])
        cur[i], cur[j] = cur[j], cur[i]
        check_rows()
    assert p == initial and steps == 2*(len(p)-1)


if __name__ == "__main__":
    total = 0
    for m in range(2, 8):
        for suffix in permutations(range(1, m)):
            for alternate in (False, True):
                check((0, *suffix), alternate)
                for use_private in (False, True):
                    check_two_clocks(tuple(i + 1 for i in (0, *suffix)), alternate, use_private)
                total += 3
    for m in range(2,7):
        for numerical in permutations(range(1,m+1)):
            for order in (tuple(range(1,m+1)), tuple(reversed(range(1,m+1)))):
                check_two_clocks(order, True, False, numerical)
                total += 1
    print(f"Verified {total} physical hub walks.")
