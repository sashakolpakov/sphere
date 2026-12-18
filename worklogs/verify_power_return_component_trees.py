"""Trace the four phase arcs and test the power-return quotient and tree inverse."""

from fractions import Fraction
from itertools import permutations
from math import gcd
from random import Random

from verify_wheel_registration_counts import compose, cycles


def rank(rows):
    pivot = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivot:
                pivot[i] = [value/v[i] for value in v]
                break
            v = [u-v[i]*w for u, w in zip(v, pivot[i])]
    return len(pivot)


def check_pair(a, e, m):
    n = len(a)
    x = compose(e, a)
    j = tuple(range(n))
    for _ in range(m-1):
        j = compose(j, x)
    h = compose(a, j)
    if len(cycles(h)) + len(cycles(compose(x, j))) != n+1:
        return None
    # Direct rational rank on the original letter columns.
    rows = []
    for i in range(n):
        row = [0]*n
        for _ in range(m):
            row[i] += 1
            i = x[i]
        rows.append(row)
    for block in cycles(a):
        rows.append([int(i in block) for i in range(n)])
    if rank(rows) < n:
        return None
    unseen = set(range(n))
    parts = []
    while unseen:
        todo = [next(iter(unseen))]
        part = set()
        while todo:
            i = todo.pop()
            if i in unseen:
                unseen.remove(i)
                part.add(i)
                todo.extend((a[i], j[i]))
        parts.append(part)
    aa, jj, hh = cycles(a), cycles(j), cycles(h)
    for part in parts:
        assert sum(len([c for c in fam if c[0] in part]) for fam in (aa, jj, hh)) == len(part)+2
    xx = cycles(x)
    assert len(jj) == len(parts)+len(xx)-1
    recovered = [None]*n
    for block in xx:
        d = gcd(m-1, len(block))
        l = len(block)//d
        shift = pow((m-1)//d, -1, l)
        current = block[:d]
        restored = []
        for _ in range(l):
            restored.extend(current)
            for _ in range(shift):
                current = [j[i] for i in current]
        for u, v in zip(restored, restored[1:] + restored[:1]):
            recovered[u] = v
    assert tuple(recovered) == x
    return len(parts)


def check_template(n, a):
    e = tuple((i-1) % n for i in range(n))
    tracks = [0]*3 + [1]*4 + [2]*4 + [3]*4
    target = sorted(tracks, reverse=True)
    starts = [0,4,8,12]
    phase = [target.index(z)+i-tracks.index(z) for i,z in enumerate(tracks)]
    a2 = compose(a, a)
    step = (e, tuple(range(n)), a, a2)
    x = compose(e, a2)
    h = compose(a2, compose(x,x))
    expected = (e, step[1], step[1], h)
    mu = []
    for i in range(n):
        for p, b in enumerate(starts):
            j, pos = i, b
            while True:
                j = step[tracks[pos]][j]
                pos = phase[pos]
                if pos in starts:
                    break
            assert pos == starts[p-1] and j == expected[p][i]
            mu.append(4*j+starts.index(pos))
    assert len(cycles(mu)) == len(cycles(compose(e,h)))
    assert len(cycles(tuple((v+1) % (4*n) for v in mu))) == 3*n+len(cycles(h))


def check_variable(rng, a, k):
    n = len(a)
    e = tuple((i+1) % n for i in range(n))
    x = compose(e,a)
    xx = cycles(x)
    if any(k[i] not in block for block in xx for i in block):
        return False
    j = tuple(x.index(k[i]) for i in range(n))
    h = compose(a,j)
    assert len(cycles(h))+len(cycles(k)) == n+1
    rows = [[int(i in block) for i in range(n)] for block in cycles(a)]
    steps = [None]*n
    for block in xx:
        for start, i in enumerate(block):
            steps[i] = block.index(k[i])-start+rng.randrange(-1,2)*len(block)
            row = [0]*n
            for off in range(min(0,steps[i]), max(0,steps[i])):
                row[block[(start+off) % len(block)]] += 1 if steps[i] > 0 else -1
            rows.append(row)
    if rank(rows) < n:
        return False
    unseen = set(range(n))
    o = 0
    while unseen:
        todo = [next(iter(unseen))]
        part = set()
        while todo:
            i = todo.pop()
            if i in unseen:
                unseen.remove(i)
                part.add(i)
                todo.extend((a[i],j[i]))
        o += 1
        assert sum(c[0] in part for perm in (a,j,h) for c in cycles(perm)) == len(part)+2
    assert len(cycles(j))-len(xx) == o-1
    for block in xx:
        decoded = [None]*len(block)
        for small in cycles(j):
            if small[0] not in block:
                continue
            pos, i = min((block.index(u),u) for u in small)
            for _ in small:
                assert decoded[pos] is None
                decoded[pos] = i
                pos = (pos+steps[i]-1) % len(block)
                i = j[i]
        assert decoded == block
    return True


def main():
    eligible = split = templates = 0
    for n in range(1,8):
        sites = tuple(range(n))
        clock = sites[1:] + sites[:1]
        for a in permutations(sites):
            if compose(a,compose(a,a)) == sites:
                check_template(n,a)
                templates += 1
            for m in range(2,8):
                parts = check_pair(a,clock,m)
                if parts is not None:
                    eligible += 1
                    split += parts > 1
    assert split > 0
    rng = Random(1907)
    variable = 0
    for n in range(2,8):
        sites = tuple(range(n))
        prefixes = [k for k in permutations(sites)
                    if len(cycles(k))+len(cycles(tuple((i-1) % n for i in k))) == n+1]
        for _ in range(300):
            variable += check_variable(rng,tuple(rng.sample(sites,n)),rng.choice(prefixes))
    assert variable > 0
    print(f'Checked {eligible} zero-rank prefix pairs, including {split} split trees, '
          f'{variable} unequal signed-run reconstructions, and the complete cube template '
          f'on {templates} exponent-three permutations.')


if __name__ == '__main__':
    main()
