"""Pair an arbitrary time permutation with a monotone high bank and trace its two cuff cycles."""
from alternating_high_cuff_paths import cuff_trees
from collections import Counter
from itertools import permutations

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_multiband_green_paths import ordered_slots
from verify_two_face_portal_word_certificates import compile_certificate, dynamic_certificate, partition_curves
from unittest.mock import patch
import verify_two_face_portal_word_certificates as portals


def build(p):
    """Use one-based low ranks and time, all nested words in the endpoint basis."""
    m=len(p)
    assert sorted(p)==list(range(1,m+1))
    h=2*m+1
    outer=tuple(x for s,i in enumerate(p,1) for x in (m+s,i))+(h,)
    time={i:s for s,i in enumerate(p,1)}
    ticket=lambda s:(m+s,) if s else ()
    x=lambda i:(i,) if i else ()
    low=[()]
    for s,i in enumerate(p,1):
        low.append(multiply(*(x(j)+inverse(x(j-1)) for j in sorted(p[:s-1], reverse=True) if j>i)))
    low.append(())
    times=[0,*(time[i] for i in range(1,m+1))]
    words={b:() for b in range(2*h+1)}
    words[0]=(*ticket(m+1),m,*inverse(ticket(times[1])))
    for i in range(1,m+1):
        y=ticket(times[i]); later=ticket(times[i+1]) if i<m else ()
        words[2*i-1]=multiply(y,x(i-1),inverse(x(i)),inverse(y))
        words[2*i]=multiply(y,inverse(later))
    long={2*(m+s)-1:s for s in range(1,m+2)}
    for b,s in long.items():
        change=multiply(inverse(low[s-1]),low[s]); assert len(set(map(abs,change)))==len(change)
        words[b]=multiply(ticket(s-1),change,inverse(ticket(s)))
    orders=ordered_slots(tuple(range(1,h+1)),outer)
    # Pair from the natural low run first. On the other face protect the Y-seams
    # of the high-low-high alternation before matching any remaining letters.
    rows={};letters={}
    for b,w in words.items():
        rows[b]=list(range(len(letters),len(letters)+len(w)));letters.update(zip(rows[b],w))
    chords=[[],[]]
    def forced(side,a,b,used):
        assert letters[a]==-letters[b] and a not in used and b not in used
        chords[side].append((a,b));used.update((a,b))
    def finish(side,stream,used):
        stack=[]
        for b in stream:
            for z in rows[b]:
                if z in used:continue
                if stack and letters[stack[-1]]==-letters[z]:chords[side].append((stack.pop(),z))
                else:stack.append(z)
        assert not stack
    plus=set();minus=set()
    for s,i in enumerate(p,1):
        b=2*(m+s)-1;a=2*i-1
        forced(0,rows[b][-1],rows[a][0],plus);forced(0,rows[a][-1],rows[b+2][0],plus)
        forced(1,rows[b][-1],rows[b+2][0],minus)
    # Short low-block Y pairs hide no other endpoints. Prepay both pairs so
    # natural consecutive x_i endpoints fold locally in the negative disk.
    for i in range(1,m+1):
        b=2*i-1
        forced(1,rows[b-1][-1],rows[b][0],minus);forced(1,rows[b][-1],rows[b+1][0],minus)
    for i in range(1,m):
        forced(1,rows[2*i-1][-2],rows[2*(i+1)-1][1],minus)
    forced(1,rows[2*m-1][-2],rows[0][1],minus)
    # The two last-high ticket occurrences surround this natural run.
    forced(1,rows[0][0],rows[2*h-1][-1],minus)
    finish(0,orders[0],plus);finish(1,list(reversed(orders[1])),minus)
    return outer,words,low,orders,rows,chords,letters,long


def check(p, compile_case=False):
    m=len(p);outer,words,low,orders,rows,chords,letter,long=build(p)
    time={i:s for s,i in enumerate(p,1)};h=2*m+1
    basis={i:(i,) for i in range(1,m+1)}
    for s in range(1,m+2):
        basis[m+s]=multiply((m+s,),inverse(low[s]),(m,))
    native=dynamic_certificate(outer)
    assert all(evaluate(w,basis)==words[b] for b,w in native.items())
    pairs=[{x:y for pair in side for x,y in (pair,pair[::-1])} for side in chords]
    for side,order in enumerate(orders):
        stack=[];seen=set()
        for b in order:
            for x in reversed(rows[b]) if side else rows[b]:
                if x in seen:assert stack.pop()==x
                else:stack.append(pairs[side][x]);seen.add(pairs[side][x])
        assert not stack
    band={z:b for b,w in rows.items() for z in w}
    circle=partition_curves(rows,chords)
    selected={}
    for i in range(1,m+1):
        selected[i]=circle[rows[2*i-1][-2]]
        selected[m+time[i]]=circle[rows[2*i-1][0]]
    selected[h]=circle[rows[0][0]]
    assert len(set(selected.values()))==h
    # Derive cuff endpoints by walking around the remaining two-vertex ribbon.
    def cuff(b,side):
        order=orders[side];pos=order.index(b)
        prev=next(order[(pos-k)%len(order)] for k in range(1,len(order)+1) if order[(pos-k)%len(order)] in long)
        return (long[prev]-(side==1))%(m+1)
    seen=set()
    endpoints={}
    visits=Counter()
    green_order={}
    for b in rows:
        if b in long:continue
        for x in rows[b]:
            if circle[x] not in selected.values():continue
            for side in range(2):
                if (side,x) in seen:continue
                seen.add((side,x));s,z=side,x;cross=[]
                while True:
                    z=pairs[s][z];b1=band[z]
                    if b1 not in long:break
                    cross.append(long[b1]);s^=1
                seen.add((s,z));src,dst=cuff(b,side),cuff(b1,s)
                if src!=dst:
                    name=abs(letter[x]);assert name not in endpoints
                    endpoints[name]=frozenset((src,dst))
                    assert len(cross)==len(set(cross))
                    if src!=time[name]:
                        cross.reverse()
                    assert cross==sorted(cross, reverse=name<m and time[name]>time[name+1])
                    green_order[name]=[(q,name) for q in cross if q<=m]
                    visits.update((name,q) for q in cross)
    assert endpoints=={i:frozenset((time[i],time[i+1] if i<m else 0)) for i in range(1,m+1)}
    cuffs, red, green = cuff_trees(p)
    assert cuffs == set(range(m+1))
    for s, (_, _, hits) in enumerate(red,1):
        assert hits == [(s,abs(z)) for z in words[2*(m+s)-1] if abs(z)<=m]
    for i, (_, _, hits) in enumerate(green,1):
        assert hits == green_order[i]
    expected=Counter((abs(z),s) for b,s in long.items() for z in words[b] if abs(z)<=m)
    assert visits==expected
    for s in range(2,m+1):
        lo, hi=sorted((p[s-2],p[s-1]))
        changed={i for i in p[:s-1] if lo<i<=hi}
        assert {i for i in range(1,m+1) if (i in changed)!=(i+1 in changed)}=={
            i for (i,t),n in visits.items() if t==s and n
        }
    if compile_case:
        with patch.object(portals,'fill_faces',return_value=(rows,chords)):
            compile_certificate(outer,words)
    return len(set(circle.values()))-h


if __name__=='__main__':
    count=extra=0
    for n in range(1,6):
        for p in permutations(range(1,n+1)):
            extra+=check(p,n<=3);count+=1
    print(f'{count} alternating-high portals verified on native words and actual cuff arcs; {extra} extra circles before pruning')
