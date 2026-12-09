"""Replace a group of opposite-child gates by one skip over discarded guard pockets."""
from verify_doubled_fan_pair_merger import replace_patch
from verify_forced_switch_port_order import exact, order_on_rail, same_cyclic
from verify_open_pair_bridge import initial, physical_edge
from verify_refined_opposite_page import class_zero, disk_chart, fold_page
from verify_refined_passive_bridge import install_pages


def checked_edges(tri, rows, marks):
    rail=None
    flags={}
    for j,g in marks.items():
        labels={'T+','V+',g}
        choices=[(i,next(f for f,label in enumerate(row) if label not in labels))
                 for i,row in enumerate(rows) if labels<=set(row)]
        assert len({tri.tetrahedron(i).triangle(f).index() for i,f in choices})==1
        i,f=choices[0]
        current=physical_edge(tri,rows,i,'T+','V+')
        if rail is not None:
            assert current==rail
        rail=current
        flags[j]=tri.tetrahedron(i).triangle(f)
    return order_on_rail(tri,rail,flags)


def check(widths,first,last):
    assert first%2==last%2==0 and first>=2 and last<len(widths)-1
    tri,rows,paths=initial(widths)
    tri,rows=install_pages(tri,rows,paths)
    pockets=list(range(first+1,last,2))
    marks={}
    for j in pockets:
        l,g,r=paths[j]
        marks[j]=g
        cells=[exact(rows,labels) for labels in (('T+','V+','A',l),('V+','A',l,g))]
        new=[['T+',g,u,v] for u,v in (('V+','A'),('A',l),(l,'V+'))]
        tri,rows,_=replace_patch(tri,rows,cells,new)
    initial_order=checked_edges(tri,rows,marks)
    assert same_cyclic(initial_order,pockets)
    tri,rows,paths=class_zero(widths,reduce=True,prepared=(tri,rows,paths))
    assert same_cyclic(checked_edges(tri,rows,marks),pockets)
    joint=[paths[first][0]]
    for k in range(first,last+1):
        section=paths[k] if k%2 else [paths[k][0],paths[k][-1]]
        assert section[0]==joint[-1]
        joint+=section[1:]
    s,t=joint[0],joint[-1]
    removed=[]
    for a,b in zip(joint,joint[1:]):
        for side in ('V+','V-'):
            removed.append(exact(rows,(side,'B',a,b)))
    nr=[['V+','B',s,t],['B','V-',s,t],['V+','V-',s,t]]
    nr += [['V+','V-',a,b] for a,b in zip(joint,joint[1:])]
    before=tri.size()
    tri,rows,_=replace_patch(tri,rows,removed,nr)
    assert tri.size()==before+3-(len(joint)-1) and tri.isSphere()
    assert same_cyclic(checked_edges(tri,rows,marks),pockets)
    fake=[paths[first-1],[s,t],paths[last+1]]
    disk_chart(tri,rows,fake,1)
    tri,rows,result=fold_page(tri,rows,fake,1,reduce=True)
    final_order=checked_edges(tri,rows,marks)
    assert same_cyclic(final_order,pockets)
    return dict(pockets=pockets,skip_length=len(joint)-1,skip_cells=(len(removed),len(nr)),
                terminal_disk_faces=result['disk_faces'],guard_order=final_order,final_sphere=tri.isSphere())


if __name__=='__main__':
    print(check([4,5,7,2,11,2,9,5,4,7],2,6))
    print(check([4,6,5,2,7,2,11,2,6,2,4,6,5,7],2,10))
