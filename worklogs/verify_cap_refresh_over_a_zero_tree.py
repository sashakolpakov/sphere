"""Expose one cap with access to every sector of a current zero tree."""

from random import Random

from cut_registered_corner_ribbon import disk_cycles
from verify_adaptive_ribbon_cap_voltages import sew, verify_flat
from verify_zero_path_pivots_in_the_mirror_bouquet import mirror_bouquet


def refresh_zero_tree(rotation, across, words, tree):
    """Return the sewn ribbon, old dart provenance, and the outer cap vertex."""
    disks = list(disk_cycles(rotation))
    owner = {x:i for i,face in enumerate(disks) for x in face}
    if not tree:
        raise ValueError('Expected at least one tree edge')
    marked = {v for x in tree for v in (x,across[x])}
    vertices = {owner[x] for x in marked}
    if (len(marked) != 2*len(tree) or len(vertices) != len(tree)+1
            or any(words[x] for x in marked)):
        raise ValueError('The selected strips must give a zero tree')
    predecessor = {}
    for face in disks:
        restricted = [v for v in face if v in marked]
        for i,v in enumerate(restricted):
            predecessor[v] = restricted[i-1]

    first, last, source = [], [], []
    for x in range(len(rotation)):
        first.append(len(source))
        source.append(x)
        if x in marked:
            source.append(x)
        last.append(len(source)-1)
    duplicated = [None]*len(source)
    opposite = [None]*len(source)
    for x,y in enumerate(across):
        if x in marked:
            duplicated[first[x]] = last[x]
        duplicated[last[x]] = first[rotation[x]]
        opposite[first[x]], opposite[last[x]] = last[y], first[y]

    curve = []
    used = set()
    x = tree[0]
    while x not in used:
        used.add(x)
        curve.append(last[x])
        x = predecessor[across[x]]
    if len(curve) != 2*len(tree):
        raise ValueError('The chosen strips do not have one tree contour')
    doubled_words = tuple(words[v] for v in source)
    f,q,w,copy = sew(duplicated,opposite,doubled_words,curve)
    original = tuple(source[v] for v in copy)
    new_owner = {x:i for i,face in enumerate(disk_cycles(f)) for x in face}
    targets = {new_owner[x] for x,t in enumerate(original)
               if t not in marked and owner[t] in vertices}
    outer_spokes = [len(copy)+4*j for j in range(len(curve))]
    assert targets <= {new_owner[x] for x in outer_spokes}
    assert all(not w[x] for x in outer_spokes)
    root = new_owner[q[outer_spokes[0]]]
    assert all(new_owner[q[x]] == root for x in outer_spokes)
    return f,q,w,original,root


def sample_tree(rotation, across, words, rng):
    disks = list(disk_cycles(rotation))
    owner = {x:i for i,disk in enumerate(disks) for x in disk}
    candidates = [x for x,v in enumerate(across) if x<v and not words[x]]
    rng.shuffle(candidates)
    visited = {rng.randrange(len(disks))}
    tree = []
    for _ in range(9):
        next_edge = next((x for x in candidates
                          if (owner[x] in visited) != (owner[across[x]] in visited)), None)
        if next_edge is None:
            break
        tree.append(next_edge)
        visited.update((owner[next_edge],owner[across[next_edge]]))
    return tree


if __name__ == '__main__':
    for seed in (31,54,917):
        rng = Random(seed)
        order = list(range(15))
        rng.shuffle(order)
        f,q,w = mirror_bouquet(order)
        for _ in range(15):
            tree = sample_tree(f,q,w,rng)
            if tree:
                f,q,w,_,_ = refresh_zero_tree(f,q,w,tree)
                verify_flat(f,q,w)
    print('Checked the outer cap and all retained sector darts of successive zero trees.')
