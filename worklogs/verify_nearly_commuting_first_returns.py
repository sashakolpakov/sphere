"""Check the two first returns, marked graph, Euler identity and slot decoding."""

from random import Random

from verify_matching_word_insertions import comm, perm
from verify_nielsen_permutation import (
    count,
    cycles,
    inverse,
    joined,
    product,
    regina,
    returns,
    rho_of,
    row_perm,
)


class Partition:
    def __init__(self, n, *ps):
        self.labels = list(range(n))
        for p in ps:
            for i, j in enumerate(p):
                self.join(i, j)

    def join(self, i, j):
        x, y = self.labels[i], self.labels[j]
        if x == y:
            return False
        self.labels = [x if k == y else k for k in self.labels]
        return True

    def size(self):
        return len(set(self.labels))


def restrict(rho, keep):
    return perm(
        [[i for i in c if i in keep] for c in cycles(rho) if any(i in keep for i in c)]
        + [[i] for i in range(len(rho)) if i not in keep]
    )


def check(rho):
    m = len(rho) // 2
    q = count(rho)
    if Partition(2 * m, rho, row_perm(range(m))).size() != 1:
        return None
    t, v = returns(rho, m)
    if count(product(row_perm(product(v, t)), inverse(rho))) + q != m + 2:
        return None
    group = regina.GroupPresentation(2 * m)
    for i, j in enumerate(rho):
        row = regina.GroupExpression()
        row.addTermLast(i, 1)
        if i < m:
            row.addTermLast(m + i, 1)
        row.addTermLast(j, -1)
        group.addRelation(row)
    if group.abelianisation().rank():
        return None
    d = m - count(comm(t, v))
    bad = sum(t[v[i]] != v[t[i]] for i in range(m))
    marked = {j for i, j in enumerate(rho) if (i < m) != (j < m)}
    r = len(marked) // 2
    layer = t + tuple(m + i for i in v)
    alpha = product(rho, inverse(layer))
    assert restrict(rho, marked) == inverse(alpha)

    P = tuple(m + j for j in inverse(t)) + t

    def rotation(keep):
        rotation = restrict(rho, keep)
        l = Partition(2 * m, rotation, P).size()
        f = count(product(P, rotation))
        g2 = 2 * l - count(rotation) + m - f
        assert g2 >= 0 and g2 % 2 == 0
        return l, g2

    l, g2 = rotation(marked)
    assert g2 <= 2 * (l - m + r - 1) + d
    graph = Partition(2 * m, layer)
    for i in range(m):
        if t[i] in marked:
            graph.join(t[i], m + i)
    blocks = Partition(m, t, v)
    b = graph.size() - blocks.size()
    assert 0 <= b <= d <= bad <= 2 * d
    keep = marked | set(range(m, 2 * m))
    for i in range(m):
        if graph.join(t[i], m + i):
            keep.add(t[i])
    assert len(keep) == m + r + b
    n, h2 = rotation(keep)
    assert n == 1 and h2 <= 2 * b + d
    # Move to independently shuffled slots. Decode via layer order and the known edges.
    slots = list(range(2 * m))
    Random(1083).shuffle(slots)
    assigned = {}

    def propagate(site, index):
        if site in assigned:
            assert assigned[site] == index
        else:
            assigned[site] = index
            queue.append(site)

    order = {slots[i]: slots[j] for i, j in enumerate(layer)}
    paired = {slots[i]: slots[j] for i, j in enumerate(P) if i in keep and j in keep}
    queue = []
    for root in set(blocks.labels):
        propagate(slots[root], root)
    while queue:
        site = queue.pop()
        i = assigned[site]
        propagate(order[site], layer[i])
        if site in paired:
            propagate(paired[site], P[i])
    assert len(assigned) == 2 * m and all(assigned[x] == i for i, x in enumerate(slots))
    return d, b, h2


def main():
    rng = Random(182)
    scores = []
    for m in range(1, 10):
        for _ in range(800):
            t = tuple(rng.sample(range(m), m))
            parts = [[] for _ in t]
            free = rng.sample(range(m), m)
            for c in cycles(t):
                parts[rng.choice(c)].append(free.pop())
            for i in free:
                parts[rng.randrange(m)].append(i)
            result = check(rho_of(t, parts))
            if result is not None:
                scores.append(result)
    for p in [(1, 5, 7, 0, 2, 6, 4, 3), (1, 2, 4, 7, 3, 6, 0, 5)]:
        _, z = joined([0])
        q = product(z, inverse(p))
        result = check(tuple(8 + i for i in q) + p)
        assert result is not None
        scores.append(result)
    assert (0, 0, 0) in scores and any(d > 0 for d, _, _ in scores)
    print(f"Checked rank, Euler and slot propagation on {len(scores)} examples.")
    print(
        "Maxima for defect, missing edges and twice the genus:",
        tuple(map(max, zip(*scores))),
    )


if __name__ == "__main__":
    main()
