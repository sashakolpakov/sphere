"""Check how both omitted small-clock wraps read on the physical upper sectors."""

from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon, disk_cycles
from verify_chronological_cap_for_interval_roots import multiply
from verify_half_turn_gates_in_ordered_chunks import chunk_clocks, half_turn_gates
from verify_primitive_ribbon_fillings import inverse_word
from verify_two_matching_batches_on_paired_prisms import cap_batch


def cyclic_word(word):
    while len(word)>1 and word[0]==-word[-1]:
        word=word[1:-1]
    if not word:
        return ()
    return min(rotation for i in range(len(word))
               for rotation in (word[i:]+word[:i],inverse_word(word[i:]+word[:i])))


def read_upper(groups,width):
    k=sum(map(len,groups))
    n=k*width
    assert all(len(g)==width-1 for g in groups)
    assert sorted(b for g in groups for b in g)==list(range(k))
    circles=[[b*width+t for t in range(width) for b in g] for g in groups]
    P={x:y for circle in circles for x,y in zip(circle,circle[1:]+circle[:1])}
    prev={v:x for x,v in P.items()}
    small=[x-x%width+(x+1)%width for x in range(n)]
    bank=chunk_clocks((range(n),small,[P[x] for x in range(n)]))
    rotation,partner,names,p,upper,_,_=half_turn_gates(bank,3)
    pinv={v:i for i,v in enumerate(p)}
    group_of={b:g for g,blocks in enumerate(groups) for b in blocks}
    root={g[0] for g in groups}

    def block(b):
        return () if b in root else (b+1,)

    def gate(b):
        return k+1+group_of[b]

    def wrap(b):
        return 2*k+1+b

    def height(x):
        b,phase=divmod(x,width)
        return (gate(b),)*phase+block(b)

    def increment(i):
        x,role=divmod(i,3)
        b,phase=divmod(x,width)
        if role==0:
            return ()
        if role==1:
            return (wrap(b),) if phase==0 else ()
        return multiply(inverse_word(height(prev[x])),height(x))

    weights=[]
    for _,s,sign,role in names:
        i,odd=divmod(s,2)
        word=inverse_word(increment(pinv[i])) if odd else increment(i)
        weights.append((word if sign==1 else inverse_word(word)) if role=='e' else ())
    f,q,weights,history=cap_batch(rotation,partner,weights,upper)
    disks=list(disk_cycles(f))
    owner={x:j for j,disk in enumerate(disks) for x in disk}
    keep={owner[x] for x,v in enumerate(history) if isinstance(v,int) and names[v][0]=='U'}
    keep.update(owner[q[x]] for x,v in enumerate(history) if owner[x] in keep and isinstance(v,tuple))
    expected=set()
    for g in groups:
        h=gate(g[0])
        expected.add(cyclic_word((h,)*len(g)))
        for b in g:
            expected.add(cyclic_word((wrap(b),)+inverse_word(block(b))+(h,)+block(b)))
    actual=set()
    chosen=[]
    seen=set()
    for seed in sorted(keep):
        if seed in seen:
            continue
        tree={seed:()}
        todo=[seed]
        seen.add(seed)
        found={}
        while todo:
            v=todo.pop()
            for x in disks[v]:
                j=owner[q[x]]
                if j not in keep:
                    continue
                path=(*tree[v],x)
                if j not in seen:
                    seen.add(j)
                    tree[j]=path
                    todo.append(j)
                    continue
                back=tree[j]
                prefix=0
                while prefix<min(len(path),len(back)) and path[prefix]==back[prefix]:
                    prefix+=1
                row=(*path[prefix:],*(q[d] for d in reversed(back[prefix:])))
                word=cyclic_word(multiply(*(weights[d] for d in row)))
                if word:
                    found[word]=row
        assert len(found)<=1
        for word,row in found.items():
            assert word not in actual
            actual.add(word)
            chosen.append(row)
    assert actual==expected,(actual,expected)
    cut_normal_ribbon(f,q,[1 if i<j else -1 for i,j in enumerate(q)],chosen)
    return len(chosen)


if __name__=='__main__':
    rng=Random(531)
    tests=[(p[:2],p[2:]) for p in permutations(range(4)) if p[0]==0]
    tests.extend([tuple(order[i:i+s] for i in range(0,count*s,s))
                  for s,count in ((2,6),(3,4),(4,3),(5,2))
                  for order in (rng.sample(range(count*s),count*s) for _ in range(3))])
    rows=sum(read_upper(groups,len(groups[0])+1) for groups in tests)
    print(f'{len(tests)} upper charts, {rows} distinct simultaneous signed rows.')
