"""Run successive sparse cap exchanges in a single sphere with all true handles preinstalled."""

from itertools import permutations

from verify_sparse_rear_hub_reset import path_pillow
from verify_two_sparse_private_handle_exchanges import first_detached, second_detached, second_fold
from verify_two_sparse_through_labels import read_throughs


def schedule(n, reds, greens, *, verify_links=True, track_lower_disk=False):
    assert len(reds)==len(greens) and len(reds)>=2 and reds[0]==1
    mesh, rows, first, corners = first_detached(
        n,greens[0],reds[1],additional_reds=reds[2:],track_pillow=track_lower_disk,
    )
    paths = [first]
    spent = {*range(1,7),greens[0]-1,greens[0]}
    detachment_lengths = [4]

    def record(mesh,w,vertices,faces):
        detachment_lengths.append(len(faces))
        return path_pillow(mesh,w,vertices,faces)

    for k,(red,green) in enumerate(zip(reds[1:],greens[1:],strict=True),1):
        if k>1:
            prefix = f'later {red} '
            rows.update({name[len(prefix):]:i for name,i in rows.items() if name.startswith(prefix)})
            corners.update({name[len(prefix):]:q for name,q in corners.items() if name.startswith(prefix)})
        parts,carry,named = second_fold(mesh,rows,[e for path in paths for e in path],corners,red,green)
        still_pending = {name:i for name,i in named.items()
                         if name.startswith('later ') and int(name.split()[1]) in reds[k+1:]}
        still_pending.update({name:i for name,i in named.items() if name.startswith('lower-pillow ')})
        mesh,rows,old,new,_ = second_detached(
            n,green,red,spent,parts,carry,keep_rows=still_pending,detach=record,
            pillow_index=k if track_lower_disk else None,
        )
        spans = []
        stop = 0
        for p in paths:
            spans.append(old[stop:stop+len(p)])
            stop += len(p)
        assert stop==len(old)
        paths = [*spans,new]
        spent.update({*range(red,red+6),green-1,green})

    if verify_links:
        matrix = read_throughs(mesh,rows,list(zip(reds,greens,strict=True)),paths)
        assert all(tuple(map(abs,line))==tuple(int(j//2==i) for j in range(2*len(reds)))
                   for i,line in enumerate(matrix))
    return mesh, rows, paths, detachment_lengths


if __name__ == '__main__':
    previous = []
    for greens in permutations((32,38,45)):
        sphere,_,paths,lengths = schedule(52,(1,10,19),greens)
        assert all(sphere.isIsomorphicTo(before) is None for before in previous if before.size()==sphere.size())
        previous.append(sphere)
        print(greens,sphere.size(),list(map(len,paths)),lengths,flush=True)
