"""Binary interval identities and endpoint-walk reconstruction."""

from collections import defaultdict
from random import Random

from verify_paired_path_differences import (
    compatible,
    cycles,
    difference_rows,
    iv,
    mul,
    path,
)


def rank(rows):
    basis = {}
    for x in rows:
        while x:
            j = x.bit_length()
            if j not in basis:
                basis[j] = x
                break
            x ^= basis[j]
    return len(basis)


def parity(powers):
    v = 0
    for p in powers:
        v ^= 1 << p
    return v


def station(i):
    return (i + 1) // 2


def intervals(y, eps):
    s = len(y) // 2
    x, z = path(s)
    w = iv(y)
    m = mul(w, mul(z, y))
    assert compatible(m, mul(z, x))
    rhs = [tuple(-q for q in row[:0:-1]) for row in difference_rows(y)]
    r = [parity(abs(t) - 1 for t in row) for row in rhs]
    h = []
    sets = {}
    groups = defaultdict(list)
    for j in range(s):
        p, q = e = tuple(sorted([w[2 * j], w[2 * j + 1]]))
        a, b = map(station, e)
        raw = set(range(2 * a, 2 * b))
        corrected = raw.copy()
        if eps:
            for i in e:
                corrected ^= {y[i]}
                corrected ^= {y[y[i]]}
        mask = parity(station(w[i]) for i in corrected) >> 1
        v = 0
        for t in rhs[j]:
            v ^= r[abs(t) - 1]
        if eps:
            v ^= r[j] ^ (1 << j)
        assert mask == v ^ (v >> 1)
        h.append(mask)
        if a != b:
            sets[e] = raw, corrected, mask
            groups[p % 2, q % 2].append(e)
    return sets, groups, rank(h)


def tree(edges, same):
    # The symbol () is the root. The remaining nodes use the incident
    # edge towards the root as their name.
    nodes = {(): []}
    order = sorted(edges)
    for i, e in enumerate(order):
        if same:
            parent = next((f for f in reversed(order[:i]) if f[1] > e[1]), ())
        else:
            parent = order[i - 1] if i else ()
        nodes[parent].append(e)
        nodes[e] = [e]
    return nodes


def pairs_at_node(y, x, W, eps, edges, corrected):
    """Pair the endpoint occurrences using walks in known permutations."""
    ends = {i for e in edges for i in e}
    incidence = defaultdict(list)
    adj = defaultdict(list)
    for i in ends:
        incidence[station(i)].append(i)
        if eps:
            incidence[station(y[i])].append(i)
            incidence[station(y[y[i]])].append(i)
    for i in corrected:
        assert W[i] in corrected and i != W[i]
        incidence[station(i)].append(-i - 1)
        adj[-i - 1].append(-W[i] - 1)
    for points in incidence.values():
        assert len(points) % 2 == 0
        for i, j in zip(points[::2], points[1::2]):
            adj[i].append(j)
            adj[j].append(i)
    # It suffices to match terminals within connected components.
    matching = []
    while ends:
        visit = [next(iter(ends))]
        found = set(visit)
        for i in visit:
            for j in adj[i]:
                if j not in found:
                    visit.append(j)
                    found.add(j)
        terminals = list(ends & found)
        assert len(terminals) % 2 == 0
        ends.difference_update(terminals)
        matching.extend(zip(terminals[::2], terminals[1::2]))
    return matching


def verify(y, eps):
    sets, groups, r = intervals(y, eps)
    x, z = path(len(y) // 2)
    W = mul(y, mul(x, iv(y)))
    m = mul(iv(y), mul(z, y))
    for (a, b), edges in groups.items():
        nodes = tree(edges, a == b)
        adj = defaultdict(list)
        cost = bad = 0
        for incident in nodes.values():
            raw = set()
            corrected = set()
            mask = 0
            for e in incident:
                u, v, h = sets[e]
                raw ^= u
                corrected ^= v
                mask ^= h
            cost += len(raw)
            if mask:
                bad += 1
                # One possible completion of the open transitions.
                pairs = incident
            else:
                pairs = pairs_at_node(y, x, W, eps, incident, corrected)
            for i, j in pairs:
                adj[i].append(j)
                adj[j].append(i)
        assert cost <= 2 * len(y) and bad <= 12 * r
        todo = set(adj)
        while todo:
            circ = [next(iter(todo))]
            for i in circ:
                todo.remove(i)
                assert len(adj[i]) == 2
                circ.extend([j for j in adj[i] if j in todo][:1])
            stack = []
            for i in circ:
                if stack and m[i] == stack[-1]:
                    stack.pop()
                else:
                    stack.append(i)
            assert not stack
    return r


def conjugator(pairs, last):
    y = [None] * (2 * len(pairs) + 1)
    y[last] = len(y) - 1
    for j, (p, q) in enumerate(pairs):
        y[p], y[q] = 2 * j, 2 * j + 1
    assert sorted(y) == list(range(len(y)))
    return tuple(y)


def packets(k, rng):
    pairs = [None] * (5 * k)
    inner = []
    pi = rng.sample(range(k), k)
    tau = rng.sample(range(k), k)
    for i in range(k):
        a = 5 * i
        u = 10 * pi[i] + 1
        v = 10 * tau[i] + 9
        pairs[a + 1] = (u, u + 6)
        pairs[a + 3] = (u + 7, u + 1)
        pairs[a + 2] = (v, v + 1)
        inner.extend([(u + 2, u + 4), (u + 3, u + 5)])
    rng.shuffle(inner)
    for j in range(len(pairs)):
        if pairs[j] is None:
            pairs[j] = inner.pop()
    return conjugator(pairs, 0)


def main():
    rng = Random(3513)
    assert verify((3, 1, 4, 0, 2), 1) == 0
    for k in (1, 2, 5, 13, 34):
        assert verify(packets(k, rng), 0) == 0
    for s in (2, 5, 12, 36, 87):
        x, z = path(s)
        for _ in range(10):
            order = list(cycles(mul(z, x))[0])
            pairs = []
            while len(order) > 1:
                j = rng.randrange(len(order))
                order = order[j:] + order[:j]
                pairs.append(tuple(order[:2]))
                del order[:2]
            rng.shuffle(pairs)
            y = conjugator(pairs, order[0])
            for eps in (0, 1):
                verify(y, eps)
    print(
        "Verified both binary operators, region bounds, endpoint pairings and circuits."
    )


if __name__ == "__main__":
    main()
