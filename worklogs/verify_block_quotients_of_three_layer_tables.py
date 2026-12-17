"""Check the cyclic reduction and the exact coprime-degree lift test."""

from itertools import combinations, permutations
from random import Random

from verify_cotree_relations_in_the_three_layer_braid import involutions
from verify_fixed_group_six_return_counts import orbit_count
from verify_six_sheet_three_page_returns import cycles, inverse, path
from verify_three_layer_braid_inverses import comparison


def involution_tuples(n):
    for mates in involutions(list(range(n))):
        yield tuple(mates[i] for i in range(n))


def comparison_map(x, y):
    h = path(x, y)
    x_prime = path(h, x, inverse(h))
    return x_prime, path(x_prime, inverse(y))


def planar(x, y):
    x_prime, r = comparison_map(x, y)
    return (sum(len(list(cycles(g))) for g in (x_prime, y, r))
            == len(x) + 2 * orbit_count((x_prime, y)))


def first_betti(images, words):
    # Binary boundary columns of the actual first returns in a connected free table.
    n = len(next(iter(images.values())))
    moves = dict(images)
    moves.update((s.upper(), inverse(g)) for s, g in images.items())
    offsets = {s: i*n for i, s in enumerate(images)}
    pivots = {}
    for word in words:
        for orbit in cycles(path(*(moves[s] for s in word))):
            column = 0
            for start in orbit:
                point = start
                for symbol in word:
                    dest = moves[symbol][point]
                    source = point if symbol.islower() else dest
                    column ^= 1 << (source + offsets[symbol.lower()])
                    point = dest
            while column:
                pivot = column.bit_length() - 1
                if pivot not in pivots:
                    pivots[pivot] = column
                    break
                column ^= pivots[pivot]
    return (len(images)-1)*n + 1 - len(pivots)


def check_blocks(x, y, r):
    n = len(x)
    unit = tuple(range(n))
    h = path(x, y)
    b = path(inverse(h), y, h)
    a = path(x, b)
    assert path(inverse(h), r, h) == a
    assert path(a, a) == unit
    assert path(a, y, a) == path(b, y, b, y, b)
    z = path(y, b, y, b, y, b)
    assert z == path(y, a, y, a)

    blocks = list(cycles(z))
    width = len(blocks[0])
    assert all(len(block) == width for block in blocks)
    coordinates = {s: (i, t) for i, block in enumerate(blocks)
                   for t, s in enumerate(block)}
    quotient = []
    for g in (a, b, y):
        assert path(g, z, g) == inverse(z)
        action = []
        for block in blocks:
            dest, phase = coordinates[g[block[0]]]
            assert all(g[s] == blocks[dest][(phase - t) % width]
                       for t, s in enumerate(block))
            action.append(dest)
        quotient.append(tuple(action))
    aa, bb, yy = quotient
    size = len(blocks)
    trivial = tuple(range(size))
    assert path(aa, yy, aa, yy) == path(bb, yy, bb, yy, bb, yy) == trivial

    fixed_sides = sum(p[i] == i for p in quotient for i in range(size))
    vertices = sum(orbit_count(pair) for pair in combinations(quotient, 2))
    chi = vertices - (3*size + fixed_sides)//2 + size
    surface_betti = (1 if fixed_sides else 2) - chi
    assert 0 <= surface_betti <= first_betti(dict(x=x, y=y), ("x", "y", "xyxYXY"))
    return width, surface_betti


def cyclic_reduction():
    for n in range(1, 7):
        unit = tuple(range(n))
        stock = list(involution_tuples(n))
        good = nontrivial = max_betti = 0
        for x in permutations(range(n)):
            for y in stock:
                _, r = comparison_map(x, y)
                if path(r, r) != unit or orbit_count((x, y)) != 1:
                    continue
                width, betti = check_blocks(x, y, r)
                good += 1
                nontrivial += width > 1
                max_betti = max(max_betti, betti)
        print('degree, admissible labelled actions, nontrivial cyclic blocks, '
              'largest surface Betti number:', n, good, nontrivial, max_betti)


def signed_lift(x, y):
    n = len(x)
    return (tuple(x[i]*3 + (l+1) % 3 for i in range(n) for l in range(3)),
            tuple(y[i]*3 + (-l) % 3 for i in range(n) for l in range(3)))


def check_quotients():
    tests = 0
    for q in (1, 2, 4, 5, 7, 8, 10):
        unit = tuple(range(q))
        x = unit[1:] + unit[:1]
        for y in involution_tuples(q):
            _, r = comparison_map(x, y)
            assert planar(*signed_lift(x, y)) == (path(r, r) == unit)
            tests += 1
    print('Coprime full-cycle/involution pairs with exact lift criterion:', tests)

    totals = [0, 0]
    for m in range(1, 6):
        for pi in permutations(range(m)):
            for mu in involution_tuples(m):
                _, _, pair = comparison(pi, mu)
                if pair is None:
                    continue
                x, y = pair
                for q in range(1, len(x)):
                    if len(x) % q or any(y[i] % q != y[i % q] % q for i in range(len(x))):
                        continue
                    down_x = tuple((i+1) % q for i in range(q))
                    down_y = tuple(y[i] % q for i in range(q))
                    assert planar(down_x, down_y)
                    if q % 3:
                        _, r = comparison_map(down_x, down_y)
                        assert path(r, r) == tuple(range(q))
                    else:
                        p = tuple(down_y[3*i+1]//3 for i in range(q//3))
                        u = tuple(down_y[3*i]//3 for i in range(q//3))
                        assert comparison(p, u)[2] == (down_x, down_y)
                    totals[q % 3 == 0] += 1
    print('Proper projections of planar charts, coprime and divisible by three:', *totals)


def six_word_surface_quotients():
    rng = Random(57413)
    checked = max_lower = 0
    for sheets in (3, 5, 7, 9):
        identity = tuple(range(sheets))
        step = identity[1:] + identity[:1]
        for trial in range(20):
            z = inverse(step) if trial % 2 else tuple(rng.sample(identity, sheets))
            differences = (step, z, path(step, inverse(z)))
            twice_genus = 2 + sheets - sum(len(list(cycles(t))) for t in differences)
            for width in (2, 3, 5):
                images = {}
                for letter, base in zip("xyz", (identity, step, z)):
                    # Arbitrary per-block translations; x always acts transitively
                    # on each of its blocks, so the whole table is connected.
                    offsets = [1 if letter == "x" else rng.randrange(width) for _ in base]
                    signs = [1 if letter == "x" else rng.choice((-1, 1)) for _ in base]
                    images[letter] = tuple(base[i]*width + (signs[i]*j+offsets[i]) % width
                                           for i in identity for j in range(width))
                assert orbit_count(tuple(images.values())) == 1
                betti = first_betti(images, ("x", "y", "z", "xY", "xZ", "yZ"))
                assert betti >= twice_genus
                checked += 1
                max_lower = max(max_lower, twice_genus)
    print("Six-return block tables, largest forced binary rank:", checked, max_lower)


def twisted_fibres():
    rng = Random(35712)
    checked = nonidentity = 0
    for n in range(2, 6):
        perms = list(permutations(range(n)))
        unit = perms[0]
        for _ in range(15):
            u, v = rng.choice(perms), rng.choice(perms)
            group = {unit}
            pending = [unit]
            while pending:
                h = pending.pop()
                for g in (u, v):
                    hg = path(h, g)
                    if hg not in group:
                        group.add(hg)
                        pending.append(hg)
            def conjugate(h, g):
                return path(inverse(g), h, g)
            centralizer = [c for c in perms if conjugate(u, c) == u and conjugate(v, c) == v]
            classes = {min(conjugate(c, k) for k in centralizer) for c in centralizer}
            fibres = {}
            for x in perms:
                key = (conjugate(u, x), conjugate(v, x))
                if key[0] in group and key[1] in group:
                    fibres.setdefault(key, []).append(x)
            for solutions in fibres.values():
                x0 = solutions[0]
                orbits = {min(conjugate(x, c) for c in centralizer) for x in solutions}
                fixed = sum(min(conjugate(conjugate(c, x0), k) for k in centralizer) == c
                            for c in classes)
                assert len(orbits) == fixed
                checked += 1
                nonidentity += fixed < len(classes)
    print("Normalizer cosets, with a nontrivial action on conjugacy classes:", checked, nonidentity)


def primitive_spheres():
    from verify_full_wreath_native_doubling import triangulation
    from verify_two_block_cubic_six_words import filled_group

    checked = 0
    for n in range(3, 9):
        unit = tuple(range(n))
        x = unit[1:] + unit[:1]
        u = (1, 0) + unit[2:]
        for i, j in combinations(range(n), 2):
            v = list(unit)
            v[i], v[j] = v[j], v[i]
            if tuple(v) == u:
                continue
            images = dict(x=x, y=u, z=tuple(v))
            group = filled_group(images, ("x", "y", "z", "xY", "xZ", "yZ"))
            group.simplify()
            assert group.countGenerators() == 0
            t = triangulation((x, u, tuple(v), unit))
            assert t.isValid() and t.isClosed() and t.isSphere()
            checked += 1
    print("Primitive transposition examples with native sphere recognition:", checked)


if __name__ == '__main__':
    cyclic_reduction()
    check_quotients()
    six_word_surface_quotients()
    twisted_fibres()
    primitive_spheres()
