"""Check the exact binary rank and the two-list alignment on pure cyclic rails."""
from functools import cache
from itertools import permutations, product

from verify_clock_cycle_substitution import cycles, six_word_nullity
from verify_opposite_clocks_on_two_lobes import compose, inv, length, planar


@cache
def parity_space(row):
    masks = [sum(1 << i for i in part) for part in cycles(row)]
    return frozenset(x for x in range(1 << len(row))
                     if all((x & mask).bit_count() % 2 == 0 for mask in masks))


def rank(items):
    basis = {}
    for x in items:
        while x:
            bit = x.bit_length()
            if bit not in basis:
                basis[bit] = x
                break
            x ^= basis[bit]
    return len(basis)


@cache
def components(p, q):
    unused = set(range(len(p)))
    result = []
    while unused:
        block = [unused.pop()]
        for i in block:
            for j in (p[i], q[i]):
                if j in unused:
                    unused.remove(j)
                    block.append(j)
        result.append(tuple(block))
    return tuple(result)


def check_alignment(b, c, defect):
    d = len(b[0])
    numerical = list(cycles(c[1])[0])
    qpos = {site: j for j, site in enumerate(numerical)}
    aligned = {}
    common = [(b[1], b[1], set(range(d))), (c[0], c[0], set(range(d)))]
    named_cycles = 0
    for p, q in zip(b[2:], c[2:]):
        good = set()
        for block in components(p, q):
            support = set(block)
            pbits = [cyc for cyc in cycles(p) if cyc[0] in support]
            qbits = [cyc for cyc in cycles(q) if cyc[0] in support]
            if len(pbits) + len(qbits) == 2:
                assert all(p[i] == q[i] for i in support)
                good.update(support)
            else:
                named_cycles += len(pbits) + len(qbits)
                aligned.update((i, qpos[i]) for i in support)
        common.append((p, q, good))
    assert named_cycles <= 3 * defect
    if not aligned:
        aligned[0] = qpos[0]
    front = list(aligned)
    for i in front:
        for p, q, good in common:
            if i in good:
                j = p[i]
                target = qpos[q[numerical[aligned[i]]]]
                if j in aligned:
                    assert aligned[j] == target
                else:
                    front.append(j)
                    aligned[j] = target
    assert aligned == qpos


def check(d, layers):
    sy = tuple(permutations(range(d)))
    p = tuple(range(1, d)) + (0,)
    shift = tuple((j+d) % (layers*d) for j in range(layers*d))
    admissible = exact = aligned = 0

    def sew(fibres):
        return tuple(j*d + x for j, row in enumerate(fibres) for x in row)

    for b_rest in product(sy, repeat=layers-1):
        b = (p, *b_rest)
        big_b = sew(b)
        if not planar(shift, big_b):
            continue
        assert all(planar(inv(p), row) for row in b_rest)
        for q in sy:
            if length(q) != d-1 or not planar(b[1], q):
                continue
            for c_rest in product(sy, repeat=layers-1):
                c = (c_rest[0], q, *c_rest[1:])
                if any(not planar(x, y) for x, y in zip(b, c)):
                    continue
                big_c = sew(c)
                if not planar(shift, big_c):
                    continue
                assert all(planar(inv(q), row) for row in c_rest)
                admissible += 1
                spaces = [parity_space(x) & parity_space(y) for x, y in zip(b, c)]
                predicted = d-1-rank(set.union(*map(set, spaces)))
                assert predicted == six_word_nullity((shift, big_b, big_c))
                exact += 1
                if predicted == 0:
                    e = length(b[1]) + length(c[0]) - 2*rank(
                        parity_space(b[1]) & parity_space(c[0]))
                    check_alignment(b, c, e)
                    aligned += 1
    return admissible, exact, aligned


def check_square_family(m):
    from verify_simultaneous_cube_insertions import material

    d = 4*m
    u, v, x, y, carry = [list(range(d)) for _ in range(5)]
    for i in range(m):
        a, b, c, d0 = range(4*i, 4*i+4)
        u[b], u[d0] = d0, b
        u[c] = carry[c] = 4*((i+1) % m)+2
        v[c], v[d0] = d0, c
        x[a], x[b], x[c], x[d0] = b, a, d0, c
        y[a], y[b], y[c], y[d0] = d0, c, b, a
    u, v, x, y, carry = map(tuple, (u, v, x, y, carry))
    p = compose(x, inv(u))
    q = compose(compose(v, y), carry)
    assert length(p) == length(q) == d-1
    assert planar(v, p) and planar(u, q)
    known = set.union(*(set(part) for part in components(u, v) if len(part) > 1))
    assert len(known) == 3*m
    coordinates = list(cycles(q)[0])
    qpos = {site: k for k, site in enumerate(coordinates)}
    for site in set(range(d)) - known:
        visited = x[site]
        assert visited in known
        visited = y[coordinates[qpos[visited]]]
        assert visited in known
        visited = x[visited]
        assert visited in known
        assert qpos[y[coordinates[qpos[visited]]]] == qpos[site]
    shift = tuple((i+d) % (3*d) for i in range(3*d))
    rows = (shift, p+tuple(d+i for i in u)+tuple(2*d+i for i in x),
            v+tuple(d+i for i in q)+tuple(2*d+i for i in y))
    assert six_word_nullity(rows) == 0
    assert material(rows).isSphere()


if __name__ == '__main__':
    for d, layers in ((3, 3), (3, 4), (4, 2)):
        print(d, layers, check(d, layers))
    for packets in range(1, 9):
        check_square_family(packets)
    print("Square families checked through eight packets")
