"""Compare the finite-lattice reconstruction and the planar-link count at N=1."""
from collections import Counter
from argparse import ArgumentParser
from fractions import Fraction
from math import factorial, prod

from dessin_census import chart, completion_counts, rooted_maps
from verify_character_count import compose, reversing_matches


def lattice_profiles(n):
    types = [(h, r, w) for w in range(1, n+2) for h in range(1, 6*n//w+1)
             for r in range(h)]

    def visit(start, cells, edges, row):
        if not cells or not edges:
            if not cells and not edges:
                yield tuple(row)
            return
        for i in range(start,len(types)):
            h, r, w = types[i]
            if h*w <= cells and w <= edges:
                yield from visit(i,cells-h*w,edges-w,row+[types[i]])

    yield from visit(0,6*n,n+1,[])


def permutations_from_profile(profile):
    p, pinv, u, g = [], [], [], []
    for h, r, w in profile:
        start = len(p)

        def label(x, y, sign):
            quotient, yy = divmod(y, w)
            return start + (sign*w+yy)*h + (x-quotient*r) % h

        for sign in (0,1):
            for y in range(w):
                for x in range(h):
                    p.append(label(x+1,y,sign))
                    pinv.append(label(x-1,y,sign))
                    u.append(label(-x,-y,1-sign))
                    g.append(label(x,y+1,sign))
    return p, pinv, u, g


def matching_test(t,p,pinv,s,sprime):
    for x in range(len(t)):
        for perm in (s,sprime):
            y = perm[t[x]]
            if y == x or perm[t[perm[t[y]]]] != x:
                return False
        y = t[pinv[x]]
        if y == x or t[pinv[t[pinv[y]]]] != x:
            return False
    seen = {0}
    pending = [0]
    for x in pending:
        for y in (p[x],t[x]):
            if y not in seen:
                pending.append(y)
                seen.add(y)
    return len(seen)==len(t)


def propagated_count(p,pinv,s,sprime):
    """Complete (t z)^3=1 by forcing t(x)=z^-1 t z^-1 t z^-1(x)."""
    d = len(p)
    invs = (s,sprime,p)
    forbidden = [{x, *(row[x] for row in invs)} for x in range(d)]

    def visit(t):
        changed = True
        while changed:
            changed = False
            for row in invs:
                for x in range(d):
                    y = t[row[x]]
                    if y < 0:
                        continue
                    z = t[row[y]]
                    if z < 0:
                        continue
                    q = row[z]
                    if t[x] == q:
                        continue
                    if t[x]>=0 or t[q]>=0 or q in forbidden[x] or x in forbidden[q]:
                        return 0
                    t[x], t[q] = q,x
                    changed = True
        if -1 not in t:
            return int(matching_test(t,p,pinv,s,sprime))
        x = t.index(-1)
        total = 0
        for y in range(x+1,d):
            if t[y]<0 and y not in forbidden[x] and x not in forbidden[y]:
                tt = t.copy()
                tt[x], tt[y] = y,x
                total += visit(tt)
        return total
    return visit([-1]*d)


def verify(n):
    total = Fraction(0)
    diagonal = Fraction(0)
    passed = Counter()
    tlist = list(reversing_matches([[i] for i in range(12*n)])) if n == 1 else None
    profiles = list(lattice_profiles(n))
    for profile in profiles:
        p, pinv, u, g = permutations_from_profile(profile)
        s = compose(u,p)
        sprime = compose(g,s)
        matches = propagated_count(p,pinv,s,sprime)
        if tlist is not None:
            assert matches == sum(matching_test(t,p,pinv,s,sprime) for t in tlist)
        centralizer = prod((2*h*w)**k * factorial(k)
                           for (h,r,w),k in Counter(profile).items())
        contribution = Fraction(matches,centralizer)
        if all(x == y for x,y in enumerate(g)):
            diagonal += contribution
        else:
            total += contribution
            if matches:
                passed[len(profile)] += contribution

    seen = set()
    expected, first = Fraction(0), Fraction(0)
    for t in rooted_maps(n):
        if t in seen:
            continue
        charts = [chart(t,x) for x in range(12*n)]
        keys = [c[0] for c in charts]
        seen.update(keys)
        f, _ = completion_counts(t,charts=charts)
        aut = keys.count(keys[0])
        expected += Fraction(f*(f-1),aut)
        first += Fraction(f,aut)
    assert (total,diagonal)==(expected,first)
    print(f"{len(profiles)} lattice profiles, mass of distinct ordered pairs {total}, "
          f"mass of diagonal {diagonal}, distinct pairs by orbit count {dict(passed)}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, nargs="?", choices=(1,2), default=1)
    verify(parser.parse_args().n)
