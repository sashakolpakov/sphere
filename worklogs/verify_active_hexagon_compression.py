"""Check the free-factor formula and zero-extra-sheet joins using signed group presentations."""
from verify_quartic_dihedral_mother import integral_presentation
from verify_two_rail_involution_path import inverse, product


def components(*moves):
    owner = {}
    for root in range(len(moves[0])):
        if root in owner:
            continue
        owner[root] = root
        queue = [root]
        for site in queue:
            for move in moves:
                target = move[site]
                if target not in owner:
                    owner[target] = root
                    queue.append(target)
    return tuple(owner[i] for i in range(len(moves[0])))


def first_return(move, darts):
    names = {site: i for i, site in enumerate(darts)}
    induced = []
    for site in darts:
        target = move[site]
        while target not in names:
            target = move[target]
        induced.append(names[target])
    return tuple(induced)


def hexagons(count):
    b = (5, 2, 1, 4, 3, 0)
    c = (1, 0, 3, 2, 5, 4)
    return tuple(tuple(6*j+i for j in range(count) for i in move) for move in (b, c))


def bridge(p, b, c, left, right):
    x = len(p)
    p, b, c = list(p), list(b), list(c)
    p.extend([p[left], p[right]])
    p[left], p[right] = x, x+1
    b.extend((x+1, x))
    c.extend((x+1, x))
    return tuple(p), tuple(b), tuple(c)


def check(blocks, extra):
    b, c = hexagons(blocks)
    p = c
    seams = [(6*i, 6*(i+1)) for i in range(blocks-1)]
    seams += [(2, 6*i+2) for i in range(1, extra+1)]
    for left, right in seams:
        p, b, c = bridge(p, b, c, left, right)
    darts = [i for i in range(len(c)) if b[i] != c[i]]
    small_p, small_b, small_c = (first_return(move, darts) for move in (p, b, c))
    assert first_return(product(p, product(c, b)), darts) == product(small_p, product(small_c, small_b))
    u = len(set(components(p, c)))
    r = len(set(components(small_p, small_c)))
    z = len(set(components(small_p, small_b, small_c)))
    defect = r - u - z + 1
    assert z == blocks and defect == extra
    group = integral_presentation(product(c, inverse(p)), b, c)
    assert group.countRelations() == 0 and group.countGenerators() == defect
    if defect == 0:
        starts = list(range(0, 6*blocks, 6))
        joined = list(small_p)
        for old, new in zip(starts, starts[1:]):
            joined[old], joined[new] = joined[new], joined[old]
        assert len(set(components(joined, small_b, small_c))) == 1
        group = integral_presentation(product(small_c, inverse(joined)), small_b, small_c)
        assert group.countGenerators() == 0
        for old, new in reversed(list(zip(starts, starts[1:]))):
            joined[old], joined[new] = joined[new], joined[old]
        assert tuple(joined) == small_p
    return defect


if __name__ == "__main__":
    for blocks in (2, 3, 5, 8):
        print(f"{blocks} regular blocks, free quotient ranks {[check(blocks, j) for j in range(blocks)]}")
