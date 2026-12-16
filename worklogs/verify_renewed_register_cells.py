"""Verify a complete cell renewal and its named predecessor readout."""

from collections import Counter
from math import factorial
from random import Random

from verify_adaptive_cycle_certificates import check_trivial_presentation, compose, inverse, length
from verify_clock_cycle_substitution import transitive
from verify_one_cheap_chord_order import toggle
from verify_register_visit_return import circle, move
from verify_repeated_register_visits import restricted_orders


def recover(clock, origin, time_marks, marked_firings):
    pos = clock.index(origin)
    times = [x for x in clock[pos+1:]+clock[:pos] if x in time_marks][::-1]
    time_index = {x:i for i,x in enumerate(times)}
    sent = {}
    for word,pointer in marked_firings:
        (t,) = [time_index[x] for x in word if x in time_index]
        if pointer is not None:
            assert pointer in word
            sent[pointer] = t
    previous = {}
    for word,pointer in marked_firings:
        (t,) = [time_index[x] for x in word if x in time_index]
        links = [sent[x] for x in word if x != pointer and x in sent]
        assert len(links) <= 1
        previous[t] = links[0] if links else None
    roots = []
    for t in range(len(times)):
        p = previous[t]
        assert p is None or p < t
        roots.append(t if p is None else roots[p])
    return roots


def check(visit, simplify):
    special = max(visit)+1
    visits = visit+(special,)
    d = len(visits)
    sizes = Counter(visits)
    count = Counter()
    current = {i:([2*i],[2*i+1]) for i in range(special+1)}
    rotor = list(range(2*len(current)))
    next_name = len(rotor)
    packets = []
    for block in visits:
        count[block] += 1
        if count[block] < sizes[block]:
            y,w,x,q = range(next_name,next_name+4)
            packets.append(([y],w,[x,q]))
            next_name += 4
        else:
            w,x = next_name,next_name+1
            packets.append(([],w,[x]))
            next_name += 2
    marker = next_name
    size = marker+1
    assert size == 4*d+1
    time = [a for H,w,J in reversed(packets) for a in H+[w]+J]
    clock = [marker]+time
    start = circle(clock+rotor,size)
    forward,back = [start],[]
    rows,firings = [],[]
    ledger = [marker]
    for block,(H,w,J) in zip(visits,packets):
        D,R = current[block]
        pos = rotor.index(R[0])
        assert 0 < pos < len(rotor)
        L = rotor[:pos]
        entire = rotor[pos:]+L
        assert entire[:len(R)] == R and entire[-len(D):] == D
        U = entire[len(R):-len(D)]
        assert U
        mid, full = move(forward[-1],rotor,entire,ledger[0])
        B = [w]+J+R
        busy,end = move(full,B,J+R+[w],D[0])
        alternate = toggle(end,[(inverse(full)[w],R[-1])])
        V = U+J+R
        assert all(alternate[x] == y for x,y in zip(V,V[1:]+V[:1]))
        separate,undo = move(full,L,L,R[0])
        assert undo == forward[-1]
        forward.extend([mid,full,busy,end])
        back.append([alternate,full,separate,undo])
        firings.append((B,J[-1] if H else None))
        rows.append((rotor,B,V,L))
        packet = H+[w]+J
        assert time[-len(packet):] == packet
        time = time[:-len(packet)]
        rotor = H+U+J
        ledger = R+[w]+D+ledger
        assert end == circle(time+rotor+ledger,size)
        if H:
            current[block]=(J[:1],J[1:]+H)
    schedule = forward+[row for part in reversed(back) for row in part]
    assert schedule[-1] == start
    switches=[compose(inverse(a),b) for a,b in zip(schedule,schedule[1:])]
    assert len(switches)==2*(size-1) and all(length(s)==1 for s in switches)
    assert transitive(switches)
    rng = Random(d)
    labels = list(range(size))
    rng.shuffle(labels)
    def rename(row):
        cut = rng.randrange(len(row))
        return [labels[x] for x in row[cut:]+row[:cut]]
    records = [(rename(row),None if pointer is None else labels[pointer]) for row,pointer in firings]
    rng.shuffle(records)
    answer = recover(rename(clock),labels[marker],{labels[w] for _,w,_ in packets},records)
    source = {}
    assert answer == [source.setdefault(block,t) for t,block in enumerate(visits)]
    if simplify:
        words = [clock] + [w for A,B,_,_ in rows for w in (A,B)]
        words += [w for _,_,V,L in reversed(rows) for w in (V,L)]
        check_trivial_presentation(size,words)


if __name__ == '__main__':
    for g,b in [(1,1),(1,2),(2,2),(2,3),(3,2),(3,3),(4,2)]:
        checks = 0
        for visits in restricted_orders(g,b):
            check(visits,simplify=g*b<=6)
            checks += 1
        assert checks==factorial(g*b)//(factorial(b)**g*factorial(g))
        print(g,b,checks)
