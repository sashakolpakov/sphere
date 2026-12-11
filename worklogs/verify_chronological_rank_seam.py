"""Compare the rotated slit drawing with the physical signed one-bank portal rows."""
from itertools import permutations
from random import Random

from alternating_high_cuff_paths import cuff_trees
from verify_alternating_high_portal import build
from verify_native_rectilinear_slit import neutral_slit
from verify_rare_switch_window_repairs import stock


def check_rows(p):
    n = len(p)
    assert p[0] == 1 and p[-1] == n
    sites = [p.index(i) for i in reversed(range(1, n+1))]
    boundary, matching, upper, lower, start, finish = neutral_slit(sites)
    _, words, _, _, _, _, _, long = build(p)

    def rename(z):
        return -(n-abs(z)) if z > 0 else n-abs(z)

    # In the slit routine the physical station and red-step indices are zero-based.
    for band, s in long.items():
        copied = [rename(boundary[pos]) for (step, _), pos in upper.items() if step == s-2]
        native = [z for z in words[band] if abs(z) <= n]
        assert copied == native
    for i, s in enumerate(sites, 1):
        rank = p[s]
        ends = [rename(boundary[start[i]])]
        if i > 1:
            ends.append(rename(boundary[finish[i-1]]))
        if rank == n:
            ends.append(-n)
        assert [z for z in ends if z] == [z for z in words[2*rank-1] if abs(z) <= n]
    # Trace each rotated hairpin to the next station through its two slit shores.
    _, _, green = cuff_trees(p)
    cross = {pos: (step+2, other[key]) for table, other in ((upper,lower),(lower,upper))
             for key, pos in table.items() for step, _ in (key,)}
    for rank in range(1, n):
        i = n-rank
        pos = start[i]
        trace = []
        while matching[pos] != finish[i]:
            step, pos = cross[matching[pos]]
            trace.append((step, rank))
        assert list(reversed(trace)) == green[rank-1][2]


def check_windows(p):
    """Check the actual time labels and slot signs of all interrupted twins."""
    n = len(p)
    times = {rank: s for s, rank in enumerate(p,1)}
    _, _, green = cuff_trees(p)
    hits = {i: {s for s, _ in arc[2]} for i, arc in enumerate(green,1)}
    zero = two = 0
    def visit(lo,hi):
        nonlocal zero,two
        if hi-lo == 1:
            return
        mid = (lo+hi)//2
        order = [rank for rank in p if lo <= rank <= hi]
        assert order[0] == lo and order[-1] == hi
        sides = [int(x>mid) for x in order]
        switches = [(times[a], times[b]) for a,b in zip(order,order[1:]) if (a>mid)!=(b>mid)]
        assert all(x<y for x,y in switches)
        # Gaps between projected parent entries may contain already collapsed twins
        # and discarded ancestor runs.  The actual red edge's time is located below
        # by the unspent singleton end of the newly interrupted twin.
        for side in (0,1):
            sequence = [(j,x) for j,x in enumerate(order) if sides[j]==side]
            for (j,i),(k,i2) in zip(sequence,sequence[1:]):
                if j+1 == k:
                    continue
                assert i2 == i+1 and i%2
                a,b = times[i],times[i2]
                assert all(s != side for s in sides[j+1:k])
                assert (p[a] > mid) != bool(side) and lo<=p[a]<=hi
                assert (p[b-2] > mid) != bool(side) and lo<=p[b-2]<=hi
                native = tuple(s in hits[i] for s in (a+1,b))
                assert native == (bool(side),bool(side))
                assert a+1 < b
                if side:
                    two += 1
                else:
                    zero += 1
        visit(lo,mid)
        visit(mid+1,hi)
    visit(1,n)
    return zero,two


if __name__ == '__main__':
    cases = 0
    for n in range(2,10):
        for middle in permutations(range(2,n)):
            check_rows((1,*middle,n))
            cases += 1
    rng = Random(136)
    total = [0,0]
    for depth in range(2,9):
        for dense in (False,True):
            for _ in range(4):
                result = check_windows(stock(depth,rng,dense))
                total = [a+b for a,b in zip(total,result)]
    print(f'{cases} signed slit/portal diagrams; {total[0]} zero-crossing and {total[1]} two-crossing interrupted pairs')
