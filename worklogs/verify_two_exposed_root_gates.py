"""Build the two gated maps, compare the cycle presentation and recognize small spheres."""

from itertools import permutations
from regina import engine as regina

from verify_realized_red_diagrams import orbits, realize, red_group
from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


def stars(permutation, h=(1, 0, 5, 4, 3, 2), twist=(0, 3, 4, 1, 2, 5)):
    m = len(permutation)
    width = len(h)
    total = 2*width*m
    mate = tuple(m+i for i in permutation) + inverse(permutation)
    rho = tuple(width*mate[s//width]+twist[s%width] for s in range(total))
    q = tuple(4*s+(t+1)%4 for s in range(total) for t in range(4))
    a = tuple(4*rho[s]+3-t for s in range(total) for t in range(4))
    parts = [[4*s+t for s in range(total) for t in (0, 1)]]
    for s in range(total):
        other = width*(s//width)+h[s%width]
        if s < other:
            parts.append([4*s+2, 4*s+3, 4*other+2, 4*other+3])
    r = list(range(4*total))
    for part in parts:
        for i, j in zip(part, part[1:]+part[:1]):
            r[i] = j
    return tuple(r), a, q, rho


def swap_gate(pairs, blocks):
    gate = list(range(6*blocks))
    for i, j in pairs:
        assert gate[i] == i and gate[j] == j
        gate[i], gate[j] = j, i
    expanded = tuple(4*gate[s]+t if t == 0 else 4*s+t for s in range(6*blocks)
                     for t in range(4))
    return tuple(gate), expanded


def planar(r, p):
    return len(cycles(r))+len(cycles(p))+len(cycles(compose(p, inverse(r)))) == len(r)+2


def reduced(permutation, path):
    m = len(permutation)
    lookup = inverse(permutation)
    group = regina.GroupPresentation(m)
    for component in cycles(path):
        word = regina.GroupExpression()
        for s in component:
            block = s//6
            var, sign = (block, 1) if block < m else (lookup[block-m], -1)
            word.addTermLast(var, sign)
        group.addRelation(word)
    group.simplify()
    return group


def witness(permutation):
    m = len(permutation)
    def crosses(e, f):
        a, b = sorted(e)
        c, d = sorted(f)
        return a < c < b < d or c < a < d < b
    def search(i, used, first, second):
        if i == m:
            return first, second
        for x, y in ((i, m+permutation[i]), (m+permutation[i], i)):
            for u in range(2*m):
                s, t = (6*x+2, 6*u), (6*y+4, 6*u)
                if u in used or any(crosses(s, e) for e in first) or any(crosses(t, e) for e in second):
                    continue
                result = search(i+1, used|{u}, first+[s], second+[t])
                if result:
                    return result
        return None
    return search(0, set(), [], [])


def check(pi, native=False):
    r, a, q, rho = stars(pi)
    n = len(r)
    m = len(pi)
    for p, star_pos in ((q, 2), (a, 4)):
        assert planar(r, p)
        outer = next(f for f in cycles(compose(p, inverse(r))) if 0 in f)
        exposed = [s//4 for s in outer if s%4 == 0]
        ordered = [6*i+j for i in range(2*m) for j in (0, star_pos)]
        assert exposed == [ordered[0]] + ordered[:0:-1]
    for first, second in (([], []), witness(pi)):
        tau, tau_sites = swap_gate(first, 2*m)
        theta, theta_sites = swap_gate(second, 2*m)
        aa, qq = compose(theta_sites, a), compose(tau_sites, q)
        assert planar(r, aa) and planar(r, qq)
        u = compose(inverse(aa), qq)
        assert len(set(orbits(r, u))) == 1
        path = compose(rho, compose(inverse(theta), tau))
        assert tuple(u[4*s+3]//4 for s in range(12*m)) == path
        group, _ = red_group(r, aa, qq, u)
        other = reduced(pi, path)
        assert group.abelianisation() == other.abelianisation()
        assert group.countGenerators() == other.countGenerators() == (0 if first else m)
        assert tuple(aa[4*s]//4 for s in range(12*m)) == rho
        if native:
            v, b = realize(r, u)
            new = tuple(range(n, 2*n))
            table = native_table(r+new, new+v, aa+tuple(i+n for i in b))
            assert table.homology() == group.abelianisation()
            assert table.isSphere() == bool(first)


if __name__ == "__main__":
    for m in (1, 2, 3, 4):
        for p in permutations(range(m)):
            check(p, native=m <= 2)
        print("All diagrams and their recovered mates checked at", m, flush=True)
