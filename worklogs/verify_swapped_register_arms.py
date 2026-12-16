"""Check the two local equality families in the renewed register's swapped arms."""

from collections import Counter

from verify_adaptive_cycle_certificates import check_trivial_presentation, compose, length
from verify_clock_cycle_substitution import cycles, inverse, transitive
from verify_complementary_register_slides import align, slide
from verify_dyadic_dispatch import Array, Read
from verify_one_cheap_chord_order import toggle
from verify_register_visit_return import circle, move
from verify_renewed_register_cells import check, recover, restricted_orders


def erase_earlier(data, earlier, later, common):
    """Erase an aligned copy of the later full relator from the earlier one."""
    copied = align(data, earlier, common)
    template = align(data, later, common)
    assert len(data.rows[later]) == len(common)
    for old, new in zip(copied,template,strict=True):
        ring = data.orders[data.names[old]]
        assert ring[(ring.index(old)+1) % len(ring)] == new
        ring.remove(old)
    del data.rows[earlier][:len(copied)]
    assert data.rows[earlier]


def verify(reads, owner, words, cell_count, marker, firings, packets, answer, choice):
    d = len(firings)
    m = marker+1
    rotor = [site for cell in reads[1].state for site in cell]
    current = circle(words[0]+rotor,m)
    forward = [current]
    back = []
    ledger = [marker]
    front_rows = [words[0]]
    return_pairs = []
    changes = []
    vrow = lambda t: 1+2*d+2*(d-1-t)
    for t, ((H,w,J),(B,_)) in enumerate(zip(packets,firings,strict=True)):
        state = reads[1+2*t].state
        block = owner[J[0]]
        D, R = list(state[block][:1]),list(state[block][1:])
        pos = rotor.index(R[0])
        L, S = rotor[:pos], rotor[pos:]
        assert words[1+2*t] == rotor and words[vrow(t)+1] == L
        U = (S+L)[len(R):-len(D)]
        assert S+L == R+U+D
        split_a, full = move(current,rotor,S+L,ledger[0])
        conventional, end = move(full,B,J+R+[w],D[0])
        first = (inverse(full)[w],R[-1])
        second = (w,U[-1])
        assert len(set(first+second)) == 4
        switched = toggle(full,[second])
        assert toggle(switched,[first]) == end == toggle(conventional,[second])
        V = U+J+R
        assert words[vrow(t)] == V and words[2+2*t] == B
        assert all(switched[x] == y for x,y in zip(V,V[1:]+V[:1]))
        assert all(conventional[x] == y for x,y in zip(B,B[1:]+B[:1]))
        use_suffix = choice == 'suffix' or choice == 'shorter' and len(S) < len(L)
        K, old_gap = (S,ledger[0]) if use_suffix else (L,R[0])
        middle,restored = move(full,K,K,old_gap)
        assert restored == current
        assert all(middle[x] == y for x,y in zip(K,K[1:]+K[:1]))
        forward.extend([split_a,full,switched,end])
        back.append([conventional,full,middle,restored])
        front_rows.extend([rotor,V])
        return_pairs.append([B,K])
        changes.append((D,R,U,J,H))
        rotor = H+U+J
        ledger = R+[w]+D+ledger
        current = end
    schedule = forward+[stage for row in reversed(back) for stage in row]
    diffs = [compose(inverse(a),b) for a,b in zip(schedule,schedule[1:])]
    assert schedule[-1] == schedule[0] and len(diffs) == 2*(m-1)
    assert all(length(p) == 1 for p in diffs) and transitive(diffs)
    rows = front_rows+[row for pair in reversed(return_pairs) for row in pair]
    data = Array([Read('',(),[],row) for row in rows])
    data.permutations()
    expected_forward = len(front_rows[-1])
    for t,(D,R,U,J,H) in enumerate(changes):
        a,v = 1+2*t,2+2*t
        first = slide(data,a,v,R+U)
        h = data.next_name-1
        assert [data.names[s] for s in data.rows[a]] == D+[h]
        assert [data.names[s] for s in data.rows[first]] == J+[h]
        expected_forward += len(D)+len(J)+2
        if t+1 == d:
            continue
        if H:
            second = slide(data,v,a+2,U+J)
            h = data.next_name-1
            assert [data.names[s] for s in data.rows[v]] == R+[h]
            assert [data.names[s] for s in data.rows[second]] == H+[h]
            expected_forward += len(R)+len(H)+2
        else:
            erase_earlier(data,v,a+2,U+J)
            assert [data.names[s] for s in data.rows[v]] == R
            expected_forward += len(R)
    r,f,physical = data.permutations()
    b = len(f)
    assert b == expected_forward + len(words[0]) + sum(map(len,rows[len(front_rows):]))
    assert expected_forward <= 10*d+3*cell_count
    if d <= 7:
        check_trivial_presentation(data.next_name,[[data.names[s] for s in row] for row in data.rows])
    name = {s:i for i,ring in enumerate(cycles(r)) for s in ring}
    clock = [name[physical[s]] for s in data.rows[0]]
    original = {data.names[s]:name[physical[s]] for s in data.rows[0]}
    marked = [([name[physical[s]] for s in data.rows[vrow(t)]],
               None if q is None else original[q]) for t,(_,q) in enumerate(firings)]
    assert recover(clock,original[marker],{original[w] for _,w,_ in packets},marked) == answer
    return b, sum(len(K) for _,K in return_pairs)


if __name__ == '__main__':
    totals = Counter()
    for g,b in ((1,1),(1,2),(2,2),(2,3),(3,2),(3,3),(4,2)):
        for order in restricted_orders(g,b):
            for choice in ('prefix','suffix','shorter'):
                check(order,False,True,compiler=lambda *args: verify(*args,choice))
                totals[choice] += 1
    print('Verified swapped-arm arrays:',dict(totals))
