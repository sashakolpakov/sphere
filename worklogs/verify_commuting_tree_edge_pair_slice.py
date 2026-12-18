"""Check the rank and the unrestricted root potentials of tree-edge pairings."""

from collections import defaultdict
from itertools import permutations

from verify_neutral_component_formula_at_fixed_sites import orbit_count, rank
from verify_positive_tree_branch_extension import cycles, inverse, invert_word, product, word_rows


def check(a,b,c,words):
    h=len(a)
    cb,cc=cycles(b),cycles(c)
    ran=product(inverse(b),a)
    can=product(inverse(c),a)
    oab=orbit_count(a,b)
    oac=orbit_count(a,c)
    if len(cycles(a))+len(cb)+len(cycles(ran)) !=h+2*oab:
        return
    if len(cycles(a))+len(cc)+len(cycles(can)) !=h+2*oac:
        return
    ix={i:j for j,row in enumerate(cb) for i in row}
    white={i:j for j,row in enumerate(cc) for i in row}
    jcount=inactive=0
    links=defaultdict(list)
    next_letter=1

    def add(left,right,letter):
        x,y=white[left],white[right]
        links[x].append((y,letter))
        links[y].append((x,-letter))

    for j,row in enumerate(cb):
        if len(row)==1:
            continue
        other=ix[a[row[0]]]
        if other!=j:
            assert len(row)==2 and a[a[row[0]]]==row[0]
            if j<other:
                jcount+=1
                add(row[0],row[1],next_letter)
                add(a[row[0]],a[row[1]],next_letter)
                next_letter+=1
        else:
            assert all(a[i]==i for i in row) or all(a[i]==b[i] for i in row)
            free=a[row[0]]==row[0]
            inactive+=(len(row)-1)*free
            for i in row[1:]:
                add(row[0],i,next_letter if free else 0)
                next_letter+=free
    predicted=1+jcount+inactive-oac
    rows=[sum(1<<i for i in row) for q in (a,ran,can) for row in cycles(q)]
    assert h-rank(rows)==predicted
    if words:
        v={0:()}
        stack=[0]
        while stack:
            base=stack.pop()
            for other,letter in links[base]:
                if other not in v:
                    v[other]=((letter,) if letter else ())+v[base]
                    stack.append(other)
        assert len(v)==len(cc)
        x=[invert_word(v[white[i]])+v[white[a[i]]] for i in range(h)]
        for q in (a,ran,can):
            assert not word_rows(q,x)
    return predicted


if __name__=="__main__":
    total=zero=word_tests=0
    for h in range(2,8):
        t=tuple(range(1,h))+(0,)
        perms=list(permutations(range(h)))
        for b in perms:
            c=product(b,inverse(t))
            if len(cycles(b))+len(cycles(c))!=h+1:
                continue
            for j,a in enumerate(perms):
                if not all(a[b[i]]==b[a[i]] for i in range(h)):
                    continue
                sample=j%23==0
                result=check(a,b,c,sample)
                if result is not None:
                    total+=1
                    zero+=result==0
                    word_tests+=sample
    print(f"{total} ranks, {zero} zero ranks, {word_tests} direct free-word substitutions")
