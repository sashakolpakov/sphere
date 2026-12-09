"""Physical fresh-true-edge pillow chains on join and two-clique seeds."""
import argparse,json,math,random,time
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
from measure_multipole_permutation_slits import Complex,PAIRS
from measure_time_ordered_directory import pillow


def clique_seed(q):
    """Connected sum of two cyclic four-polytope boundaries."""
    c=Complex.__new__(Complex);c.cells=[]
    for cycle in (list(range(q+4)),list(range(4))+list(range(q+4,2*q+4))):
        edges=[(cycle[i],cycle[(i+1)%len(cycle)]) for i in range(len(cycle))]
        facets={tuple(sorted(e+f)) for e,f in combinations(edges,2) if len(set(e+f))==4}
        facets.remove((0,1,2,3));c.cells.extend(sorted(facets))
    c.mates=[[None]*4 for _ in c.cells];faces=defaultdict(list)
    for t,cell in enumerate(c.cells):
        for f in range(4):faces[tuple(v for j,v in enumerate(cell) if j!=f)].append((t,f))
    for pair in faces.values():assert len(pair)==2;c.attach(*pair)
    c.U=0;c.V=2;c.A=1;c.B=3;c.sites=2*q+4;c.next_vertex=2*q+4
    c.cached=None;c.source_sets={};c.moves=[]
    return c


def face_with(c,names):
    names=set(names)
    return next((t,f) for t,cell in enumerate(c.cells) for f in range(4)
                if {v for j,v in enumerate(cell) if j!=f}==names)


def pages(c,ref):
    i,a,b=ref;ends=(c.cells[i][a],c.cells[i][b])
    x,y=[j for j in range(4) if j not in (a,b)]
    state=(i,a,b,x,y);start=state;result=[]
    while True:
        i,a,b,x,y=state
        result.append((min((i,y),c.mates[i][y]),c.cells[i][x]))
        j,f=c.mates[i][x]
        state=(j,c.cells[j].index(ends[0]),c.cells[j].index(ends[1]),c.cells[j].index(c.cells[i][y]),f)
        if state==start:return result
        assert len(result)<=len(c.cells)


def options(c,last,edges,one_pole=False):
    t,i,j=last;result=[]
    for outer in [v for v in range(4) if v not in (i,j)]:
        for inner,stay in ((i,j),(j,i)):
            axis=(t,outer,inner)
            if one_pole and c.U not in (c.cells[t][outer],c.cells[t][inner]):continue
            missing=next(v for v in range(4) if v not in (outer,i,j))
            around=pages(c,axis)
            for face,value in around:
                fresh=frozenset((c.cells[t][stay],value))
                if len(fresh)!=2 or fresh in edges:continue
                quartet=frozenset((c.cells[t][outer],c.cells[t][inner],*fresh))
                assert len(quartet)==4
                result.append(dict(axis=axis,first=(t,missing),second=face,
                                   fresh=fresh,quartet=quartet,degree=len(around)))
    return result


def apply(c,choice,native=False):
    t=pillow(c,choice['axis'],choice['first'],choice['second'],native)
    assert frozenset(c.cells[t][2:])==choice['fresh']
    return t,2,3


def following_count(c,choice,edges,one_pole):
    old_n=len(c.cells);old=[]
    for face in (choice['first'],choice['second']):
        for t,f in (face,c.mates[face[0]][face[1]]):old.append((t,f,c.mates[t][f]))
    last=apply(c,choice);edges.add(choice['fresh'])
    result=len(options(c,last,edges,one_pole));edges.remove(choice['fresh'])
    del c.cells[old_n:];del c.mates[old_n:]
    for t,f,mate in old:c.mates[t][f]=mate
    c.cached=None
    return result


def global_options(c,edges,admissible):
    roots=c.components();seen=set();result=[]
    for t,cell in enumerate(c.cells):
        for e,(a,b) in enumerate(PAIRS):
            root=roots[6*t+e]
            if root in seen:continue
            seen.add(root);around=pages(c,(t,a,b))
            for (one,x),(two,y) in combinations(around,2):
                fresh=frozenset((x,y))
                if len(fresh)!=2 or fresh in edges or not admissible(fresh):continue
                result.append(dict(axis=(t,a,b),first=one,second=two,fresh=fresh,
                                   quartet=frozenset((cell[a],cell[b],x,y)),degree=len(around)))
    return result


def row_copy_schedule(q):
    result=[];amax=q+3;bmin=q+4;bmax=2*q+3
    current_b=bmax
    for row,a in enumerate(range(amax,3,-1)):
        if row:
            previous=a+1
            axis=(0,previous) if row==1 else (previous+1,previous)
            result.append((frozenset((a,current_b)),frozenset(axis)))
        order=range(bmax,bmin-1,-1) if row%2==0 else range(bmin,bmax+1)
        for b in list(order)[1:]:
            axis=(0,current_b) if row==0 else (a+1,current_b)
            result.append((frozenset((a,b)),frozenset(axis)))
            current_b=b
    assert len(result)==q*q-1
    return result


def run(q,seed=0,policy='uniform',one_pole=False,native=False,limit=None,seed_type='join',slack=0,trace=False,fraction=0,restart=False):
    assert q>=5
    if seed_type=='join':
        c=Complex(q);helpers=set(range(q,q+4));initial_pair=(0,q//2)
        first=dict(axis=(0,0,1),first=(0,3),second=(q//2,3),fresh=frozenset(initial_pair))
        maximum=q*(q-3)//2
    else:
        c=clique_seed(q);helpers=set(range(4));initial_pair=(q+3,2*q+3)
        one,two=[face_with(c,(0,1,v)) for v in initial_pair]
        t,_=one;cell=c.cells[t]
        first=dict(axis=(t,cell.index(0),cell.index(1)),first=one,second=two,fresh=frozenset(initial_pair))
        maximum=q*q
    initial_n=len(c.cells)
    edges={frozenset(pair) for cell in c.cells for pair in combinations(cell,2)}
    assert first['fresh'] not in edges
    old_quartets={frozenset(cell) for cell in c.cells}
    rng=random.Random(seed);sig=[c.regina().isoSig()] if native else []
    if native:assert c.regina().isSphere()
    last=apply(c,first,native);edges.add(first['fresh'])
    history=[dict(edge=first['fresh'],quartet=frozenset(c.cells[last[0]]),previous=None)]
    if native:sig.append(c.regina().isoSig())
    branch=[];selected=[];outside=[2];axis_degrees=[];carrier=Counter();runs=1;restarts=[]
    def admissible(pair):
        return not pair&helpers and (all(v<q for v in pair) if seed_type=='join'
                                     else sum(4<=v<q+4 for v in pair)==1)
    bound=limit or maximum;start=time.monotonic();dead=False
    schedule=row_copy_schedule(q) if policy=='row-copy' else None
    while len(history)<bound:
        choices=options(c,last,edges,one_pole);branch.append(len(choices));new_run=False
        if not choices:
            if not restart:dead=True;break
            choices=global_options(c,edges,admissible)
            if not choices:dead=True;break
            new_run=True;runs+=1;restarts.append(len(choices))
        if policy=='lookahead' and not new_run:
            scores=[following_count(c,choice,edges,one_pole) for choice in choices]
            best=max(scores);allowance=max(slack,math.floor(fraction*best))
            choices=[choice for choice,score in zip(choices,scores) if score>=best-allowance]
        if policy=='row-copy':
            assert seed_type=='cliques' and not restart
            fresh,axis=schedule[len(history)-1]
            choices=[choice for choice in choices if choice['fresh']==fresh
                     and frozenset(c.cells[choice['axis'][0]][j] for j in choice['axis'][1:])==axis]
            assert choices, ('missing row-copy move',len(history),fresh,axis)
        selected.append(len(choices));choice=rng.choice(choices)
        previous=None if new_run else history[-1]['edge']
        if previous is not None:assert previous<=choice['quartet'] and len(previous&choice['fresh'])==1
        assert not choice['fresh']&helpers
        if seed_type=='join':assert all(v<q for v in choice['fresh'])
        else:assert sum(4<=v<q+4 for v in choice['fresh'])==1
        count=len(choice['quartet']&helpers)
        if not new_run:
            assert count<=outside[-1]
            if count==outside[-1]==1:assert choice['quartet']&helpers==history[-1]['quartet']&helpers
        outside.append(count);axis_degrees.append(choice['degree'])
        axis_names={c.cells[choice['axis'][0]][j] for j in choice['axis'][1:]}
        kind=('helper' if axis_names&helpers else 'within' if seed_type=='join'
              or all(4<=v<q+4 for v in axis_names) or all(v>=q+4 for v in axis_names) else 'cross')
        carrier[kind]+=1
        last=apply(c,choice,native);edges.add(choice['fresh'])
        history.append(dict(edge=choice['fresh'],quartet=choice['quartet'],previous=previous,
                            axis=tuple(c.cells[choice['axis'][0]][j] for j in choice['axis'][1:]),
                            raw_options=branch[-1],selected_options=selected[-1]))
        if native:sig.append(c.regina().isoSig())
    quads=defaultdict(list)
    for t,cell in enumerate(c.cells):quads[frozenset(cell)].append(t)
    assert len({row['quartet'] for row in history})==len(history)
    for row in history:assert row['quartet'] not in old_quartets and len(quads[row['quartet']])==2
    assert len(c.cells)==initial_n+2*len(history)
    if native:
        tri=c.regina()
        refs={name:(tri.tetrahedron(t),cell.index(name))
              for t,cell in reversed(list(enumerate(c.cells[:initial_n]))) for name in cell}
        current=history[-1]['edge'];by_edge={row['edge']:row for row in history}
        for step in range(len(history),0,-1):
            ids={name:tet.vertex(v).index() for name,(tet,v) in refs.items()}
            physical=[e for e in tri.edges() if frozenset(e.vertex(j).index() for j in(0,1))==frozenset(ids[v] for v in current)]
            assert len(physical)==1 and physical[0].degree()==2
            assert tri.has20(physical[0]) and tri.move20(physical[0])
            assert tri.isSphere() and tri.isoSig()==sig[step-1]
            current=by_edge[current]['previous']
            if current is None and step>1:current=history[step-2]['edge']
        assert current is None
    information=sum(math.log(k) for k in selected)
    result=dict(q=q,seed=seed,seed_type=seed_type,policy=policy,slack=slack,fraction=fraction,one_pole=one_pole,native=native,restart=restart,runs=runs,
                writes=len(history),maximum_fresh_edges=maximum,
                stopped_no_extension=dead,initial_tetrahedra=initial_n,
                tetrahedra=len(c.cells),branch_histogram=dict(sorted(Counter(branch).items())),
                max_extensions=max(branch,default=0),sampler_information_nats=information,
                information_per_write=information/len(history),
                restart_choices=restarts,order_gauge_nats=math.lgamma(runs+1),
                information_minus_order_gauge=information-math.lgamma(runs+1),
                carrier_counts=dict(carrier),
                outside_helper_phases=dict(sorted(Counter(outside).items())),
                max_selected_axis_degree=max(axis_degrees,default=0),seconds=round(time.monotonic()-start,4))
    if trace:
        result['history']=[{key:sorted(value) if isinstance(value,frozenset) else value
                            for key,value in row.items()} for row in history]
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--q',type=int,nargs='+',default=[16,32,64,128])
    parser.add_argument('--seeds',type=int,default=4)
    parser.add_argument('--policy',choices=['uniform','lookahead','row-copy'],default='uniform')
    parser.add_argument('--seed-type',choices=['join','cliques'],default='join')
    parser.add_argument('--one-pole',action='store_true');parser.add_argument('--native',action='store_true')
    parser.add_argument('--limit',type=int);parser.add_argument('--output',type=Path)
    parser.add_argument('--slack',type=int,default=0);parser.add_argument('--trace',action='store_true')
    parser.add_argument('--fraction',type=float,default=0)
    parser.add_argument('--restart',action='store_true')
    args=parser.parse_args();rows=[]
    for q in args.q:
        for seed in range(args.seeds):
            result=run(q,seed,args.policy,args.one_pole,args.native,args.limit,args.seed_type,args.slack,args.trace,args.fraction,args.restart)
            rows.append(result);print(json.dumps(result),flush=True)
            if args.output:args.output.write_text(json.dumps(rows,indent=2)+'\n')
