#!/usr/bin/env python3
"""Exact C5 guard audit. No census; all identifications come from face maps."""
from itertools import combinations
from collections import defaultdict, Counter


def key(xs): return tuple(sorted(xs))

class DSU:
    def __init__(self, xs): self.p = {x:x for x in xs}
    def find(self, x):
        if self.p[x] != x: self.p[x] = self.find(self.p[x])
        return self.p[x]
    def join(self, x, y): self.p[self.find(x)] = self.find(y)

class Complex:
    def __init__(self): self.T = {}; self.G = {}
    def add(self, name, vs):
        assert name not in self.T and len(set(vs)) == 4
        self.T[name] = key(vs)
    def faces(self, name): return [(name, key(f)) for f in combinations(self.T[name], 3)]
    def glue(self, f, g, mp=None):
        assert f not in self.G and g not in self.G and f != g
        assert f in self.faces(f[0]) and g in self.faces(g[0])
        if mp is None: mp = dict(zip(f[1], f[1]))
        assert set(mp) == set(f[1]) and set(mp.values()) == set(g[1])
        self.G[f] = (g, mp); self.G[g] = (f, {v:k for k,v in mp.items()})
    def unglue(self, f):
        g, mp = self.G.pop(f); del self.G[g]
        return g, mp
    def classes(self, cut=frozenset()):
        E = DSU((k,key(e)) for k,vs in self.T.items() for e in combinations(vs,2))
        V = DSU((k,v) for k,vs in self.T.items() for v in vs)
        for f,(g,mp) in self.G.items():
            if f in cut: continue
            for e in combinations(f[1],2): E.join((f[0],key(e)), (g[0],key(mp[v] for v in e)))
            for v in f[1]: V.join((f[0],v),(g[0],mp[v]))
        return E,V
    def replace(self, old, new):
        """Ball replacement with uniquely labelled boundary triangles."""
        old = set(old); boundary = {}
        for k in old:
            for f in self.faces(k):
                g,mp = self.G[f]
                if g[0] not in old:
                    assert f[1] not in boundary
                    boundary[f[1]] = (g,mp)
        for k in old:
            for f in self.faces(k):
                if f in self.G: self.unglue(f)
            del self.T[k]
        buckets = defaultdict(list)
        for k,vs in new.items():
            self.add(k,vs)
            for f in self.faces(k): buckets[f[1]].append(f)
        for vs,fs in buckets.items():
            if vs in boundary:
                assert len(fs)==1
                g,mp=boundary.pop(vs); self.glue(fs[0],g,mp)
            else:
                assert len(fs)==2, (vs,fs)
                self.glue(*fs)
        assert not boundary
    def move23(self, f, prefix):
        g,_ = self.G[f]; shared=f[1]
        a=next(v for v in self.T[f[0]] if v not in shared)
        b=next(v for v in self.T[g[0]] if v not in shared)
        assert a != b
        new={prefix+''.join(e):(a,b,*e) for e in combinations(shared,2)}
        self.replace([f[0],g[0]],new)
        return list(new)
    def lune(self, f, g, short_tet, prefix):
        """Cut two faces of one edge; select a sector by a material tet."""
        e=key(set(f[1]) & set(g[1])); assert len(e)==2
        x=next(v for v in f[1] if v not in e)
        y=next(v for v in g[1] if v not in e)
        E,_=self.classes(); root=E.find((f[0],e))
        star={k for k,vs in self.T.items() if set(e)<=set(vs) and E.find((k,e))==root}
        cuts={f,g,self.G[f][0],self.G[g][0]}
        reach={short_tet}; todo=[short_tet]
        while todo:
            k=todo.pop()
            for h in self.faces(k):
                if set(e)<=set(h[1]) and h not in cuts:
                    l=self.G[h][0][0]
                    if l not in reach: reach.add(l); todo.append(l)
        assert reach < star
        self.add(prefix+'s',(*e,x,y)); self.add(prefix+'l',(*e,x,y))
        for h in (f,g):
            other,mp=self.unglue(h); assert all(a==b for a,b in mp.items())
            hs,hl=(h,other) if h[0] in reach else (other,h)
            self.glue(hs,(prefix+'s',h[1])); self.glue(hl,(prefix+'l',h[1]))
        for v in e: self.glue((prefix+'s',key((v,x,y))),(prefix+'l',key((v,x,y))))
        return prefix+'s',prefix+'l'
    def subdiv_edge(self, occurrence, z, prefix):
        E,_=self.classes(); root=E.find(occurrence); e=occurrence[1]; x,y=e
        old=[k for k,vs in self.T.items() if set(e)<=set(vs) and E.find((k,e))==root]
        saved={f:self.G[f] for k in old for f in self.faces(k)}
        replacement={}
        for k in old:
            for i,end in enumerate(e):
                name=prefix+k+str(i); self.add(name, (set(self.T[k])-{end})|{z})
                replacement[k,end]=name
        for k in old:
            for f in self.faces(k):
                if f in self.G: self.unglue(f)
            del self.T[k]
        def images(f):
            k,vs=f
            if k not in old: return [f]
            if set(e)<=set(vs): return [(replacement[k,end],key((set(vs)-{end})|{z})) for end in e]
            missing=next(end for end in e if end not in vs)
            return [(replacement[k,missing],vs)]
        for f,(g,mp) in saved.items():
            assert all(a==b for a,b in mp.items())
            for h,j in zip(images(f),images(g)):
                if h not in self.G: self.glue(h,j)
        for k in old:
            a,b=(replacement[k,end] for end in e)
            self.glue((a,key(set(self.T[a])&set(self.T[b]))),(b,key(set(self.T[a])&set(self.T[b]))))
    def dummy(self, k, s, p, x, w, z, prefix):
        # Stellar subdivision then the specified 2->3. Transfers specify the seam below.
        self.replace([k],{prefix+'S'+v:tuple((set((s,p,x,w))-{v})|{z}) for v in (s,p,x,w)})
        self.move23((prefix+'S'+p,key((x,w,z))),prefix+'D')
    def face(self, vs, edge=None):
        fs=[f for k in self.T for f in self.faces(k) if f[1]==key(vs)]
        if edge:
            E,_=self.classes(); root=E.find(edge)
            fs=[f for f in fs if E.find((f[0],edge[1]))==root]
        assert len(fs)==2 and self.G[fs[0]][0]==fs[1], (vs,fs)
        return fs[0]
    def closed(self): assert len(self.G)==4*len(self.T)


def build(n, stations):
    C=Complex(); poles=['u','v','r','h','p']
    for i in range(n):
        for j in range(5): C.add(f'J{j}_{i}',(poles[j],poles[(j+1)%5],f's{i}',f's{(i+1)%n}'))
    buckets=defaultdict(list)
    for k in C.T:
        for f in C.faces(k): buckets[f[1]].append(f)
    for fs in buckets.values(): assert len(fs)==2; C.glue(*fs)
    for i in stations:
        x,y=f's{i}',f's{(i+1)%n}'
        C.lune((f'J0_{i}',key(('u',x,y))),(f'J4_{i}',key(('p',x,y))),f'J4_{i}',f'LU{i}')
        C.lune((f'J0_{i}',key(('v',x,y))),(f'J1_{i}',key(('r',x,y))),f'J1_{i}',f'LV{i}')
        C.subdiv_edge((f'J4_{i}',key((x,y))),f'P{i}',f'SU{i}_')
        C.subdiv_edge((f'J1_{i}',key((x,y))),f'R{i}',f'SV{i}_')
    C.closed(); assert len(C.T)==5*n+8*len(stations)
    return C


def seam_audit(C, fs):
    """Embedded surface check using actual ambient edge/vertex classes."""
    E,V=C.classes(); incidence=defaultdict(list); link=defaultdict(list)
    for f in fs:
        for e in combinations(f[1],2): incidence[E.find((f[0],key(e)))].append(f)
        for v in f[1]:
            ends=[E.find((f[0],key((v,w)))) for w in f[1] if w!=v]
            link[V.find((f[0],v))].append(ends)
    bad={e:faces for e,faces in incidence.items() if len(faces)!=2}
    assert not bad, ('surface edge incidence',bad)
    for v,ls in link.items():
        adj=defaultdict(list)
        for a,b in ls: adj[a].append(b); adj[b].append(a)
        assert all(len(x)==2 for x in adj.values()), ('vertex degree',v)
        reached=set(); todo=[next(iter(adj))]
        while todo:
            a=todo.pop()
            if a not in reached: reached.add(a); todo.extend(adj[a])
        assert len(reached)==len(adj), ('vertex link disconnected',v)
    chi=len(link)-len(incidence)+len(fs)
    assert chi==2,chi
    cut=set(fs)|{C.G[f][0] for f in fs}
    components=[]; unseen=set(C.T)
    while unseen:
        todo=[next(iter(unseen))]; part=set()
        while todo:
            k=todo.pop()
            if k not in unseen: continue
            unseen.remove(k); part.add(k)
            todo.extend(C.G[f][0][0] for f in C.faces(k) if f not in cut)
        components.append(part)
    assert len(components)==2, len(components)
    return cut,components


def write(C,n,m,t):
    sm,st=f's{m}',f's{t}'; c,a=f's{(m+1)%n}',f's{(t+1)%n}'
    b,d=f's{(m-1)%n}',f's{(t-1)%n}'
    C.move23((f'J0_{m}',key(('u',sm,c))),'M')
    C.move23((f'J0_{t}',key(('v',st,a))),'T')
    C.lune(C.face(('u','v',sm)),C.face(('u','v',st)),'M'+''.join(key(('u',c))),'PAIR')
    before_dummy=len(C.T)
    C.dummy('M'+''.join(key((sm,c))),'v','p',c,sm,'ZP','DP')
    C.dummy('T'+''.join(key((st,a))),'u','r',a,st,'ZR','DR')
    assert len(C.T)==before_dummy+8
    for prefix,s,p,x,w,z in [('DP','v','p',c,sm,'ZP'),('DR','u','r',a,st,'ZR')]:
        outputs={k:vs for k,vs in C.T.items() if k.startswith(prefix)}
        assert len(outputs)==5
        E,_=C.classes(); diagonal=defaultdict(list)
        for k,vs in outputs.items(): diagonal[E.find((k,key((s,p))))].append(key(v for v in vs if v not in (s,p)))
        assert sorted(sorted(v) for v in diagonal.values())==sorted([sorted([key((x,z)),key((w,z))]),sorted([key((z,x)),key((x,w)),key((w,z))])])
        print('DUMMY',prefix,'PASS: five-tet table, two distinct diagonal germs, net +4')
    C.closed()
    # Source private and target private bigons; old master end triangles.
    path=['u']; i=(t+1)%n
    while True:
        path.append(f's{i}')
        if i==(m-1)%n: break
        i=(i+1)%n
    path.append('h'); i=(t-1)%n
    while True:
        path.append(f's{i}')
        if i==(m+1)%n: break
        i=(i-1)%n
    path.append('v')
    faces=[]
    def take(vs,edge=None): faces.append(C.face(vs,edge))
    # Rail caps and t disk: these faces have separate rail germs.
    take(('u','v','p')); take(('u','v','r'))
    for k in ('PAIRs','PAIRl'): faces.append((k,key(('u','v',st))))
    for pole in ('p','r'):
        for x,y in zip(path,path[1:]):
            if (pole,x,y)==('p',c,'v'):
                take(('v','p',c),('DPD'+''.join(key((c,'ZP'))),key(('v','p'))))
            elif (pole,x,y)==('r','u',a):
                take(('u','r',a),('DRD'+''.join(key((a,'ZR'))),key(('u','r'))))
            elif (pole,x,y)==('p','u',a): take((pole,x,y),(f'J4_{(t+1)%n}',key(('u','p'))))
            elif (pole,x,y)==('r',c,'v'): take((pole,x,y),(f'J1_{(m+1)%n}',key(('v','r'))))
            else: take((pole,x,y))
    for pole,s,z in [('p','u',f'P{m}'),('r','v',f'R{t}'),('p','v','ZP'),('r','u','ZR')]:
        fs=[f for k in C.T for f in C.faces(k) if f[1]==key((pole,s,z))]
        assert len(fs)==4
        seen=set()
        for f in fs:
            if f not in seen: faces.append(f); seen.update((f,C.G[f][0]))
    assert len(set(faces))==len(faces)
    return faces,path


def reflection(C, fs, parts):
    E,V=C.classes(); edge_faces=defaultdict(list)
    for f in fs:
        for e in combinations(f[1],2): edge_faces[E.find((f[0],key(e)))].append(f)
    swap={v:v for vs in C.T.values() for v in vs}
    for a,b in [('p','r'),('P0','ZR'),('R12','ZP')]: swap[a]=b; swap[b]=a
    start=next(f for f in fs if f[1]==key(('u','v','p')))
    target=next(f for f in fs if f[1]==key(('u','v','r')))
    fm={start:target}; todo=[start]; em={}
    while todo:
        f=todo.pop(); g=fm[f]
        assert key(swap[v] for v in f[1])==g[1]
        for e in combinations(f[1],2):
            a=E.find((f[0],key(e))); b=E.find((g[0],key(swap[v] for v in e)))
            assert a not in em or em[a]==b
            em[a]=b
            ff=next(h for h in edge_faces[a] if h!=f)
            gg=next(h for h in edge_faces[b] if h!=g)
            if ff in fm: assert fm[ff]==gg
            else: fm[ff]=gg; todo.append(ff)
    assert len(fm)==len(fs) and all(fm[fm[f]]==f for f in fs)
    assert all(em[em[e]]==e for e in em)
    archive=next(p for p in parts if 'PAIRs' in p)
    assert 'PAIRl' in archive
    side=next(p for p in parts if p is not archive)
    inner={}; outer={}
    for f in fs:
        g,_=C.G[f]
        inner[f],outer[f]=(f,g) if f[0] in side else (g,f)
    for f in fs: C.unglue(inner[f])
    for f in fs: C.glue(inner[f],outer[fm[f]],{v:swap[v] for v in inner[f][1]})
    # Rechart the moved side, never identify edges by these labels.
    def rename(k,v): return swap[v] if k in side else v
    def face(f): return f[0],key(rename(f[0],v) for v in f[1])
    G=C.G; C.G={}
    C.T={k:key(rename(k,v) for v in vs) for k,vs in C.T.items()}
    for f,(g,mp) in G.items():
        ff,gg=face(f),face(g)
        if ff not in C.G: C.glue(ff,gg,{rename(f[0],v):rename(g[0],w) for v,w in mp.items()})
    C.closed()
    assert all(all(v==w for v,w in mp.items()) for _,mp in C.G.values())
    print('REFLECTION PASS: involution on',len(fm),'faces and',len(em),'edge germs; moved',len(side),'tetrahedra')
    return side


def edge_cycle(C, occurrence):
    E,_=C.classes(); root=E.find(occurrence)
    occurrences=[o for o in E.p if E.find(o)==root]
    # One opposite-edge interval per tetrahedral occurrence, joined by face pairing.
    k,e=occurrences[0]; initial=(k,e,next(v for v in C.T[k] if v not in e))
    cur=initial; sequence=[]; seen=set()
    while cur not in seen:
        seen.add(cur); k,e,x=cur
        y=next(v for v in C.T[k] if v not in e and v!=x)
        sequence.append(x)
        f=(k,key((*e,y))); g,mp=C.G[f]
        cur=(g[0],key(mp[v] for v in e),mp[y])
    assert cur==initial and len(seen)==len(occurrences)
    return sequence


def cyclic_equal(a,b):
    return len(a)==len(b) and any(a==c[i:]+c[:i] for c in (b,b[::-1]) for i in range(len(b)))


def inspect(C, stations):
    E,V=C.classes()
    groups=defaultdict(list)
    for o in E.p: groups[E.find(o)].append(o)
    pole_groups=[os for os in groups.values() if set(os[0][1])<=set(('u','v','r','h','p'))]
    ids={}
    for j,os in enumerate(sorted(pole_groups,key=lambda os:(os[0][1],min(os)))):
        root=E.find(os[0]); ids[root]='E'+str(j)
        print('EDGE',ids[root],''.join(os[0][1]),'degree',len(os),'link',','.join(edge_cycle(C,os[0])))
    print('UNUSED GUARDS: actual boundary edge ids')
    banks={}
    for i in stations:
        if i in (0,12): continue
        banks[i]={}
        for letter in ('P','R'):
            z=letter+str(i); fs=[]; seen=set()
            for k in C.T:
                for f in C.faces(k):
                    if z in f[1] and len(set(f[1]) & set(('u','v','p','r')))==2 and f not in seen:
                        fs.append(f); seen.update((f,C.G[f][0]))
            assert len(fs)==2
            bounds=[]; rims=[]
            for f in fs:
                e=key(v for v in f[1] if v!=z)
                bounds.append(E.find((f[0],e)))
                rims.append({E.find((f[0],key((z,v)))) for v in e})
            assert rims[0]==rims[1] and bounds[0]!=bounds[1]
            banks[i][letter]=set(bounds)
            print(i,letter,z,[(ids[b],groups[b][0][1]) for b in bounds])
    for letter in ('P','R'):
        for i,j in [(3,6),(15,18),(3,15)]:
            common=banks[i][letter]&banks[j][letter]
            print('FOUR_FACE',letter,i,j,'shared boundary',sorted(ids[e] for e in common))
            assert bool(common)==((i<12)==(j<12))
    for poles,j in [(('h','p'),3),(('h','r'),2)]:
        seq=edge_cycle(C,(f'J{j}_1',key(poles)))
        assert cyclic_equal(seq,[f's{i}' for i in range(24)])
    assert C.G[('PAIRs',key(('u','s0','s12')))][0]==('PAIRl',key(('u','s0','s12')))
    assert C.G[('PAIRs',key(('v','s0','s12')))][0]==('PAIRl',key(('v','s0','s12')))
    assert len(edge_cycle(C,('PAIRs',key(('s0','s12')))))==2
    print('PASS: both original hp/hr orders and the two-tetrahedron mt lune survive')
    return banks

def global_checks(C):
    C.closed(); E,V=C.classes()
    eg=defaultdict(list); vg=defaultdict(list)
    for o in E.p: eg[E.find(o)].append(o)
    for o in V.p: vg[V.find(o)].append(o)
    for os in eg.values(): edge_cycle(C,os[0])
    # Each vertex link is a connected closed surface (edge cycles above), chi=2.
    for os in vg.values():
        lv=set(); lf=set()
        for k,v in os:
            for w in C.T[k]:
                if w!=v: lv.add((E.find((k,key((v,w)))),v))
            for f in C.faces(k):
                if v in f[1]: lf.add(min(f,C.G[f][0]))
        assert len(lv)-len(lf)+len(os)==2
    assert len(vg)-len(eg)+len(C.G)//2-len(C.T)==0
    print('GLOBAL PASS V,E,F,T =',len(vg),len(eg),len(C.G)//2,len(C.T),
          '; every edge link one cycle; every vertex link chi=2')


def all_guard_network(C):
    E,_=C.classes(); graph=defaultdict(set)
    zs=[f'{p}{i}' for i in range(0,24,3) for p in ('P','R')]+['ZP','ZR']
    for z in zs:
        fs=[]; seen=set()
        for k in C.T:
            for f in C.faces(k):
                if z in f[1] and len(set(f[1])&set('uvpr'))==2 and f not in seen:
                    fs.append(f); seen.update((f,C.G[f][0]))
        assert len(fs)==2,(z,fs)
        es=[E.find((f[0],key(v for v in f[1] if v!=z))) for f in fs]
        rims=[{E.find((f[0],key((z,v)))) for v in f[1] if v!=z} for f in fs]
        assert rims[0]==rims[1] and es[0]!=es[1]
        graph[es[0]].add(es[1]); graph[es[1]].add(es[0])
    parts=[]; unseen=set(graph)
    while unseen:
        todo=[next(iter(unseen))]; part=set()
        while todo:
            e=todo.pop()
            if e not in unseen: continue
            unseen.remove(e); part.add(e); todo.extend(graph[e])
        parts.append(part)
    assert len(parts)==4
    assert all(len(part)-1==sum(len(graph[e]) for e in part)//2 for part in parts)
    print('ALL 18 BIGONS survive; guard-network component sizes',sorted(map(len,parts)))
    return parts


def second_diagnosis(C):
    # The prescribed two moves are legal, but their opposite poles are both r.
    C.move23(('J0_3',key(('u','s3','s4'))),'SECOND_M')
    C.move23(('J0_15',key(('v','s15','s16'))),'SECOND_T')
    ws='SECOND_M'+''.join(key(('s3','s4')))
    wt='SECOND_T'+''.join(key(('s15','s16')))
    assert C.T[ws]==key(('v','r','s3','s4'))
    assert C.T[wt]==key(('u','r','s15','s16'))
    print('SECOND source residual W =',C.T[ws],'; target W =',C.T[wt])
    C.lune(C.face(('u','v','s3')),C.face(('u','v','s15')),
           'SECOND_M'+''.join(key(('u','s4'))),'SECOND_PAIR')
    def occurrences(vs): return [f for k in C.T for f in C.faces(k) if f[1]==key(vs)]
    assert len(occurrences(('u','r','s16')))==2
    assert key(('v','p','s4')) not in [f[1] for f in C.faces(ws)]
    E,_=C.classes()
    # Remaining P3 disk still ends at its r-u bank, whereas the requested
    # p-cone's first material triangle has the distinct p-u master.
    source_master=(next(k for k in C.T if k.startswith('SU3_J4_')),key(('u','r')))
    target_master=('J4_16',key(('u','p')))
    assert E.find(source_master)!=E.find(target_master)
    fresh_target=(wt,key(('u','r')))
    assert E.find(source_master)!=E.find(fresh_target)
    assert all(E.find((f[0],key(('u','r'))))==E.find(fresh_target) for f in occurrences(('u','r','s16')))
    guard_edges=set()
    for k in C.T:
        for f in C.faces(k):
            zs=[v for v in f[1] if v.startswith(('P','R','Z'))]
            if len(zs)==1 and len(set(f[1])&set('uvpr'))==2:
                guard_edges.add(E.find((k,key(v for v in f[1] if v!=zs[0]))))
    assert E.find(fresh_target) not in guard_edges
    print('SECOND FAIL: source preparation inserts r, target inserts r;')
    print('  source dummy face v p s4 is absent from W;')
    print('  the only u r s16 face uses the fresh target ur, distinct from the P3 master ur;')
    print('  fresh target ur has no incident pre-existing guard bigon.')
    print('  P3 guard ends at the ur bank, not the up master at u p s16.')
    global_checks(C)

def main():
    n=24; stations=list(range(0,n,3)); m,t=0,12
    C=build(n,stations)
    print('INITIAL',len(C.T),'tetrahedra;',stations,'real stations, two spacers each')
    fs,path=write(C,n,m,t)
    print('PREPARED',len(C.T),'tetrahedra; path',','.join(path),'seam faces',len(fs))
    cut,parts=seam_audit(C,fs)
    print('SEAM PASS', sorted(len(p) for p in parts))
    reflection(C,fs,parts)
    inspect(C,stations)
    global_checks(C)
    all_guard_network(C)
    second_diagnosis(C)

if __name__=='__main__': main()
