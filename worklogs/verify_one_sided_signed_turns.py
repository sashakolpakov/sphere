"""Check the one-sided signed words, nullity bound and rooted tree code.

Run python3 -B worklogs/verify_one_sided_signed_turns.py.
"""

from functools import reduce
from math import gcd
from operator import xor
from random import Random

from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm
from verify_two_block_return_endomorphism import eliminate


def circuit(p, start):
    out = [start]
    while p[out[-1]] != start:
        out.append(p[out[-1]])
    return out


def power(g, r, offset):
    out = list(g)
    for part in orbits(g):
        for i, t in enumerate(part):
            out[t] = part[(i + offset - r[t]) % len(part)]
    return tuple(out)


def rank(rows):
    basis = {}
    for x in rows:
        while x:
            if x.bit_length() not in basis:
                basis[x.bit_length()] = x
                break
            x ^= basis[x.bit_length()]
    return len(basis)


def rooted_map(B, tau, root):
    # A depth-first spanning tree containing the distinguished edge.
    # At each extra edge, its two stub visits must nest.
    seen = [set(), set()]
    opened = set()
    stack = []

    def visit(side, anchor, first=False):
        around = circuit((B, tau)[side], anchor)
        assert not seen[side].intersection(around)
        seen[side].update(around)
        code = []
        for i in around[0 if first else 1 :]:
            if i not in seen[1 - side]:
                code.append(visit(1 - side, i))
            elif i not in opened:
                opened.add(i)
                stack.append(i)
                code.append("(")
            else:
                assert stack.pop() == i
                code.append(")")
        return tuple(code)

    code = visit(0, root, True)
    assert seen[0] == seen[1] and not stack
    return code


def outgoing(B, tau, root, first):
    seen = {root}
    queue = [root]
    used = set() if first else set(circuit(tau, root))
    for i in queue:
        if i not in used:
            used.update(circuit(tau, i))
            yield i
        for j in B[i], tau[i]:
            if j not in seen:
                seen.add(j)
                queue.append(j)
    assert used == seen


def encode(B, tau, g, r):
    covered = set()

    def component(root, first=False):
        code = rooted_map(B, tau, root)
        children = []
        for i in outgoing(B, tau, root, first):
            group = circuit(g, i)
            assert not covered.intersection(group)
            covered.update(group)
            l = len(group)
            b = gcd(l, r[i])
            trees = [component(group[j]) for j in range(1, b)]
            children.append((l, r[i] % l, tuple(trees)))
        return code, tuple(children)

    result = component(0, True)
    assert covered == set(g)
    return result


def decode(record):
    B, tau, g, r = {}, {}, {}, {}
    sites = 0

    def new_site():
        nonlocal sites
        i = sites
        sites += 1
        return i

    def component(data, first=False):
        code, children = data
        stack = []

        def read(side, node, anchor=None):
            around = [] if anchor is None else [anchor]
            for child in node:
                if child == ")":
                    around.append(stack.pop())
                    continue
                i = new_site()
                around.append(i)
                if child == "(":
                    stack.append(i)
                else:
                    read(1 - side, child, i)
            rot = (B, tau)[side]
            for i, j in zip(around, around[1:] + around[:1]):
                assert i not in rot
                rot[i] = j
            return around[0]

        root = read(0, code)
        assert not stack
        for i, data_g in zip(outgoing(B, tau, root, first), children, strict=True):
            l, residue, trees = data_g
            b = gcd(l, residue)
            assert len(trees) == b - 1
            starts = [i] + [component(tree) for tree in trees]
            ordered = [None] * l
            for j, start in enumerate(starts):
                part = circuit(tau, start)
                assert len(part) == l // b
                for a, x in enumerate(part):
                    k = (j - residue * a) % l
                    assert ordered[k] is None
                    ordered[k] = x
            for x, y in zip(ordered, ordered[1:] + ordered[:1]):
                assert x not in g
                g[x], r[x] = y, residue
        return root

    root = component(record, True)
    f = {i: B[tau[i]] for i in g}
    L = {i: f[g[i]] for i in g}
    order = circuit(L, root)
    assert len(order) == sites
    name = {x: i for i, x in enumerate(order)}
    numbered = tuple(tuple(name[p[i]] for i in order) for p in (B, f, g))
    return *numbered, tuple(r[i] for i in order)


def check(g, r, rng, passing=False):
    n = len(g)
    L = tuple((i + 1) % n for i in range(n))
    pi, tau = power(g, r, 1), power(g, r, 0)
    B = mul(L, inv(pi))
    f = mul(B, tau)
    assert mul(f, g) == L
    assert mul(f, f, g, inv(L), inv(g), inv(tau), g) == B
    P, T, k = cycles(pi), cycles(tau), cycles(g)
    assert cycles(B) + P == n + 1
    parts = list(orbits(B, tau))
    c = len(parts)
    beta = T - k - c + 1
    delta = n + 2 * c - cycles(B) - T - cycles(f)
    assert beta >= 0 and delta >= 0

    # Free bits on all but the last pi-cycle in each g-cycle.
    x = [0] * n
    residues = [0] * n
    dim = 0
    for J in orbits(g):
        q = gcd(len(J), r[J[0]] - 1)
        values = [1 << j for j in range(dim, dim + q - 1)]
        dim += q - 1
        values.append(reduce(xor, values, 0))
        for j, i in enumerate(J):
            assert r[i] == r[J[0]]
            residues[i] = r[i] % len(J)
            x[i] = values[j % q]
    assert dim == P - k == rank(x)
    assert all(x[i] == x[pi[i]] for i in range(n))
    for section in [*orbits(tau), *parts]:
        assert reduce(xor, (x[i] for i in section), 0) == 0

    sums = []
    words = []
    restricted = []
    back = inv(f)
    pins = set()
    if passing:
        for J in orbits(g):
            if r[J[0]] == 3:
                pins.add(next(i for i in J if f[i] == i))
    for K in orbits(f):
        turns = int(K[0] in pins) if passing else rng.randrange(4)
        s = 1 + turns * len(K)
        total = reduce(xor, (x[i] for i in K), 0)
        sums.append(total)
        for j in K:
            i = tau[j]
            left, right = [], []
            a, b = i, B[i]
            for _ in range(r[i]):
                a = g[a]
                left.append(a)
            for _ in range(s):
                b = back[b]
                right.append(b)
            assert left[-1] == right[-1] == j
            order = circuit(g, j)
            assert left[:-1] == [order[z % len(order)] for z in range(1 - r[j], 0)]
            assert right[:-1] == circuit(back, j) * turns
            assert reduce(xor, (x[t] for t in left[:-1]), 0) == 0
            restricted.append(total if turns % 2 else 0)
            words.append(
                [t + 1 for t in left[:-1]] + [-1 - t for t in reversed(right[:-1])]
            )
    assert rank(restricted) <= rank(sums) <= cycles(f) - c
    rows = [reduce(xor, (1 << (abs(t) - 1) for t in w), 0) for w in words]
    assert n - rank(rows) >= dim - rank(restricted) >= beta + delta
    if passing:
        assert rank(rows) == n
        eliminate(words, n)
    if beta + delta == 0:
        record = encode(B, tau, g, r)
        assert decode(record) == (B, f, g, tuple(residues))
    return beta, delta


def example(specs, rng, nested=False, defect=None):
    # For each g-cycle place its pi-cycles in consecutive intervals.
    # Their initial sites lie on one tau-orbit in reverse cyclic order.
    order, groups, lengths = [], [], []
    for l, r in specs:
        base = len(order)
        groups.append(tuple(range(base, base + l)))
        lengths.extend([r] * l)
        q = gcd(l, r - 1)
        starts = [j * r % l for j in range(q)]
        if defect == "split":
            starts[1] = 1
        if defect == "reverse":
            starts.reverse()
        piece = [
            base + (start + (1 - r) * j) % l for start in starts for j in range(l // q)
        ]
        position = rng.randrange(base + 1) if nested else base
        order[position:position] = piece
    n = len(order)
    origin = rng.randrange(n)
    name = inv(tuple(order[origin:] + order[:origin]))
    g = perm(n, *(tuple(name[x] for x in block) for block in groups))
    return g, [lengths[x] for x in inv(name)]


def main():
    rng = Random(93071)
    for specs in [[(1, 2)], [(6, 3)], [(6, 3), (5, 2), (6, 3)]]:
        assert check(*example(specs, rng), rng, passing=True) == (0, 0)
    specs = [(1, 1), (4, 1), (6, 3), (9, 4), (8, 7), (12, 17), (10, 20)]
    for _ in range(10):
        rng.shuffle(specs)
        assert check(*example(specs, rng, nested=True), rng) == (0, 0)
    assert check(*example([(6, 3)], rng, defect="split"), rng) == (1, 0)
    assert check(*example([(9, 4)], rng, defect="reverse"), rng) == (0, 2)
    print("One-sided turns, independent rank losses and rooted tree recovery verified.")


if __name__ == "__main__":
    main()
