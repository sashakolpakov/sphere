"""Read two arbitrary return orders using three consecutive visits per bank."""

from itertools import permutations
from random import Random


def check(order):
    k = len(order)
    alphabet = []
    clock = ["h"]
    for i in range(k):
        a = {x:f"{x}:{i}" for x in (
            "u","r","s","f1","f2","f3","w1","w2","w3",
            "x1","x2","x3","q1","q2","y1","y2")}
        alphabet.append(a)
        def names(seq):
            return [a[x] for x in seq.split()]
        clock.extend(names("f1 y1 w1 x1 q1 f2 y2 w2 x2 q2 f3 w3 x3"))
    p = {}
    for cycle in [clock]+[[a["u"],a["r"],a["s"]] for a in alphabet]:
        p.update(zip(cycle,cycle[1:]+cycle[:1]))
    initial=p.copy()
    edges={x:set() for x in p}
    count=0
    def swap(x,y):
        nonlocal count
        assert x!=y
        p[x],p[y]=p[y],p[x]
        edges[x].add(y);edges[y].add(x)
        count+=1
    def switch(i,x,y):
        swap(alphabet[i][x],alphabet[i][y])
    def row(seq):
        assert all(p[x]==y for x,y in zip(seq,seq[1:]+seq[:1])),seq
    def local(i,seq):
        row([alphabet[i][x] for x in seq.split()])
    def cycle(start):
        out=[start]
        while p[out[-1]]!=start:
            out.append(p[out[-1]])
        return out
    for i,a in enumerate(alphabet):
        switch(i,"r","s");local(i,"s");switch(i,"r","s")
        for f in ("f1","f2","f3"):
            x=a[f]; prev=next(key for key,value in p.items() if value==x)
            swap(prev,x);row([x]);swap(prev,x)
    for i in range(k):
        for z,j,a,r,w,d,U,V,C in (
                ("f1","q1","y1","r","w1","u","y1 w1 x1 q1","r w1 u","x1 q1 y1 s"),
                ("f2","q2","y2","y1","w2","x1","y2 w2 x2 q2","q1 y1 w2 x1","x2 q2 y2 s"),
                ("f3","x3","x3","y2","w3","x2","w3 x3","q2 y2 w3 x2","x3 s")):
            switch(i,z,j);local(i,U);switch(i,a,r);switch(i,w,"s");local(i,V);local(i,C)
            switch(i,z,d)
    phase=[0]*k
    marks=[]
    def record(i,stage):
        a=alphabet[i]
        out=cycle("h")
        assert out.count(a["s"])==1
        for j,b in enumerate(alphabet):
            if i==j:
                assert a["y2" if stage==2 else "x1"] in out
                continue
            assert b["s"] not in out
            segment={
                0:"f1 r w1 u f2 q1 y1 w2 x1 f3 q2 y2 w3 x2",
                1:"f1 r w1 u f2 y2 w2 x1 f3 w3 x3",
                2:"f1 y1 w1 x1 q1 f2 y2 w2 x2 q2 f3 w3 x3",
            }[phase[j]]
            indices=[out.index(b[x]) for x in segment.split()]
            assert indices==list(range(indices[0],indices[0]+len(indices)))
        marks.append(a["s"])
    for i in range(k):
        switch(i,"f3","y2");local(i,"q2 y2")
        switch(i,"y2","x3");switch(i,"w3","s")
        # Begin returning the middle visit before the terminal exit.
        switch(i,"f2","q2");record(i,2);switch(i,"x2","x3")
        switch(i,"y2","y1");local(i,"s x2 q2 q1 y1")
        phase[i]=1
    for i in order:
        switch(i,"w2","s")
        switch(i,"f1","q1");record(i,1);switch(i,"x1","q2")
        switch(i,"w1","s");local(i,"w1 x1 q1 r")
        switch(i,"y1","r");switch(i,"q1","u")
        phase[i]=2
    assert [marks.index(x) for x in marks[k:]]==list(order)
    assert p==initial
    assert count==2*(len(p)-1)
    stack,seen=["h"],{"h"}
    while stack:
        new=edges[stack.pop()]-seen
        seen.update(new);stack.extend(new)
    assert len(seen)==len(p)


if __name__=="__main__":
    total=0
    for k in range(1,7):
        for perm in permutations(range(k)):
            check(perm)
            total+=1
    rnd=Random(173)
    for _ in range(16):
        perm=list(range(24))
        rnd.shuffle(perm)
        check(perm)
        total+=1
    print(f"Checked both ordered return phases on {total} complete schedules.")
