"""Compile open intervals of actual renewed cells against a changing search tree."""

from collections import Counter
from random import Random

from verify_complementary_register_slides import sweep
from verify_dynamic_register_prefix_tree import balanced, path, raise_root, subtree_info
from verify_renewed_register_cells import check, restricted_orders


def compile_intervals(data, visits, interval_rows, owner, states, rotation_policy, seed):
    size = max(visits)+1
    tree = balanced(0,size)
    rng = Random(seed)
    before = [[data.names[s] for s in row] for row in data.rows]
    old_defs = len(data.definitions)
    samples = []
    cells = {}

    for t in range(len(visits)-1,0,-1):
        first, second = visits[t],visits[t-1]
        lo,hi = sorted((first,second))
        assert (t in interval_rows) == (hi-lo>1)
        if t in interval_rows:
            idx = interval_rows[t]
            sites = data.rows[idx][:-1]
            expected = [name for key in range(lo+1,hi) for name in states[t][key]]
            assert [data.names[s] for s in sites] == expected
            for site in sites:
                key = owner[data.names[site]]
                cells.setdefault((t,key),[]).append(site)

        nodes = {}
        subtree_info(tree,nodes)
        touched = path(tree,first) | path(tree,second)
        if rotation_policy:
            # Both queries use the same snapshot. Rotations can then move the first
            # endpoint and expose a different path to the second on the updated tree.
            tree = raise_root(tree,first)
            touched.update(path(tree,second))
            tree = raise_root(tree,second)
        if rotation_policy == 2 and rng.randrange(3) == 0:
            extra = rng.randrange(size)
            touched.update(path(tree,extra))
            tree = raise_root(tree,extra)
        samples.append((t,lo,hi,nodes,touched))

    # The contribution of a key is an actual one-, two-, or three-letter core.
    # One touched epoch has one possible interval read; outside such epochs an
    # untouched subtree and every core in it must remain constant.
    records = []
    for key in range(size):
        i = 0
        while i < len(samples):
            end = i+1
            if key not in samples[i][4]:
                while end < len(samples) and key not in samples[end][4]:
                    end += 1
            t0,_,_,nodes,_ = samples[i]
            support,left,right = nodes[key]
            current = [states[t0][j] for j in support]
            chosen = []
            for t,lo,hi,state,touched in samples[i:end]:
                assert state[key] == (support,left,right)
                assert [states[t][j] for j in support] == current
                if lo < support[0] and support[-1] < hi:
                    chosen.append(t)
                elif key not in touched:
                    assert not any(lo < j < hi for j in support)
            if chosen:
                records.append((len(support),i,key,left,right,chosen))
            i = end

    tokens = {}
    expansions = {}
    for _,_,key,left,right,chosen in sorted(records,key=lambda r:r[:3]):
        copies = []
        for t in chosen:
            before_key = [tokens[t,left]] if left is not None else []
            after_key = [tokens[t,right]] if right is not None else []
            sites = before_key + cells[t,key] + after_key
            assert 1 <= len(sites) <= 5
            copies.append((interval_rows[t],sites))
        names = [data.names[s] for s in copies[0][1]]
        created = data.replace(copies)
        rep = data.names[created[0]]
        expansions[rep] = [x for a in names for x in expansions.get(a,[a])]
        for t,site in zip(chosen,created,strict=True):
            tokens[t,key] = site

    data.permutations()
    changed_rows = set(interval_rows.values())
    for idx,old in enumerate(before):
        actual = [data.names[s] for s in data.rows[idx]]
        if idx in changed_rows:
            assert [x for a in actual for x in expansions.get(a,[a])] == old
        else:
            assert actual == old
    raw = sum(len(before[idx])-1 for idx in changed_rows)
    references = sum(len(data.rows[idx])-1 for idx in changed_rows)
    touches = sum(len(s[4]) for s in samples)
    for t,lo,hi,_,touched in samples:
        if hi-lo > 1:
            assert len(data.rows[interval_rows[t]])-1 <= 5*len(touched)
    assert references <= 5*touches
    definitions = data.definitions[old_defs:]
    assert len(definitions) == len(records) <= size+2*touches
    definition_sites = sum(len(word)+3 for word,_,_ in definitions)
    physical = sum(map(len,data.rows))
    assert physical == sum(map(len,before))-raw+references+definition_sites
    assert definition_sites <= 8*(size+2*touches)
    return raw, touches, references, definition_sites, physical


def run(order, policy, seed):
    result = []
    def compiler(reads,*args):
        states = [read.state for read in reads if read.tag == 'A']
        def postprocess(data,visits,interval_rows,owner):
            measured = compile_intervals(data,visits,interval_rows,owner,states,policy,seed)
            result.append(measured)
        return sweep(reads,*args,'linear',postprocess)
    check(tuple(order),False,True,compiler)
    return result[0]


if __name__ == '__main__':
    counts = Counter()
    for g,b in ((1,1),(1,2),(2,2),(2,3),(3,2),(3,3),(4,2)):
        for number,order in enumerate(restricted_orders(g,b)):
            for policy in (0,1,2):
                run(order,policy,17*number+g)
                counts[policy] += 1
    print('Verified renewed partitions by tree policy',dict(counts),flush=True)
    for g,b in ((12,4),(24,4),(48,3)):
        rng = Random(g)
        rounds = []
        for _ in range(b):
            rounds.extend(rng.sample(range(g),g))
        print(g,b,'original literal interior, touched keys, final references, dictionary sites, total',
              *run(rounds,2,g),flush=True)
