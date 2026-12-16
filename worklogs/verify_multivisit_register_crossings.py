"""Check the separator exchange between consecutive crossings enclosing an arbitrary run."""
from collections import Counter
from random import Random

from verify_clock_cycle_substitution import cycles
from verify_complementary_register_slides import align, interior, slide
from verify_dyadic_dispatch import Array, Read
from verify_renewed_register_cells import check, recover, restricted_orders
from verify_swapped_register_arms import erase_earlier


def verify(reads, owner, words, group_count, marker, firings, packets, answer, split, recursive=None, share_records=False):
    n = len(firings)
    front_count = 1 + 2*n
    def back(t):
        return front_count + 2*(n-1-t)
    def state(t):
        return reads[1+2*t].state
    visits = [owner[word[1]] for word, _ in firings]
    rows = [words[0]]
    for t in range(n):
        rows.extend([words[1+2*t], words[back(t)]])
    for t in reversed(range(n)):
        rotor, prefix = words[1+2*t], words[back(t)+1]
        assert rotor[:len(prefix)] == prefix
        suffix = rotor[len(prefix):]
        earlier = visits[t-1] if t else group_count-1
        current = visits[t]
        # Even when the two linear endpoints are adjacent, their fragments
        # distinguish the uncrossed side. Equal endpoints choose the empty arc.
        if earlier != current:
            interval = prefix if earlier < current else suffix
        else:
            interval = min((prefix,suffix),key=len)
        endpoints = {earlier,current}
        assert interior(interval,state(t),owner,endpoints) == list(range(min(endpoints)+1,max(endpoints)))
        rows.extend([firings[t][0],interval])
    data = Array([Read('',(),[],row) for row in rows])
    data.permutations()
    for t in range(n):
        a,v = 1+2*t,2+2*t
        cell = list(state(t)[visits[t]])
        r = cell[1:]
        H,_w,J = packets[t]
        u = [x for j in range(1,group_count) for x in state(t)[(visits[t]+j)%group_count]]
        slide(data,a,v,r+u)
        if t+1<n:
            if H:
                slide(data,v,a+2,u+J)
            else:
                erase_earlier(data,v,a+2,u+J)
    if recursive is not None:
        return recursive(data,visits,state,back,owner,marker,firings,packets,answer)
    crossings = [t for t in range(1,n) if (visits[t-1]<split)!=(visits[t]<split)]
    stats = Counter(arrays=1,crossings=len(crossings))
    tail_mass = 0
    bookends = []
    for earlier,later in zip(crossings[-2::-1],crossings[:0:-1]):
        run = visits[earlier:later]
        p,q = visits[earlier-1],visits[later]
        right_run = run[0]>=split
        assert all((a>=split)==right_run for a in run)
        extremum = min(run) if right_run else max(run)
        left,right = (max(p,q),extremum) if right_run else (extremum,min(p,q))
        common = [x for i in range(left+1,right) for x in state(earlier)[i]]
        assert common==[x for i in range(left+1,right) for x in state(later)[i]]
        old_id,new_id = back(later)+1,back(earlier)+1
        extra = slide(data,old_id,new_id,common)
        endpoints_by_row = ((visits[later-1],q),(p,visits[earlier]))
        for idx,time,endpoints in zip((old_id,extra),(later,earlier),endpoints_by_row,strict=True):
            lo,hi = sorted(endpoints)
            spans = [range(lo+1,left),range(right+1,hi)]
            indices = [i for span in spans for i in span]
            names = [data.names[s] for s in data.rows[idx]]
            residual = [x for x in names if owner.get(x) in set(indices)]
            expected = [x for i in indices for x in state(time)[i]]
            assert len(residual)==len(expected) and set(residual)==set(expected)
            assert len(names)-len(expected)<=13
            # Materialize child intervals separately. A fresh defining row
            # takes the original physical position in every old name rotation.
            for side,span in enumerate(spans):
                piece = [x for i in span for x in state(time)[i]]
                if piece:
                    sites = align(data,idx,piece)
                    data.replace([(idx,sites)])
                    assert [data.names[s] for s in data.rows[-2][:-1]]==piece
                    if share_records and side==int(right_run):
                        bookends.append((earlier,later,time,right_run,len(data.rows)-2))
        stats['exchanges'] += 1
        stats['multiple'] += len(run)>1
        stats['nonempty_common'] += bool(common)
        stats['both_ends_extremal'] += run[0]==run[-1]==extremum
        tail_mass += abs(run[0]-extremum)+abs(run[-1]-extremum)
    if share_records:
        for earlier,later,time,right_run,tail_row in bookends:
            forward=time==earlier
            run_times=range(earlier,later) if forward else range(later-1,earlier-1,-1)
            record=visits[run_times[0]]
            residual=len(data.rows[tail_row])-1
            record_count=0
            for t in run_times[1:]:
                value=visits[t]
                if value>=record if right_run else value<=record:
                    continue
                record_count+=1
                lo,hi=sorted((record,value))
                edge_time=t if forward else t+1
                hit=back(edge_time)+1
                chunk=[x for i in range(lo+1,hi) for x in state(time)[i]]
                assert chunk==[x for i in range(lo+1,hi) for x in state(edge_time)[i]]
                if chunk:
                    tail_sites=align(data,tail_row,chunk)
                    hit_sites=align(data,hit,chunk)
                    copies=[(hit,hit_sites),(tail_row,tail_sites)]
                    data.replace(copies if forward else copies[::-1])
                    residual-=len(chunk)
                    stats['shared_chunks']+=1
                    stats['shared_literal_sites']+=len(chunk)
                record=value
            assert residual<=3*max(0,record_count-1)
            stats['bookend_records']+=record_count
    r, f, physical = data.permutations()
    names = {site:i for i,cycle in enumerate(cycles(r)) for site in cycle}
    clock = [names[physical[s]] for s in data.rows[0]]
    old_names = {data.names[s]:names[physical[s]] for s in data.rows[0]}
    records = [([names[physical[s]] for s in data.rows[back(t)]],
                None if q is None else old_names[q]) for t,(_,q) in enumerate(firings)]
    assert recover(clock,old_names[marker],{old_names[w] for _,w,_ in packets},records)==answer
    variation = lambda sequence:sum(abs(i-j) for i,j in zip(sequence,sequence[1:]))
    projected = sum(variation([a for a in visits if (a<split)==left_side]) for left_side in (False,True))
    assert len(f)<=100*n+10*group_count+3*(projected+(0 if share_records else tail_mass))
    return stats


def test(order,split):
    return check(order,False,True,compiler=lambda *args:verify(*args,split))


if __name__=='__main__':
    counts = Counter()
    for g,b in ((1,1),(1,2),(2,2),(2,3),(3,2),(3,3),(4,2)):
        for order in restricted_orders(g,b):
            for split in range(1,g+1):
                counts.update(test(order,split))
    print('Exhaustive physical checks:',dict(counts),flush=True)
    for g,b in ((8,4),(12,4),(24,3)):
        order = list(range(g))*b
        Random(39+g).shuffle(order)
        print('Larger schedule:',g,b,dict(test(tuple(order),g//2)),flush=True)
