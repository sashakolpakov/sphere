"""Check suffix join bounds and the tree record for each residual circle."""

from random import Random

from verify_two_block_orders import cycles, successor


def transpositions(pairs):
    return {i: j for a, b in pairs for i, j in [(a, b), (b, a)]}


def apply(p, pairs):
    q = p.copy()
    for i, j in pairs:
        q[i], q[j] = q[j], q[i]
    return q


def split_forest(p, pairs):
    owner = {i: min(row) for row in cycles(p) for i in row}
    tree, rest = [], []
    for i, j in pairs:
        u, v = owner[i], owner[j]
        if u == v:
            rest.append((i, j))
            continue
        tree.append((i, j))
        owner = {k: u if t == v else t for k, t in owner.items()}
    return tree, rest


def orbit(p, root):
    line = [root]
    while p[line[-1]] != root:
        line.append(p[line[-1]])
    return line


def encode(row, pairs):
    # A nested list records the ordered tree. None is one of the free ends.
    t = transpositions(pairs)
    rotation = apply(successor(row), pairs)
    tree, rest = split_forest(rotation, pairs)
    free = transpositions(rest)
    assert len(tree) + 1 == len(list(cycles(rotation)))
    assert len(rest) % 2 == 0
    names = []
    stubs = []

    def visit(dart, root):
        line = orbit(rotation, dart)
        if not root:
            names.append(dart)
            line = line[1:]
        children = []
        for i in line:
            names.append(i)
            if i in free:
                stubs.append(i)
                children.append(None)
            else:
                children.append(visit(t[i], False))
        return children

    shape = visit(row[-1], True)
    assert sorted(names) == sorted(row)
    pairing = [stubs.index(free[i]) for i in stubs]
    return shape, pairing, names.index(row[0])


def decode(row, shape, pairing, start):
    rotation = {}
    stubs = []
    t = {}
    counter = iter(range(len(row)))

    def visit(children, parent=None):
        line = []
        if parent is not None:
            entry = next(counter)
            line.append(entry)
            t[entry] = parent
            t[parent] = entry
        for child in children:
            i = next(counter)
            line.append(i)
            if child is None:
                stubs.append(i)
            else:
                visit(child, i)
        rotation.update(successor(line))

    visit(shape)
    for i, j in enumerate(pairing):
        t[stubs[i]] = stubs[j]
    h = {i: rotation[j] for i, j in t.items()}
    names = dict(zip(orbit(h, start), row, strict=True))
    return {names[i]: names[j] for i, j in t.items()}


def check(groups):
    r = sum(map(len, groups))
    u = successor(list(range(2 * r)))
    p = u
    final = apply(u, [e for group in groups for e in group])
    costs = []
    for index, group in enumerate(groups):
        remaining = [e for layer in groups[index:] for e in layer]
        beta = len(split_forest(final, remaining)[1])
        joins = (len(remaining) + len(list(cycles(p))) - len(list(cycles(final)))) // 2
        assert 0 <= joins <= beta
        tree, rest = split_forest(p, group)
        q = apply(p, tree)
        assert len(list(cycles(q))) == len(list(cycles(p))) - len(tree)
        free = transpositions(rest)
        reconstructed = transpositions(tree)
        cost = len(tree)
        for cycle in cycles(q):
            row = [x for x in cycle if x in free]
            if not row:
                continue
            pairs = [(i, j) for i, j in rest if i in row]
            encoded = encode(row, pairs)
            reconstructed.update(decode(row, *encoded))
            cost += len(encoded[1]) // 4
        assert reconstructed == transpositions(group)
        next_perm = apply(p, group)
        assert 2 * cost == len(group) + len(list(cycles(p))) - len(
            list(cycles(next_perm))
        )
        costs.append((cost, joins))
        p = next_perm
    assert p == final
    for i, (_, joins) in enumerate(costs):
        assert joins == sum(j for j, _ in costs[i:])


def main():
    rng = Random(1724)
    for sizes in ([1], [2], [13], [1, 1, 2, 7, 9], [3, 5, 15, 17, 23]):
        for _ in range(20):
            darts = rng.sample(range(2 * sum(sizes)), 2 * sum(sizes))
            check([[(darts.pop(), darts.pop()) for _ in range(s)] for s in sizes])
    print("Suffix bounds, forest splits and recovery from the tree records passed.")


if __name__ == "__main__":
    main()
