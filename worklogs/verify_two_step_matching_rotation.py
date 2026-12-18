"""Check signed return ranks against the split rotation, including fixed darts."""


def involutions(sites, current):
    if not sites:
        yield tuple(current)
        return
    first, *others = sites
    yield from involutions(others, current)
    for pos, mate in enumerate(others):
        current[first] = mate
        current[mate] = first
        yield from involutions(others[:pos] + others[pos + 1 :], current)
        current[first] = first
        current[mate] = mate


def cycles(perm):
    seen = set()
    out = []
    for i in range(len(perm)):
        if i in seen:
            continue
        cycle = []
        while i not in seen:
            seen.add(i)
            cycle.append(i)
            i = perm[i]
        out.append(cycle)
    return out


def inverse(perm):
    result = [0] * len(perm)
    for i, j in enumerate(perm):
        result[j] = i
    return result


def mod_two_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            leading = row.bit_length() - 1
            if leading not in pivots:
                pivots[leading] = row
                break
            row ^= pivots[leading]
    return len(pivots)


def check(matching, step):
    n = len(matching)
    first = [(j + step) % n for j in matching]
    second = [(j - 2 * step) % n for j in matching]
    labels = [0] * n
    pair_count = 0
    for i, j in enumerate(matching):
        if i < j:
            labels[i] = labels[j] = 1 << pair_count
            pair_count += 1
    rows = []
    for perm in [first, second]:
        for orbit in cycles(perm):
            row = 0
            for i in orbit:
                row ^= labels[i]
            rows.append(row)
    raw_rank = pair_count - mod_two_rank(rows)

    backwards = inverse(first)
    on_old = [backwards[backwards[i]] for i in range(n)]
    split = on_old.copy()
    edges = list(matching)
    for i, j in enumerate(matching):
        if i == j:
            leaf = len(split)
            split.append(leaf)
            edges[i] = leaf
            edges.append(i)
    face = [split[mate] for mate in edges]
    # Shortcut each leaf and compare to the native second permutation by conjugacy.
    origin = [backwards[mate] for mate in matching]
    for i, d in enumerate(origin):
        nxt = face[d]
        if nxt >= n:
            nxt = face[nxt]
        assert nxt == origin[second[i]]

    unseen = set(range(len(split)))
    components = 0
    while unseen:
        work = [unseen.pop()]
        components += 1
        while work:
            u = work.pop()
            for v in (split[u], edges[u]):
                if v in unseen:
                    unseen.remove(v)
                    work.append(v)

    vertices = len(cycles(first)) + (len(split) - n)
    split_vertices = len(cycles(split))
    twice_genus = (
        2 * components - split_vertices + len(edges) // 2 - len(cycles(face))
    )
    split_loss = split_vertices - vertices + 1 - components
    assert twice_genus >= 0 and twice_genus % 2 == 0 and split_loss >= 0
    assert raw_rank == twice_genus + split_loss
    return raw_rank


if __name__ == "__main__":
    from math import gcd

    checked = 0
    for n in range(1, 10):
        for matching in involutions(list(range(n)), list(range(n))):
            for step in range(1, n + 1):
                if gcd(n, step) == 1:
                    check(matching, step)
                    checked += 1
    print(f"Checked both signed return families and leaf shortcuts on {checked} inputs.")
