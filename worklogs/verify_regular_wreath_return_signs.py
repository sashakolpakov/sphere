"""Compare block sign predictions with based sheet returns and normal closures."""

from itertools import combinations, product
from math import factorial
from random import Random

from sympy.combinatorics import Permutation, PermutationGroup


def mul(top, x, y):
    if top == "klein":
        return x ^ y
    if top == "dihedral":
        return (x % 4 + (-1) ** (x // 4) * (y % 4)) % 4 + 4 * ((x // 4) ^ (y // 4))
    return (x + y) % top


def size(top):
    return {"dihedral": 8, "klein": 4}.get(top, top)


def wreath(top, b, shift, local):
    return Permutation([
        b * mul(top, shift, t) + local[t][i]
        for t in range(size(top)) for i in range(b)
    ])


def sign_mask(p, a, b):
    mask = 0
    for t in range(a):
        image = [p(t * b + i) - t * b for i in range(b)]
        assert sorted(image) == list(range(b))
        if Permutation(image).signature() < 0:
            mask |= 1 << t
    return mask


def basis(values):
    pivots = {}
    for v in values:
        while v:
            i = v.bit_length() - 1
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    # Reduce higher rows for literal span comparison.
    for i in sorted(pivots):
        for j in pivots:
            if j > i and pivots[j] & (1 << i):
                pivots[j] ^= pivots[i]
    return sorted(pivots.values())


def check(top, b, words, full_group=None):
    a = size(top)
    n = a * b
    identity = list(range(b))
    internal_id = [identity] * a
    direct, predicted, returns = [], [], []
    for w in words:
        shift = w(0) // b
        top_perm = Permutation([mul(top, shift, t) for t in range(a)])
        h = int(top_perm.order())
        block_law = w**h
        raw = sign_mask(block_law, a, b)
        for t in range(a):
            cycles = Permutation([block_law(t * b + i) % b for i in range(b)])
            if any(len(c) % 2 for c in cycles.full_cyclic_form):
                moved = sum(
                    ((raw >> mul(top, t, j)) & 1) << j for j in range(a)
                )
                predicted.append(moved)

        for cycle in w.full_cyclic_form:
            sheet = cycle[0]
            t, i = divmod(sheet, b)
            transport = wreath(top, b, t, internal_id)
            if i:
                transport = transport * Permutation(t * b, sheet, size=n)
            assert transport(0) == sheet
            based = transport * w**len(cycle) * ~transport
            assert based(0) == 0
            direct.append(sign_mask(based, a, b))
            returns.append(based)
    assert basis(direct) == basis(predicted)
    passes = len(basis(direct)) == a
    if b % 2 and a & (a - 1) == 0:
        assert passes == any(w(0) // b == 0 and w.signature() == -1 for w in words)
    if full_group is not None:
        assert full_group.order() == a * factorial(b) ** a
        stabilizer = full_group.stabilizer(0)
        normal = stabilizer.normal_closure(returns)
        assert passes == (normal.order() == stabilizer.order())
    return passes


def four_colours(top, b, examples):
    a = size(top)
    identity = list(range(b))
    blocks = [identity] * a
    one = wreath(top, b, 0, blocks)
    r = wreath(top, b, 1, blocks)
    s = wreath(top, b, 0, [identity[1:] + [0], *blocks[1:]])
    u = wreath(top, b, 0, [[1, 0, *identity[2:]], *blocks[1:]])
    for inputs, expected in examples(r, s, u):
        colours = [one, *inputs]
        words = [left * ~right for left, right in combinations(colours, 2)]
        assert check(top, b, words, PermutationGroup(inputs)) == expected


def check_mass(top, shifts, d):
    # Generate each subgroup in the binary wreath quotient independently.
    a = size(top)
    k = 1 << a
    table = []
    for element in range(a * k):
        t, v = divmod(element, k)
        row = []
        for other in range(a * k):
            u, w = divmod(other, k)
            shifted = sum(((w >> j) & 1) << mul(top, t, j) for j in range(a))
            row.append(mul(top, t, u) * k + (v ^ shifted))
        table.append(row)
    full = passed = 0
    frequencies = {}
    for masks in product(range(k), repeat=3):
        generators = [t * k + v for t, v in zip(shifts, masks)]
        reached = {0}
        frontier = [0]
        while frontier:
            here = frontier.pop()
            for g in generators:
                other = table[here][g]
                if other not in reached:
                    reached.add(other)
                    frontier.append(other)
        if len(reached) < a * k:
            continue
        signs = tuple(v.bit_count() % 2 for v in masks)
        top_signs = [(0, 0), *zip(shifts, signs)]
        passed += any(t == u and x != y for (t, x), (u, y) in combinations(top_signs, 2))
        frequencies[signs] = frequencies.get(signs, 0) + 1
        full += 1
    c = len(set((0, *shifts)))
    assert full and passed * (8 - 2**d) == full * (8 - 2**(c - 1))
    assert len(frequencies) == 8 - 2**d and len(set(frequencies.values())) == 1
    return full, passed


def check_nonregular(a, b):
    n = a * b
    one = Permutation(list(range(n)))
    top_cycle = Permutation([((t + 1) % a) * b + j for t in range(a) for j in range(b)])
    top_swap = Permutation([(1 - t if t < 2 else t) * b + j
                            for t in range(a) for j in range(b)])
    local = Permutation(0, 1, size=n) * Permutation(*range(b, 2 * b), size=n)
    colours = [one, top_cycle, top_swap, local]
    group = PermutationGroup(colours)
    assert group.order() == factorial(b) ** a * factorial(a)
    access = {0: one}
    todo = [0]
    for i in todo:
        for p in colours:
            j = p(i)
            if j not in access:
                todo.append(j)
                access[j] = access[i] * p
    assert len(access) == n
    returns = []
    for left, right in combinations(colours, 2):
        word = left * ~right
        for cycle in word.full_cyclic_form:
            t = access[cycle[0]]
            element = t * word**len(cycle) * ~t
            assert element(0) == 0
            returns.append(element)
    stabilizer = group.stabilizer(0)
    assert stabilizer.normal_closure(returns).order() == stabilizer.order()


if __name__ == "__main__":
    four_colours(4, 7, lambda r, s, u: [
        ([r, s, u], True), ([r, r**2 * s, r**3 * u], False)
    ])
    for a in (3, 4):
        check_nonregular(a, 7)
    print("Verified the nonregular block actions of S3 and S4 at fibre size seven.")
    rng = Random(79)
    count = 0
    for top in (2, 3, 4, "dihedral"):
        a = size(top)
        for b in (6, 7):
            for _ in range(12):
                words = [
                    wreath(top, b, rng.randrange(a),
                           [rng.sample(range(b), b) for _ in range(a)])
                    for _ in range(4)
                ]
                check(top, b, words)
                count += 1
    print(f"Agreed on {count} sign spaces and both full-image six-return normal closures.")
    for top, shifts, d in [
        (1, (0, 0, 0), 0), (4, (1, 0, 0), 1), (4, (1, 2, 0), 1),
        (4, (1, 2, 3), 1), ("klein", (1, 2, 0), 2), ("klein", (1, 2, 3), 2)
    ]:
        full, passed = check_mass(top, shifts, d)
        print(f"{top} with shifts {shifts}: {passed}/{full} full signed lifts pass.")
