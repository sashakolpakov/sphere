"""Compile permutation-prefix queries along changing binary search trees."""

from collections import Counter
from copy import deepcopy
from itertools import permutations
from random import Random

from verify_aligned_word_macro import cyclic_equal
from verify_complementary_register_slides import align
from verify_four_pivot_packet_clock import check


def balanced(lo,hi):
    if lo==hi:
        return None
    root=(lo+hi)//2
    return root,balanced(lo,root),balanced(root+1,hi)


def path(tree, target):
    visited=set()
    while tree:
        key,left,right=tree
        visited.add(key)
        if key==target:
            return visited
        tree=left if target<key else right
    raise ValueError(target)


def raise_root(tree,target):
    key,left,right=tree
    if key==target:
        return tree
    if target<key:
        up,small,interior=raise_root(left,target)
        return up,small,(key,interior,right)
    up,interior,large=raise_root(right,target)
    return up,(key,left,interior),large


def subtree_info(tree, result):
    if tree is None:
        return ()
    key,left,right=tree
    support=subtree_info(left,result)+(key,)+subtree_info(right,result)
    result[key]=(support,left and left[0],right and right[0])
    return support


def compile_trace(data,back,begin,w,pi,seed,variant):
    g=(begin-3)//3
    k=len(pi)
    initial_defs=len(data.definitions)
    old_rows=[[data.names[s] for s in row] for row in data.rows]
    tree=balanced(0,k)
    live=set()
    rng=Random(seed)
    samples=[]
    raw_literals=0
    main=list(range(g-1,2,-1))
    for j,hi in enumerate(main):
        idx=begin+j+1
        bound,=[name for name in range(hi-3,hi+1) if name%4==2]
        target=pi.index(bound)
        touched=path(tree,target)
        subtrees={}
        subtree_info(tree,subtrees)
        copies=[w(name) for pos,name in enumerate(pi) if pos<target and pos in live]
        if copies:
            align(data,idx,copies)
        actual=[data.names[s] for s in data.rows[idx] if data.names[s] in {w(a) for a in pi}]
        assert actual==copies,(g,pi,hi,target,bound,old_rows[idx],actual,copies,live)
        raw_literals+=len(copies)
        old_live=frozenset(live)
        if j+1==len(main) or bound not in range(main[j+1]-3,main[j+1]+1):
            live.add(target)
        if variant:
            tree=raise_root(tree,target)
        if variant==2 and rng.randrange(3)==0:
            extra=rng.randrange(k)
            touched|=path(tree,extra)
            tree=raise_root(tree,extra)
        samples.append((idx,target,old_live,touched,subtrees))

    records=[]
    for key in range(k):
        i=0
        while i<len(samples):
            end=i+1
            if key not in samples[i][3]:
                while end<len(samples) and key not in samples[end][3]:
                    end+=1
            support,left,right=samples[i][4][key]
            chosen=[t for t in range(i,end) if support[-1]<samples[t][1]]
            active=tuple(a for a in support if a in samples[i][2])
            for t in range(i,end):
                assert samples[t][4][key]==(support,left,right)
                assert tuple(a for a in support if a in samples[t][2])==active
            if chosen and active:
                records.append((len(support),i,key,left,right,chosen))
            i=end

    token={}
    names_for={}
    for _,_,key,left,right,chosen in sorted(records,key=lambda s:s[:3]):
        pieces=[]
        for t in chosen:
            idx,_,state,_,_=samples[t]
            read=[]
            if left is not None and (t,left) in token:
                read.append(token[t,left])
            if key in state:
                read.append(w(pi[key]))
            if right is not None and (t,right) in token:
                read.append(token[t,right])
            assert 1<=len(read)<=3
            sites=align(data,idx,read)
            pieces.append((idx,sites))
        letter=data.next_name
        names_for[letter]=read
        data.replace(pieces)
        for t in chosen:
            token[t,key]=letter

    data.permutations()
    def expansion(words):
        result=[]
        for a in words:
            if a in names_for:
                result.extend(expansion(names_for[a]))
            else:
                result.append(a)
        return result
    cap={w(a) for a in pi}|set(names_for)
    remaining=0
    for idx,_,_,touched,_ in samples:
        names=[data.names[s] for s in data.rows[idx]]
        assert cyclic_equal(expansion(names),old_rows[idx])
        refs=sum(a in cap for a in names)
        assert refs<=2*len(touched)
        remaining+=refs
    final=sum(map(len,data.rows))
    overhead=final-(sum(map(len,old_rows))-raw_literals)
    definitions=data.definitions[initial_defs:]
    assert overhead==remaining+sum(len(names)+3 for names,_,_ in definitions)
    touch_count=sum(len(sample[3]) for sample in samples)
    assert len(definitions)<=k+2*touch_count
    return touch_count,overhead


def test(p,seed,variant):
    k=len(p)
    g=4*k+1
    bins=[list(range(r,g,4)) for r in range(4)]
    pi=[bins[2][i] for i in p]
    beta=bins[0]+bins[1][::-1]+pi+bins[3][::-1]
    output=[]
    def hook(data,back,begin,w):
        output.append(compile_trace(deepcopy(data),back,begin,w,pi,seed,variant))
    check(beta,inspect=hook)
    return output[0]


if __name__=='__main__':
    counts=Counter()
    for k in range(1,6):
        for i,p in enumerate(permutations(range(k))):
            for variant in (0,1,2):
                test(p,17*i+k,variant)
                counts[variant]+=1
    print('Verified dynamic-tree traces by rotation policy:',dict(counts))
    for k in (12,24):
        p=Random(k).sample(range(k),k)
        print('Longer varying-bin size / touched nodes / physical overhead:',
              k,*test(p,k,2))
