"""Compile frozen prefixes on the actual one-varying-bin four-pivot schedule."""

from copy import deepcopy
from itertools import groupby, permutations
from random import Random

from verify_complementary_register_slides import align
from verify_four_pivot_packet_clock import check as check_schedule


def lca_range(lo, hi, positions):
    """Smallest node of the balanced ordered tree containing the positions."""
    low, high = min(positions), max(positions)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if high < mid:
            hi = mid
        elif low >= mid:
            lo = mid
        else:
            break
    return lo,hi


def compile_prefixes(source, back, begin, w, beta):
    data = deepcopy(source)
    g = len(beta)
    spatial = [j for j in beta if j%4 == 2]
    location = {j:t for t,j in enumerate(spatial)}
    ordered = sorted(spatial)
    uses = {j:[] for j in ordered}
    expected = {j:[w(x) for x in spatial[:location[j]] if x>j] for j in ordered}
    for offset in range(1,len(back)-1):
        hi = g-offset
        j, = [x for x in range(hi-3,hi+1) if x%4==2]
        assert [w(x) for x in back[offset][3]] == expected[j]
        uses[j].append(begin+offset)
    assert all(uses.values())
    raw_size = sum(map(len,data.rows))
    total_letters = sum(len(uses[j])*len(expected[j]) for j in ordered)
    final_refs = sum(len(uses[j]) for j in ordered if expected[j])
    original_rows = len(data.rows)
    nodes, defined = 0, []
    leaves = {}

    def visit(items, lo, hi, inherited):
        nonlocal nodes
        nodes += 1
        if len(items) == 1:
            leaves[items[0]] = inherited
            return
        mid = (lo+hi)//2
        for _, run in groupby(items, key=lambda j:location[j] < mid):
            part = list(run)
            child_lo,child_hi = lca_range(lo,hi,[location[j] for j in part])
            frozen = [w(j) for j in spatial[lo:child_lo] if j>part[0]]
            alias = inherited
            if frozen:
                prefix = ([] if inherited is None else [inherited])+frozen
                # Physical time is reverse activation order. All copies in this temporal run
                # are consecutive even when one address supplies several pivot daughters.
                rows = sorted(row for j in part for row in uses[j])
                copies = [(row,align(data,row,prefix)) for row in rows]
                starts = data.replace(copies)
                alias = data.names[starts[0]]
                defined.append((len(frozen), inherited is not None))
            visit(part,child_lo,child_hi,alias)

    visit(ordered,0,len(ordered),None)
    r,_,_ = data.permutations()
    assert nodes <= 2*len(ordered)-1
    assert len(data.rows) == original_rows+2*len(defined)
    assert len(r) == raw_size-total_letters+final_refs+sum(length+3+parent for length,parent in defined)
    # Expand every new alias through its actual defining row.
    expansions = {}
    for t in range(original_rows,len(data.rows),2):
        word, pair = [[data.names[s] for s in row] for row in data.rows[t:t+2]]
        assert word[-1] == pair[1]
        expansions[pair[0]] = [z for x in word[:-1] for z in expansions.get(x,[x])]
    clock_names = set(map(w,ordered))
    for j in ordered:
        alias = leaves[j]
        assert ([] if alias is None else expansions[alias]) == expected[j]
        for idx in uses[j]:
            physical = [data.names[s] for s in data.rows[idx]]
            assert not clock_names.intersection(physical)
            if alias is not None:
                assert physical.count(alias) == 1
    return nodes,sum(length for length,_ in defined),len(r)


def check(bin_two, g):
    parts = [list(range(r,g,4)) for r in range(4)]
    parts[1].reverse()
    parts[3].reverse()
    parts[2] = list(bin_two)
    beta = sum(parts,[])
    result = []
    check_schedule(beta, inspect=lambda *args:result.append(compile_prefixes(*args,beta)))
    return result[0]


if __name__ == '__main__':
    for g in (7,11,15,19):
        words = list(permutations(range(2,g,4)))
        for word in words:
            check(word,g)
        print(g,'orders',len(words))
    for g in (33,65,129):
        word = list(range(2,g,4))
        Random(g).shuffle(word)
        print(g,'time nodes, frozen letters, physical columns',check(word,g))
