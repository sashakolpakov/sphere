"""Two raw one-tetrahedron flag actions and their shared modular connector."""

from collections import Counter
from itertools import permutations

from verify_alternating_flag_marker import cycles, mul, triples
from verify_variable_alternating_flag_marker import inverse

BMOD = (8,0,6,5,7,11,9,10,1,2,4,3)
TMOD = (8,6,7,11,9,10,1,2,0,4,5,3)
TET_A = ((7,9,8,0,6,4,5,3,11,10,1,2), (9,10,1,0,8,6,7,5,11,3,2,4))


def tetra(bit):
    a = TET_A[bit]
    return a, mul(a,BMOD), mul(a,TMOD)


def root_code(gens, start):
    sites = [start]
    where = {start: 0}
    for i in sites:
        for p in gens:
            j = p[i]
            if j >= 0 and j not in where:
                where[j] = len(sites)
                sites.append(j)
    code = tuple(tuple(where[p[i]] if p[i]>=0 else -1 for i in sites) for p in gens)
    return code, where


def a5_table():
    perms = [p for p in permutations(range(5))
             if sum(p[j]<p[i] for i in range(5) for j in range(i+1,5)) % 2 == 0]
    names = {p: i for i, p in enumerate(perms)}
    swaps = []
    for i in range(4):
        s = list(range(5))
        s[i],s[i+1] = s[i+1],s[i]
        swaps.append(tuple(s))
    def perm(i):
        g = inverse(mul(swaps[0],swaps[i]))
        return tuple(names[mul(p,g)] for p in perms)
    a, h, c = (perm(i) for i in (1,2,3))
    ai = inverse(a)
    roots = [next(i for i,p in enumerate(perms)
                  if frozenset(p[:3])==face and perms[ai[i]][0]==0)
             for face in ({0,1,2},{0,3,4})]
    return (a,h,c), roots, perms


def add_table(arrays, table):
    n = len(arrays[0])
    for arr, perm in zip(arrays, table, strict=True):
        arr.extend(n+i for i in perm)
    return n


def switch(arrays, x, y):
    a, _, c = arrays
    ax, ay = triples(a,x), triples(inverse(a),y)
    for u,v in zip(ax,ay):
        cu,cv = c[u],c[v]
        c[u],c[v],c[cu],c[cv] = v,u,cv,cu


def chain(bits):
    arrays = ([],[],[])
    choices = (0,*bits,0)
    sites = [add_table(arrays,tetra(i)) for i in choices]
    block, (left,right), _ = a5_table()
    for i,j in zip(sites,sites[1:]):
        pos = add_table(arrays,block)
        switch(arrays,i+1,pos+left)
        switch(arrays,j,pos+right)
    return tuple(map(tuple,arrays))


def cyclic_word(letters):
    return min(tuple(v[i:]+v[:i]) for v in (letters,[-j for j in letters[::-1]]) for i in range(len(v)))


def check_tetra(a,h,c):
    label = {}
    for i in range(12):
        if i not in label:
            v = len(label)//6+1
            for j in triples(a,i):
                label[j], label[c[j]] = v,-v
    words = Counter(cyclic_word([label[i] for i in row]) for row in cycles(mul(h,c)))
    assert len(words)==2 and set(words.values())=={2}
    singleton, five = sorted(words, key=len)
    assert abs(sum(1 if s>0 else -1 for s in five if abs(s)!=abs(singleton[0])))==1


def check_connector():
    (a,h,c), roots, perms = a5_table()
    b,t = mul(inverse(a),h),mul(inverse(a),c)
    opened_t = list(t)
    present = set()
    for root in roots:
        for i in triples(inverse(a),root):
            x,y = inverse(a)[i],c[i]
            assert x!=y and t[x]==y
            opened_t[x] = opened_t[y] = -1
            assert i not in present and c[i] not in present
            present.update((i,c[i]))
    private = []
    for u in range(5):
        chart = {i for i,p in enumerate(perms) if p[0]==u}
        ends = [i for i in chart if opened_t[i]<0]
        assert len(ends)==(4 if u==0 else 2)
        for i in ends:
            code, visited = root_code((b,opened_t),i)
            assert set(visited)==chart
            if u: private.append((code,visited[t[i]]))
    assert len(set(private))==1
    counts = Counter()
    for row in cycles(mul(h,c)):
        assert len(row)==3 and len(set(row)&present)<=1
        if not present.intersection(row):
            counts[tuple(sorted(perms[i][4] for i in row))]+=1
    assert counts=={(0,1,3):2,(0,1,4):2,(0,2,3):2,(0,2,4):2}


if __name__=="__main__":
    for i in (0,1):
        a,h,c=tetra(i)
        check_tetra(a,h,c)
        assert not (set(triples(a,0)+triples(a,c[0])) & set(triples(a,1)+triples(a,c[1])))
    check_connector()
    key=None
    completions=set()
    for bits in ((0,0,0),(0,1,0),(1,0,1),(1,1,1)):
        a,h,c=chain(bits)
        b,t=mul(inverse(a),h),mul(inverse(a),c)
        code, names=root_code((b,t),0)
        assert len(names)==len(a) and max(map(len,cycles(mul(h,c))))<=20
        if key is None: key=code
        assert code==key
        completions.add(tuple(names[h[i]] for i in sorted(names,key=names.get)))
    assert len(completions)==4
    print("Verified both complete seed presentations, the regular A5 connector, and rooted equality of the modular pair for independent source choices.")
