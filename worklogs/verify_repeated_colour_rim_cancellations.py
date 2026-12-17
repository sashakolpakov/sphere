"""Resolve three simultaneous families of signed rows in repeated colour runs."""
from collections import Counter
from itertools import pairwise
from random import Random

from regina import engine as regina

from verify_prism_registrations_from_trivalent_maps import signature
from verify_reversing_cycle_registrations import (
    compose, cycles, group_from_words, inverse, signed_words, triangulation,
)
from verify_two_rim_triangle_returns import rim_chart
from verify_twelve_site_corner_prisms import prism_edges


def components(perms):
    d, h = len(perms), len(perms[0])
    k, m = d*h, 3*d*h
    rho = tuple(d*(i//d)+(i+1)%d for i in range(2*k))+tuple(range(2*k,m))
    tau = list(range(m))
    for u in range(h):
        for t, perm in enumerate(perms):
            i, j = d*u+t, k+d*perm[u]+t
            tau[i], tau[j], tau[2*k+i] = j, 2*k+i, i
    return rho, tau


def cancellation_table(perms, runs, phase=None, common_closing=False, anchors=False, primal=None, dual=None,
                       rotations=None, primal_cycles=None, dual_cycles=None):
    if rotations is None:
        d,h=len(perms),len(perms[0])
        k=d*h
        rho,tau=components(perms)
        f_b=[((i%d)%2) if i<2*k else 0 for i in range(3*k)]
    else:
        assert common_closing and anchors
        opening,closing=rotations
        k=len(opening)
        assert sorted(opening)==sorted(closing)==list(range(k))
        rho=(*opening,*(k+v for v in closing),*range(2*k,3*k))
        tau=(*range(k,3*k),*range(k))
        f_b=[0]*(3*k)
        for orbit in cycles(rho):
            for i,s in enumerate(orbit):
                f_b[s]=i%2
    m,n=3*k,12*k
    main_faces=list(cycles(compose(rho,tau)))
    if rotations is None:
        assert len(main_faces)==1
    rim, physical, _, _, _ = rim_chart(tau,rho)
    sigma = (*range(2*m,3*m), *range(m), *range(m,2*m), *(3*m+i for i in tau))
    if anchors:
        assert common_closing
        fence=list(rim)+[0]*k
        for i in range(k):
            old=3*m+2*k+i
            fence[n+i]=fence[old]
            fence[old]=n+i
        rim=tuple(fence)
        physical=prism_edges(rim)
        sigma=(*sigma,*range(n,n+k))
        n+=k
    a = tuple(3*(i//3)+(i+1)%3 for i in range(6*n))
    p, letters = [-1]*(6*n), [0]*(6*n)
    active_phases = list(phase) if phase else [0]*m
    assert len(active_phases)==m and all(v in (0,1) for v in active_phases)
    f_a = active_phases
    f_c = [1-f_a[rho[i]] for i in range(m)]
    phases = [2+3*bit for bit in (*f_a,*f_b,*f_c)]
    phases.extend([5]*k+[2]*(2*k) if common_closing else [2]*(2*k)+[5]*k)
    if anchors:
        phases.extend([2]*k)
    for i, j in enumerate(sigma):
        ph, fl = phases[i]%3, phases[i]//3
        for v in range(3):
            x = 3*(fl*n+i)+v
            y = 3*((1-phases[j]//3)*n+j)+(ph-v)%3
            p[x],p[y]=y,x
            letters[x],letters[y]=i+1,-i-1
    q = compose(inverse(a),p)
    bands = [[] for _ in a]
    caps = []
    expected = []
    D = 3*m
    def end(j, bank):
        return 3*(bank*n+D+j)+2
    def new_band(name, x):
        bands[x].append(name)
        bands[q[x]].insert(0,name)
    if common_closing:
        if anchors:
            for i in range(k):
                j,l=tau[i],2*k+i
                x,z=end(j,0),3*(4*m+i)+2
                assert q[x]==end(l,1) and q[z]==3*(n+4*m+i)+2
                tag=('zero',i)
                new_band(tag,x)
                new_band(tag,z)
                caps.extend([((x,tag),(z,tag)),((q[x],tag),(q[z],tag))])
                expected.append([D+j+1,-(4*m+i+1)])
        else:
            delta=compose(rho,tau)
            contour=next(cycles(delta))
            closing=[s for s in contour if k<=s<2*k]
            for pos,s in enumerate(closing):
                far=closing[(pos+1)%len(closing)]
                x,y=end(s,0),end(far,0)
                assert q[x]==end(tau[s],1) and q[y]==end(tau[far],1)
                key=('global',s)
                new_band(key,x)
                new_band(key,y)
                caps.extend([((x,key),(y,key)),((q[x],key),(q[y],key))])
                expected.append([D+s+1,-(D+far+1)])
            # The final cyclic comparison meets the first closing twice.  Put
            # incoming before outgoing at that index on its increasing-order disk.
            x=end(closing[0],0)
            bands[x].reverse()
            bands[q[x]].reverse()
        # A_s and D_(tau^-1 s) connect the same two ordinary squares.
        square={v:i for i,j in enumerate(rim) for v in
                (3*i+1,3*j,3*(n+j)+1,3*(n+i))}
        back=inverse(tau)
        for s in range(2*k):
            prev=back[s]
            def arrow(site,source_face,target_face):
                for v in (0,1):
                    x=3*((phases[site]//3)*n+site)+v
                    if square[x]==source_face and square[q[x]]==target_face:
                        return x
                raise AssertionError((site,source_face,target_face))
            x=arrow(s,D+s,2*m+s)
            y=arrow(D+prev,2*m+s,D+s)
            key=('bigon',s)
            new_band(key,x)
            new_band(key,y)
            caps.extend([((q[x],key),(y,key)),((q[y],key),(x,key))])
            expected.append([s+1,D+prev+1])
    else:
        for u in range(h):
            for t in range(d):
                i = d*u+t
                j, l = tau[i], 2*k+i
                # d_j is upper-upper; d_l is lower-lower.
                x, y = end(j,0), end(l,1)
                assert q[x]==end(l,0) and q[y]==end(i,1)
                v, w = ('V',i), ('L',i)
                new_band(v,x)
                new_band(w,y)
                caps.append(((x,v),(q[x],v)))
                nxt = d*u+(t+1)%d
                caps.append(((y,w),(end(nxt,1),('L',nxt))))
                expected.append([D+j+1])
            expected.append([D+2*k+d*u+t+1 for t in reversed(range(d))])
            start = 0
            for length in runs:
                stop = start+length
                for t in range(start,stop-2):
                    i, nxt = d*u+t, d*u+t+2
                    j, far = tau[i], tau[nxt]
                    assert perms[t]==perms[t+2]
                    x, y = end(i,0), end(nxt,0)
                    assert q[x]==end(j,1) and q[y]==end(far,1)
                    key = ('compare',i)
                    new_band(key,x)
                    new_band(key,y)
                    caps.extend([((x,key),(y,key)),((q[x],key),(q[y],key))])
                    expected.append([D+i+1,-(D+nxt+1)])
                start = stop
            assert start==d
    def role_end(site,bank):
        return 3*(bank*n+site)+2
    for orbit in cycles(rho):
        for s in orbit:
            nxt=rho[s]
            # A_s -> C_s -> A_next: adjacent main ends.
            x=role_end(s,f_a[s])
            assert q[x]==role_end(2*m+s,f_a[nxt])
            new_band(('A',s),x)
            caps.append(((q[x],('A',s)),(role_end(nxt,f_a[nxt]),('A',nxt))))
            if f_b[s]==f_b[nxt]:
                continue
            # C_s -> B_s -> B_next -> A_next -> C_s.
            x=role_end(2*m+s,f_c[s]);y=role_end(m+nxt,f_b[nxt])
            assert q[x]==role_end(m+s,f_b[nxt])
            assert q[y]==role_end(nxt,f_c[s])
            ckey,bkey=('C',s),('B',nxt)
            new_band(ckey,x)
            new_band(bkey,y)
            caps.extend([((q[x],ckey),(y,bkey)),((q[y],bkey),(x,ckey))])
            expected.append([2*m+s+1,m+nxt+1])
        expected.append([s+1 for s in orbit])
    if any(z is not None for z in (primal,dual,primal_cycles,dual_cycles)):
        assert anchors and not any(f_a)
        rows,arcs=transport_curves(k,f_b,rho,tau,n,q,letters,new_band,primal or set(),dual or set(),
                                  primal_cycles,dual_cycles)
        expected.extend(rows)
        caps.extend(arcs)
    size=len(a)
    slot={}
    for i, lane in enumerate(bands):
        for key in lane:
            slot[i,key]=size
            size+=1
    K,E,P,extended=([-1]*size for _ in range(4))
    for i,lane in enumerate(bands):
        chain=[i,*(slot[i,key] for key in lane),a[i]]
        for x,y in pairwise(chain):
            K[x]=y
            extended[x]=letters[i]
        E[i],P[i]=physical[i],p[i]
        for key in lane:
            P[slot[i,key]]=slot[q[i],key]
    for x,y in caps:
        i,j=slot[x],slot[y]
        assert E[i]==E[j]==-1
        E[i],E[j]=j,i
    assert compose(P,compose(K,P))==inverse(K)
    euler=sum(len(list(cycles(z))) for z in (K,E,compose(inverse(K),E)))-size
    assert euler==2*len(list(cycles(rim))), (euler, len(list(cycles(rim))))
    old=signed_words(physical,p,letters)
    actual=Counter(map(signature,signed_words(E,P,extended)))
    target=Counter(map(signature,old))+Counter({r:2*v for r,v in
        Counter(map(signature,expected)).items()})
    assert actual==target, (actual-target,target-actual)
    pins=[[m+c[0]+1] for c in cycles(rho)]
    if len(main_faces)>1:
        part={s:i for i,face in enumerate(main_faces) for s in face}
        representatives=list(range(len(main_faces)))
        def root(v):
            while representatives[v]!=v:
                representatives[v]=representatives[representatives[v]]
                v=representatives[v]
            return v
        joins=0
        for e in range(k):
            u,v=root(part[e]),root(part[tau[e]])
            if u!=v:
                pins.append([3*m+e+1])
                representatives[v]=u
                joins+=1
        assert joins==len(main_faces)-1
    return n,old,pins,expected,(tuple(range(size)),K,E,P)


def transport_curves(k,f_b,rho,tau,n,q,letters,add_band,primal,dual,primal_cycles,dual_cycles):
    """Read subgraph boundaries or prescribed curves with lanes in visitation order."""
    m=3*k
    rows=[]
    arcs=[]
    def end(site,bank):
        return 3*(bank*n+site)+2
    def boundary(vertex_orders,tail,head,words,curves):
        if curves is not None:
            used=Counter()
            first_sign={}
            for curve in curves:
                word=[]
                ends=[]
                for x in curve:
                    ex=abs(x)-1
                    lane=used[ex]
                    used[ex]+=1
                    if first_sign.setdefault(ex,x)<0:
                        lane=len(tail[ex])-1-lane
                    word.extend(words[ex] if x>0 else [-a for a in reversed(words[ex])])
                    ends.append((tail[ex][lane],head[ex][-lane-1]) if x>0 else
                                (head[ex][-lane-1],tail[ex][lane]))
                for (_,exit_port),(entry_port,_) in zip(ends,ends[1:]+ends[:1]):
                    arcs.append((exit_port,entry_port))
                rows.append(word)
            return
        # tail and head are ordered left-to-right at their own physical disks.
        names={}
        inv={}
        successor={}
        for v in tail:
            names[v,0],names[v,1]=tail[v]
            names[-v-1,0],names[-v-1,1]=head[v]
            inv[v]=-v-1
            inv[-v-1]=v
        for disk in vertex_orders:
            present=[u for u in disk if u in inv]
            for x,y in zip(present,present[1:]+present[:1]):
                arcs.append((names[x,1],names[y,0]))
                successor[x]=y
        unseen=set(inv)
        while unseen:
            x=start=min(unseen)
            word=[]
            while x in unseen:
                unseen.remove(x)
                word.extend(words[x] if x>=0 else [-a for a in reversed(words[-x-1])])
                x=successor[inv[x]]
            assert x==start
            rows.append(word)

    def widths(subset,curves):
        if curves is None:
            return {v:2 for v in subset}
        assert not subset
        counts=Counter(abs(v)-1 for curve in curves for v in curve)
        assert all(e in range(k) for e in counts)
        return counts
    tail,head,words={},{},{}
    primal=widths(primal,primal_cycles)
    dual=widths(dual,dual_cycles)
    for e in sorted(primal):
        v=tau[e]
        if f_b[e] and f_b[v]:
            # b_U, d_U, b_V^-1.  All source ports below lie on the lower disk.
            path=(end(m+e,1),end(3*m+e,1),q[end(m+v,1)])
        elif not f_b[e] and not f_b[v]:
            # c_U^-1, d_U^-1, c_V.
            path=(q[end(2*m+e,1)],q[end(3*m+e,1)],end(2*m+v,1))
        elif f_b[e]:
            path=(end(m+e,1),end(2*m+v,1))
        else:
            path=(q[end(2*m+e,1)],q[end(m+v,1)])
        keys=[('primal',e,side) for side in range(primal[e])]
        for x in path:
            source=x if letters[x]>0 else q[x]
            for key in (keys if source==x else reversed(keys)):
                add_band(key,source)
        for x,y in pairwise(path):
            arcs.extend([((q[x],key),(y,key)) for key in keys])
        tail[e]=[(path[0],key) for key in keys]
        head[e]=[(q[path[-1]],key) for key in keys[::-1]]
        words[e]=[letters[x] for x in path]
    # Physical lower secondary disk order is the positive order in rho.
    vertex_orders=[]
    previous=inverse(tau)
    for orbit in cycles(rho):
        if orbit[0]<k:
            vertex_orders.append(orbit)
        elif orbit[0]<2*k:
            vertex_orders.append([-previous[v]-1 for v in orbit])
    boundary(vertex_orders,tail,head,words,primal_cycles)

    tail,head,words={},{},{}
    for e in sorted(dual):
        source=end(3*m+2*k+e,0)
        keys=[('dual',e,side) for side in range(dual[e])]
        for key in reversed(keys):
            add_band(key,source)
        tail[e]=[(q[source],key) for key in keys]
        head[e]=[(source,key) for key in reversed(keys)]
        words[e]=[-letters[source]]
    orders=[[s if s<k else -(s-2*k)-1 for s in contour if s<k or s>=2*k]
            for contour in cycles(compose(rho,tau))]
    boundary(orders,tail,head,words,dual_cycles)
    return rows,arcs

def test():
    rng=Random(164903)
    for h in (1,3,5,7):
        shift=tuple(range(1,h))+(0,)
        ident=tuple(range(h))
        for runs in ((1,1,1),(3,5,7),(5,3,3)):
            pi=list(ident)
            while True:
                rng.shuffle(pi)
                perms=(ident,)*runs[0]+(shift,)*runs[1]+(tuple(pi),)*runs[2]
                rho,tau=components(perms)
                if len(list(cycles(compose(rho,tau))))==1:
                    break
            n,old,pins,words,table=cancellation_table(perms,runs)
            assert len(words)==h*(4*sum(runs)+1+sum(max(0,r-2) for r in runs))
            n,old,pins,words,table=cancellation_table(perms,runs,common_closing=True)
            assert len(words)==6*h*sum(runs)
            n,old,pins,words,table=cancellation_table(perms,runs,common_closing=True,anchors=True)
            assert len(words)==6*h*sum(runs)
            if h<=5 and max(runs)<=5:
                edges=range(h*sum(runs))
                cut=lambda:{e for e in edges if rng.randrange(2)}
                cancellation_table(perms,runs,common_closing=True,anchors=True,primal=cut(),dual=cut())
    print("Checked three modes on twelve orders, including independent primal and dual signed circuits.")


def check_twenty_seven_edge_filling():
    matching=(0,1,26,3,10,23,6,13,11,9,16,5,12,7,20,15,25,14,18,19,17,21,22,8,24,4,2)
    perms=tuple(tuple(matching[i]//3 for i in range(t,27,3)) for t in range(3))
    primal={i for i, bit in enumerate('011111011111111101011110101') if bit=='1'}
    dual={i for i, bit in enumerate('000000001001000000001010001') if bit=='1'}
    _,_,_,_,table=cancellation_table(perms,(1,1,1),common_closing=True,anchors=True,
                                    primal=primal,dual=dual)
    tri=triangulation(table)
    assert tri.size()==6016 and tri.isValid() and tri.isConnected() and tri.isClosed()
    group=regina.GroupPresentation(tri.fundamentalGroup())
    group.simplify()
    assert group.countGenerators()==0
    print("27 matched edges, genus five, closed 6016-tetrahedron native table, trivial group.")


def check_subdivided_maps():
    rng=Random(358011)
    for size in (4,8,12,20):
        circle=list(range(size))
        rng.shuffle(circle)
        edge=[0]*size
        for u,v in zip(circle[::2],circle[1::2]):
            edge[u],edge[v]=v,u
        rotation=tuple((v+1)%size for v in edge)
        subset=lambda:{v for v in range(size) if rng.randrange(2)}
        cancellation_table(None,None,common_closing=True,anchors=True,rotations=(rotation,edge),
                           primal=subset(),dual=subset())
    # A one-vertex, one-face torus. The two curves meet once on the first old edge.
    edge=(2,3,0,1)
    rotation=tuple((v+1)%4 for v in edge)
    n,raw,pins,extra,table=cancellation_table(None,None,common_closing=True,anchors=True,
                            rotations=(rotation,edge),primal_cycles=[[1,-3]],dual_cycles=[[1]])
    assert group_from_words(n,raw+pins+extra).countGenerators()==0
    tri=triangulation(table)
    native=regina.GroupPresentation(tri.fundamentalGroup())
    native.simplify()
    assert tri.isValid() and tri.isClosed() and tri.isConnected() and native.countGenerators()==0
    print("Verified uneven rotations and a simultaneous primal/dual torus basis on native darts.")

    # Double both old torus edges. The intervening two digons give three dual vertices.
    edge=(4,5,6,7,0,1,2,3)
    cyclic=(0,1,2,3,5,4,7,6)
    rotation=[0]*8
    for x,y in zip(cyclic,cyclic[1:]+cyclic[:1]):
        rotation[x]=y
    assert len(list(cycles(compose(rotation,edge))))==3
    n,raw,pins,extra,table=cancellation_table(None,None,common_closing=True,anchors=True,
                            rotations=(rotation,edge),primal_cycles=[[1,-5]],dual_cycles=[[1,2]])
    group=group_from_words(n,raw+pins+extra)
    assert group.countGenerators()==0
    tri=triangulation(table)
    native=regina.GroupPresentation(tri.fundamentalGroup())
    native.simplify()
    assert tri.isValid() and tri.isClosed() and tri.isConnected() and native.countGenerators()==0
    print("Verified a three-face torus basis whose dual word crosses two distinct main disks.")


if __name__=="__main__":
    test()
    check_twenty_seven_edge_filling()
    check_subdivided_maps()
