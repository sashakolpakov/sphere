from itertools import combinations

from verify_all_commuting_registers import based, invariants
from verify_cross_cycle_label_exchanges import smith
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, transitive


def test(h, left, u):
    n = len(h)
    T = mul(inv(u), left)
    assert mul(T, h) == mul(h, T)
    b = mul(h, inv(left), inv(h))
    y = mul(inv(h), T)
    rels = [(1,), (2,), (3,), (-1, -2, 1, 2), (-1, -2, 1, 2, -3, -1, 3, 1)]
    eqs = based((h, left, u), rels)
    seven = [
        (3, 4, -3, -4),
        (1,),
        (2,),
        (3,),
        (2, 4, 3),
        (1, 4, 3),
        (1, 2, 4, 3),
        (2, 4, 1, 3),
    ]
    pre = based((u, b, h, y), seven)
    result = invariants(3 * n, eqs)
    assert result == invariants(4 * n, pre)
    eliminate(eqs, 3 * n)
    eliminate(pre, 4 * n)
    return result


def labels(*gens):
    return {i: j for j, row in enumerate(parts(*gens)) for i in row}


def certificate(h, left, u):
    T = mul(inv(u), left)
    E = parts(T)
    edge = labels(T)
    perm_edges = tuple(edge[h[row[0]]] for row in E)
    letters = labels(left, u)
    k = len(set(letters.values()))
    names = [letters[row[0]] for row in E]
    f = cycles(mul(left, h, inv(left), inv(h)))
    words = parts(perm_edges)
    b = mul(h, left, inv(h))
    d = mul(h, u, inv(h))
    rank = k - len(parts(left, u, b, d)) + 1
    matrix = [[sum(names[j] == i for j in w) for i in range(k)] for w in words]
    assert len(smith(matrix)) == rank
    assert len(E) <= 2 * k + f - len(parts(left, b)) - len(parts(u, d))
    for size in range(f):
        for seed in combinations(range(k), size):
            known = set(seed)
            exits = set()
            starts = set()
            for _ in range(k - size):
                for word in words:
                    todo = [j for j in word if names[j] not in known]
                    if len(todo) == 1:
                        j = todo[0]
                        exits.add(j)
                        starts.add(perm_edges[j])
                        known.add(names[j])
                        break
                else:
                    break
            if len(known) == k:
                off = {}
                targets = parts(b, d)
                link = {}
                for i, source in enumerate(parts(left, u)):
                    y = h[source[0]]
                    target = next(k for k, w in enumerate(targets) if y in w)
                    off[i] = targets[target].index(y)
                    if i in seed:
                        link[i] = target
                return link, off, starts, exits
    raise AssertionError("no matching certificate")


def decode(left, u, b, d, link, off, starts, exits):
    T = mul(inv(u), left)
    E = parts(T)
    edge = labels(T)
    source = parts(left, u)
    targets = parts(b, d)
    labels_in = labels(b, d)
    result = {}

    def recover(i, j):
        root = source[i][0]
        queue = [root]
        result[root] = targets[j][off[i]]
        for x in queue:
            for p, q in ((left, b), (u, d)):
                z = q[result[x]]
                if p[x] not in result:
                    result[p[x]] = z
                    queue.append(p[x])
                assert result[p[x]] == z
        link[i] = j

    for i, j in list(link.items()):
        recover(i, j)
    while len(link) < len(source):
        for start in sorted(starts):
            partner = labels_in[E[start][0]]
            if partner in link.values():
                continue
            k = start
            while E[k][0] in result:
                k = edge[result[E[k][0]]]
            if k in exits:
                recover(labels(left, u)[E[k][0]], partner)
                break
        else:
            raise AssertionError("stalled")
    return tuple(result[i] for i in range(len(left)))


def main():
    inputs = [
        ((0, 1), (1, 0), (0, 1)),
        ((0, 1, 3, 2), (2, 0, 1, 3), (0, 2, 1, 3)),
        ((0, 2, 1, 4, 3), (1, 3, 2, 0, 4), (1, 0, 4, 3, 2)),
        ((0, 1, 2, 4, 3), (1, 0, 3, 2, 4), (0, 3, 1, 2, 4)),
    ]
    for n in (3, 5, 7, 9):
        h = tuple([0] + [1 + (i ^ 1) for i in range(n - 1)])
        left = tuple([i ^ 1 for i in range(n - 1)] + [n - 1])
        inputs.append((h, left, left))
    for h, left, u in inputs:
        assert transitive(h, left, u)
        assert test(h, left, u) == (0, [])
        b, d = [mul(h, g, inv(h)) for g in (left, u)]
        proof = certificate(h, left, u)
        assert decode(left, u, b, d, *proof) == h
    print("Both presentations, signed eliminations, ranks and decoding verified.")


if __name__ == "__main__":
    main()
