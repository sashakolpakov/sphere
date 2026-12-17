"""Classify the component types of all 22 ordinary and giant K terminals."""

from collections import Counter
from itertools import combinations

from verify_double_switch_seam_transfer import BANK_ORDER, data
from verify_primitive_fills_of_the_full_height_root import Components
from verify_reversing_cycle_registrations import inverse


def terminal_types():
    c, sites, _ = data((0,), opened=True)
    n = len(sites)
    total = len(c)
    terminal = {site: 4*(14*n+i)+2 for site, i in sites.items()}
    # Remove K on the real phases too by undoing the dart conjugation.
    move = list(range(total))
    for (role, j, phase), d in terminal.items():
        if role != "G":
            move[d] = terminal[role,j,(phase+1)%3]
    mi = inverse(move)
    cut = tuple(move[c[mi[d]]] for d in range(total))
    terms = set(terminal.values())
    parts = Components(2*total)
    for off, side in ((0,1),(total,3)):
        for d in range(total):
            parts.unite(off+d,off+cut[d])
            if d not in terms and (d^side) not in terms:
                parts.unite(off+d,off+(d^side))
            if cut[d] == d:
                parts.unite(d,total+d)

    def ends(d):
        return (parts.root(d),parts.root(total+d))

    types = {}
    for site, d in terminal.items():
        pair = ends(d)
        assert pair == (parts.root(d^1),parts.root(total+(d^3)))
        assert pair == ends(4*sites[site]+3)
        types[site] = pair
    return types


def check():
    types = terminal_types()
    # Write the four giant vertices in source-left, source-right order.
    a, b = types["G",1,0]
    d, c = types["G",2,0]
    assert types["G",3,0] == (b,a) and types["G",0,0] == (c,d)
    assert len({a,b,c,d}) == 4
    assert [types[r,0,0] for r in "QAR"] == [(c,b),(b,b),(b,c)]
    assert [types[r,1,0] for r in "QAR"] == [(d,a),(a,a),(a,d)]
    seen = {a,b,c,d}
    for j in (0,1):
        for phase in (1,2):
            x, y = types["Q",j,phase]
            u, z = types["A",j,phase]
            assert u == y and types["R",j,phase] == (z,x)
            assert len({x,y,z}) == 3 and not seen.intersection({x,y,z})
            seen.update({x,y,z})
    assert len(seen) == 16

    labels = {z: i for i,z in enumerate(seen)}
    def separate(clock):
        group = Components(len(seen))
        for x,y in clock.items():
            for z,w in zip(types[x],types[y]):
                group.unite(labels[z],labels[w])
        return {group.root(labels[x]) for x in (a,b)}.isdisjoint(
            group.root(labels[x]) for x in (c,d))

    real = [s for s in types if s[0] != "G"]
    initial = {(r,j,f):(r,j,(f+1)%3) for r,j,f in real}
    counts = Counter()
    for x,y in combinations(real,2):
        changed = dict(initial)
        changed[x],changed[y] = changed[y],changed[x]
        value = separate(changed)
        counts[value] += 1
        # Changing the permutation within one three-cycle, or joining
        # like roles across physical columns, preserves separation.
        assert value == (x[0] == y[0])
    assert counts == {True:45,False:108}
    print("Verified 22 ordered height types and the partition of all 153 single swaps.")


if __name__ == "__main__":
    check()
