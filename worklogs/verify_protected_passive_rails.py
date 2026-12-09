"""Audit both protected child rails and reuse the original unspent source pages."""
from verify_open_pair_bridge import physical_edge
from verify_opposite_marked_register import class_zero, mark_opposite


def registers(tri,rows,paths):
    result=[]
    for parity,time in enumerate(('U','V')):
        sources=list(range(parity,len(paths),2))
        active={}; trunks=set(); marks=0
        def take(labels):
            i,=[i for i,r in enumerate(rows) if set(r)==set(labels)]
            return i
        for idx,k in enumerate(sources):
            path=paths[k]
            arm=path[int(idx>0):len(path)-int(idx+1<len(sources))]
            spine=['A',time+'+','B' if parity else 'B'+str(k),time+'-','C']
            edges=list(zip(arm,arm[1:]))
            for a,b in edges:
                for h,(p,q) in enumerate(zip(spine,spine[1:])):
                    i=take([p,q,a,b])
                    assert active.setdefault(h,physical_edge(tri,rows,i,p,q).index())==physical_edge(tri,rows,i,p,q).index()
            for j,station in enumerate(arm):
                if station.startswith('x'):
                    continue
                h='H'+station
                mates=[i for i,r in enumerate(rows) if {'A','C',h}<=set(r) and any(z.startswith('D') for z in r)]
                assert len(mates)==2
                adjacent=edges[min(j,len(edges)-1)]
                for i in mates:
                    trunks.add(physical_edge(tri,rows,i,'A','C').index())
                    d=next(z for z in rows[i] if z.startswith('D'))
                    for pole,hub in (('A',time+'+'),('C',time+'-')):
                        outer=take([pole,hub,*adjacent])
                        inner=take([pole,h,station,d])
                        assert physical_edge(tri,rows,outer,pole,station)==physical_edge(tri,rows,inner,pole,station)
                marks+=1
            if idx:
                a,b=paths[k-2][-2],path[1]
                for h,(p,q) in enumerate(zip(spine,spine[1:])):
                    z='B'+str(k-2) if p=='B'+str(k) else p
                    w='B'+str(k-2) if q=='B'+str(k) else q
                    cells=[i for i,r in enumerate(rows) if set(r)=={z,w,a,b}]
                    hits=[i for i in cells if physical_edge(tri,rows,i,z,w).index()==active[h]]
                    assert len(hits)==1,(k,h)
        assert len(trunks)==1
        result.append((next(iter(trunks)),len(active),len(sources)-1,marks))
    return result


def separate(tri,rows,paths):
    def page(station,owner):
        i,=[i for i,r in enumerate(rows) if set(r)=={'A','C','H'+station,owner}]
        return i,rows[i].index(owner)
    def split(first,second):
        rail=physical_edge(tri,rows,first[0],'A','C'); ports=[]; vertices={}
        for i,f in (first,second):
            assert physical_edge(tri,rows,i,'A','C')==rail
            face=tri.tetrahedron(i).triangle(f)
            j,=[j for j,e in enumerate(rail.embeddings()) if e.simplex().triangle(e.vertices()[3])==face]
            ports.append(j)
            for pos,z in enumerate(rows[i]):
                if pos!=f: vertices[z]=(i,pos)
        old=tri.size()
        assert tri.zeroTwoMove(rail,*ports) and tri.isSphere()
        after={tri.tetrahedron(i).vertex(pos).index():z for z,(i,pos) in vertices.items()}
        assert len(after)==4
        for j in range(old,tri.size()):
            rows.append([after[tri.tetrahedron(j).vertex(s).index()] for s in range(4)])
    total=sum(len(p)-1 for p in paths)
    first=page(paths[1][0],'D'+str(len(paths[0])-1))
    last=page(paths[-1][0],'D'+str(total-len(paths[-1])))
    split(page(paths[0][0],'D'+str(total-1)),first)
    split(page(paths[0][0],'D0'),last)


def check(widths):
    tri,rows,paths=class_zero(widths,shield=True)
    for k in range(2,len(paths),2):
        tri,rows,_=mark_opposite(tri,rows,paths,k,shield=True)
    first=registers(tri,rows,paths)
    assert first[0][0]==first[1][0]
    separate(tri,rows,paths)
    last=registers(tri,rows,paths)
    assert last[0][0]!=last[1][0]
    return dict(final=tri.size(),children=last)


if __name__=='__main__':
    print(check([3,7,4,5,11,8,5,9]))
