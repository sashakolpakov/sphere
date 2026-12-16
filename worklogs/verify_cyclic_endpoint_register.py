"""Check the endpoint word list, cyclic quotients, and optional SyncPlan census."""

import argparse
import itertools
import math
import subprocess
from collections import Counter

from verify_adaptive_cycle_certificates import cyclic_reduce
from verify_aligned_word_macro import cyclic_equal, is_planar
from verify_renewed_register_cells import recover


def build(visits, signs, track_width=None):
    g = 1+max(visits)
    order = tuple(visits)+(g,)
    assert len(signs) == len(order) and not signs[-1]
    remaining = Counter(order)
    names = itertools.count()

    def fresh(count):
        return [next(names) for _ in range(count)]

    cells = [(fresh(1), fresh(1)) for _ in range(g+1)]
    rows = [cells[g][0]+cells[g][1]]
    packets, firings, times = [], [], set()
    previous = {}
    for t,i in enumerate(order):
        track = i//track_width if track_width else 0
        previous_h, previous_j = previous.get(track,([],[]))
        remaining[i] -= 1
        D,R = cells[i]
        H = fresh(1) if remaining[i] else []
        w, = fresh(1)
        J = fresh(2 if remaining[i] else 1)
        packets.append(H+[w]+J)
        times.add(w)
        fire = [w]+J+R
        firings.append((fire,J[-1] if H else None))
        rows.append(fire)
        c = fresh(1)
        rows.extend([D+c,J+c])
        if i < g:
            if H:
                k = fresh(1)
                rows.extend([R+k,H+k])
            else:
                rows.append(R)
        rows.append(R+previous_j if signs[t] else D+previous_h)
        cells[i] = (J[:1],J[1:]+H)
        previous[track] = (H,J)
    origin, = fresh(1)
    clock = [origin]+[a for packet in reversed(packets) for a in packet]
    first = {}
    assert recover(clock,origin,times,firings) == [first.setdefault(i,t) for t,i in enumerate(order)]
    return rows+[clock]


def cyclic_order_by_elimination(rows):
    """Independently shrink the positive words by signed Tietze eliminations."""
    used = {x+1 for row in rows for x in row}
    words = [tuple(x+1 for x in row) for row in rows]
    while len(used) > 1:
        choices = ((len(word),j,k) for j,word in enumerate(words) for k,x in enumerate(word)
                   if sum(abs(y) == abs(x) for y in word) == 1)
        _,j,k = min(choices)
        word = words.pop(j)
        x = word[k]
        tail = word[k+1:]+word[:k]
        replacements = {x:tuple(-y for y in reversed(tail)), -x:tail}
        words = [cyclic_reduce(y for z in row for y in replacements.get(z,(z,))) for row in words]
        used.remove(abs(x))
    exponent = math.gcd(*(sum(1 if x>0 else -1 for x in row) for row in words))
    return abs(exponent)


def feasible(rows, solver):
    degree = 1+max(x for row in rows for x in row)
    corners, site_rows = [], []
    pos = 0
    for row in rows:
        sites = list(range(pos,pos+len(row)))
        site_rows.append(sites)
        for x,a,y,b in zip(row,sites,row[1:]+row[:1],sites[1:]+sites[:1],strict=True):
            corners.append(f'{2*x} {a} {2*y+1} {b}')
        pos += len(row)
    query = '\n'.join([f'{degree} {len(corners)}',*corners,''])
    proc = subprocess.run([solver],input=query,text=True,capture_output=True,check=True)
    out = proc.stdout.splitlines()
    if out == ['NO']:
        return False
    assert out[0] == 'YES' and len(out) == 1+2*degree
    rings = [list(map(int,line.split())) for line in out[1:]]
    assert all(cyclic_equal(rings[i],rings[i+1][::-1]) for i in range(0,len(rings),2))
    assert is_planar(site_rows,rings[::2])
    return True


def modes(p):
    g = len(p)
    labels = tuple(range(g))+p
    for root,label in enumerate(p):
        for opening in itertools.product((0,1),repeat=g+1):
            exponent = 0
            for t,suffix in enumerate(opening):
                if suffix:
                    exponent += labels[t] == label
                elif t:
                    exponent -= labels[t-1] == label
            modulus = abs(exponent-(p[0] == label))
            if modulus:
                yield opening+tuple(int(j <= root) for j in range(1,g))+(0,), modulus



def finite_track_modes(width, tracks, p, solver):
    labels = tuple(range(width*tracks))+p
    options = [s[:-1] for s,q in modes(tuple(range(width))) if q == 1]
    for selected in itertools.product(options, repeat=tracks):
        counts = Counter()
        signs = []
        for label in labels:
            track = label//width
            signs.append(selected[track][counts[track]])
            counts[track] += 1
        words = build(labels,signs+[0],track_width=width)
        if feasible(words,solver):
            assert cyclic_order_by_elimination(words) == 1
            return True
    return False


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--solver',help='path to the compiled syncplan_link_rotations.cpp')
    args = parser.parse_args()
    tested = 0
    for g,b in ((1,2),(2,2),(2,3),(3,2),(3,3),(2,4)):
        base = tuple(range(g))*(b-1)
        for first in set(itertools.permutations(base)):
            for last in itertools.permutations(range(g)):
                visits = first+last
                rows = build(visits,(0,)*(len(visits)+1))
                assert cyclic_order_by_elimination(rows) == b
                tested += 1
    print('Independent Tietze checks on all-prefix schedules:',tested)
    if not args.solver:
        return
    for g in range(2,7):
        accepted = set()
        for p in itertools.permutations(range(g)):
            visits = tuple(range(g))+p
            if feasible(build(visits,(0,)*(2*g+1)),args.solver):
                accepted.add(p)
        predicted = {p for p in itertools.permutations(range(g))
                     if all(list(seq) == sorted(seq) for seq in
                            ([x for x in p[1:] if x<p[0]], [x for x in p[1:] if x>p[0]]))}
        assert accepted == predicted
        print('All prefix, g / accepted / total:',g,len(accepted),math.factorial(g))

    bad = []
    for g in (3,4):
        counts = Counter()
        for p in itertools.permutations(range(g)):
            visits = tuple(range(g))+p
            for signs,modulus in modes(p):
                if feasible(build(visits,signs),args.solver):
                    assert cyclic_order_by_elimination(build(visits,signs)) == modulus
                    counts[modulus] += 1
                    break
            else:
                counts[0] += 1
                bad.append(p)
        print('Mixed choices, g / counts by first successful modulus (0 for none):',g,dict(counts))
    assert set(bad) == {(0,2,1,3),(0,2,3,1),(3,1,2,0)}
    for width,tracks in ((1,3),(2,2)):
        total = width*tracks
        shuffles = [p for p in itertools.permutations(range(total))
                    if all([label for label in p if label//width==t] ==
                           list(range(t*width,(t+1)*width)) for t in range(tracks))]
        feasible_orders = [p for p in shuffles if finite_track_modes(width,tracks,p,args.solver)]
        assert feasible_orders == ([] if width==1 else [tuple(range(total))])
        print('Independently trivial tracks, width / tracks / passed / tested:',
              width,tracks,len(feasible_orders),len(shuffles))
    extensions = ((2,0,3,1,4),(2,0,3,4,1),(1,4,2,3,0))
    for p in extensions:
        shorter = tuple(x-(x>p[0]) for x in p[1:])
        assert shorter in bad
        visits = tuple(range(len(p)))+p
        for signs,modulus in modes(p):
            rows = build(visits,signs)
            if feasible(rows,args.solver):
                assert cyclic_order_by_elimination(rows) == modulus
                print('Padding witness:',shorter,p,''.join(map(str,signs)),modulus)
                break
        else:
            raise AssertionError(p)


if __name__ == '__main__':
    run()
