"""Compare complete coloured, shored maps in the strengthened one-face stock."""

from itertools import combinations

from regina import engine as regina

from verify_factorial_sphere_peripheral_profile import lift, unbranched_voltage
from verify_flag_origami_realization import flag_matchings
from verify_full_wreath_native_doubling import compose, cycles, inverse
from verify_prime_block_symmetric_monodromy import insert_melon


def prepare(signature):
    t = regina.Triangulation3.fromIsoSig(signature)
    assert t.countVertices() == 1
    assert t.vertex(0).buildLink().isoSig() == "mvLLLwQchgijklffbebbf"
    t.subdivide()
    f = next(f for f in t.triangles()
             if sorted(f.vertex(i).degree() for i in range(3)) == [12, 24, 32]
             and sorted(f.edge(i).degree() for i in range(3)) == [4, 4, 6])
    return t, f.index(), unbranched_voltage(t, f.index())


def canonical_pair(p, q):
    unseen = set(range(len(p)))
    components = []

    def rooted(start):
        order = [start]
        numbering = {start: 0}
        code = []
        for site in order:
            for target in (p[site], q[site]):
                if target not in numbering:
                    numbering[target] = len(order)
                    order.append(target)
                code.append(numbering[target])
        return tuple(code), order

    while unseen:
        first, sites = rooted(min(unseen))
        unseen.difference_update(sites)
        components.append(min([first] + [rooted(i)[0] for i in sites[1:]]))
    return sorted(components)


def four_maps(t):
    rows = [list(range(12*t.size())), *map(list, flag_matchings(t))]
    x = compose(inverse(rows[2]), rows[3])
    marker = min(min(c) for c in cycles(x) if len(c) == 4)
    insert_melon(rows, 0, marker)
    maps = []
    for i, j, k in combinations(range(4), 3):
        back = inverse(rows[i])
        maps.append(canonical_pair(compose(back, rows[j]), compose(back, rows[k])))
    return maps


if __name__ == "__main__":
    inputs = [prepare(sig) for sig in ("dLQbcbchxcb", "dLQabccbcor")]
    for matching in ((1, 0), (2, 3, 0, 1)):
        maps = []
        for index, (t, face, voltage) in enumerate(inputs):
            result = lift(t, face, voltage, matching)
            group = result.group()
            group.simplify()
            assert group.countRelations() == 0 and group.countGenerators() == index*len(matching)//2
            maps.append(four_maps(result))
        assert maps[0] == maps[1]
        print("All four promoted maps agree at natural symmetric degree", 864*len(matching)+1)
