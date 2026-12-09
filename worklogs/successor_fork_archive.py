"""Inspect native successor pillows, their complete bank rows, and the cyclic archive."""
from collections import defaultdict
import argparse
import regina as R
from iterated_owner_resets import vertex
from slit_boundary_tools import extract
from successor_bypass_routing import run

EDGE=R.Edge3.edgeNumber


def forks(car):
    result=defaultdict(list)
    for t in car.tri.tetrahedra():
        if t.description().startswith('fork|'):
            _,i,j,p=t.description().split('|')
            result[int(i)].append((t,int(j),int(p)))
    return result


def components(car):
    ids={t.index() for group in forks(car).values() for t,_,_ in group}
    sep,_=extract(car.tri,ids,set())
    return [dict(cells=c.size(),valid=c.isValid(),ball=c.isBall(),H1=str(c.homology()),
                 boundary=c.countBoundaryTriangles()) for c in sep.triangulateComponents()]


def inspect(car):
    raw=components(car)
    order=sorted(forks(car),reverse=True)
    erased=0
    def corners(t,j,p):
        names=[vertex(car.v),vertex(car.b),vertex(car.owners[j]),vertex(car.owners[p])]
        return [next(k for k in range(4) if t.vertex(k).index()==v) for v in names]
    for idx in order:
        (a,j,p),(b,_,_)=forks(car)[idx]
        V,B,G,W=corners(a,j,p)
        if a.adjacentTetrahedron(W)!=b:
            continue
        assert a.adjacentTetrahedron(V)==b
        diagonal=a.edge(EDGE[B][G])
        assert diagonal.degree()==2 and car.tri.move20(diagonal)
        erased+=1
    car.audit()
    rows=defaultdict(list)
    for group in forks(car).values():
        for t,j,p in group:
            V,B,G,W=corners(t,j,p)
            rows[t.edge(EDGE[G][W]).index()].append((
                t.edge(EDGE[V][B]).index(),t.triangle(W).index(),t.triangle(G).index()))
    for row in rows.values():
        labels,first,second=zip(*row)
        assert len(set(first))==len(first) and len(set(second))==len(second)
        assert max(labels.count(x) for x in labels)<=2
    return dict(raw_fork_components=raw,erased_pairs=erased,remaining_rows=len(rows),
                remaining_fork_cells=2*len(forks(car)),edge_simple=True)


def cyclic_archive(car):
    from fan_archive_compression import short_disk_certificate, recone_certificate

    cells = {t.index() for group in forks(car).values() for t, _, _ in group}
    block, _ = extract(car.tri, cells, set())
    assert block.countComponents() == 1 and block.isSolidTorus()
    cert = short_disk_certificate(car.tri, cells)
    assert cert.complete and cert.face_pairs == 1
    assert len(cert.steps) == 1 and cert.steps[0]['disk_triangles'] == 1
    marked_cut = [(car.tri.tetrahedron(i).description(), f)
                  for i, f in cert.steps[0]['faces']]
    replacement, kept = recone_certificate(car.tri, cert)
    car.transport(replacement, lambda t: kept[t.index()]).audit()
    return dict(raw_cells=len(cells), solid_torus=True, marked_meridian=marked_cut,
                original_boundary=cert.original_boundary, opened_boundary=cert.final_boundary,
                source_cells=car.tri.size(), reconed_cells=replacement.size())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cyclic', action='store_true',
                        help='replay the co-sweep cycle and verify its marked meridian')
    if parser.parse_args().cyclic:
        order = (2,8,1,10,14,3,16,4,5,11,0,17,6,7,9,12,13,15,18)
        print(run(order, cyclic_archive))
    else:
        print(run((8,0,4,1,6,2,3,7,5), inspect))
