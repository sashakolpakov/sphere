"""Compare the punctured two-colour surfaces with native upper-gap fillings."""

from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon, disk_cycles
from verify_chronological_cap_for_interval_roots import multiply
from verify_half_turn_gates_in_ordered_chunks import chunk_clocks, half_turn_gates
from verify_two_matching_batches_on_paired_prisms import cap_batch
from verify_upper_gap_words_of_interval_roots import cyclic_word


def inverse(perm):
    result = [0] * len(perm)
    for x, y in enumerate(perm):
        result[y] = x
    return result


def orbits(first, second):
    unseen = set(range(len(first)))
    result = []
    while unseen:
        queue = [unseen.pop()]
        for x in queue:
            for y in (first[x], second[x]):
                if y in unseen:
                    unseen.remove(y)
                    queue.append(y)
        result.append(queue)
    return result


def raw_upper_charts(bank, width, fixed_role):
    rotation, across, names, p, upper, lower, circuits = half_turn_gates(bank, width)
    pinv = inverse(p)
    words = []
    for _, s, sign, kind in names:
        i, odd = divmod(s, 2)
        label = -pinv[i]-1 if odd else i+1
        words.append((sign*label,) if kind == 'e' else ())
    # Non-fixed odd returns duplicate an even law once the chunk gates die.
    chosen_lower = [row for row,circuit in zip(lower, circuits)
                    if not circuit[0]%2 or (pinv[circuit[0]//2] % width == fixed_role)]
    f,q,words,history = cap_batch(rotation, across, words, upper+chosen_lower)
    disks = list(disk_cycles(f))
    owner = {x:i for i,disk in enumerate(disks) for x in disk}
    keep = {owner[x] for x,h in enumerate(history)
            if isinstance(h,int) and names[h][0]=='U'}
    keep.update(owner[q[x]] for x,h in enumerate(history)
                if owner[x] in keep and isinstance(h,tuple))
    rows = {}
    for seed in sorted(keep):
        if seed not in keep:
            continue
        queue, paths = [seed], {seed:()}
        keep.remove(seed)
        component = {}
        for u in queue:
            for x in disks[u]:
                v = owner[q[x]]
                path = (*paths[u],x)
                if v in keep:
                    keep.remove(v)
                    queue.append(v)
                    paths[v] = path
                elif v in paths:
                    other = paths[v]
                    i = 0
                    while i<min(len(path),len(other)) and path[i]==other[i]:
                        i += 1
                    row = (*path[i:], *(q[d] for d in reversed(other[i:])))
                    wd = cyclic_word(multiply(*(words[d] for d in row)))
                    if wd:
                        component[wd] = row
        assert len(component)<=1
        assert not (rows.keys() & component.keys())
        rows.update(component)
    return f,q,rows


def binary_rank(rows):
    basis = {}
    for row in rows:
        value = 0
        for x in row:
            value ^= 1 << abs(x)
        while value:
            pivot = value.bit_length()
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return len(basis)


def check(interior):
    k, width = len(interior[0]), len(interior)+2
    assert width%2 and k>=2
    a = width//2
    order = [(j*(a+1))%width for j in range(width)]
    assert (order[0],order[-1])==(0,a)
    P = dict(zip(order,[list(range(k)),*interior,[(i-1)%k for i in range(k)]]))
    bank = chunk_clocks([inverse(P[r]) for r in range(width)])
    f,q,actual = raw_upper_charts(bank,width,0)
    retained,all_words = {}, set()
    predicted = sum(k-len(list(disk_cycles(p))) for p in interior)
    for u,v in zip(order,order[1:]):
        components = orbits(P[u],P[v])
        product = [P[v][P[u][i]] for i in range(k)]
        circles = list(disk_cycles(product))
        predicted -= len(circles)-len(components)
        omit = {min(block) for block in components}
        for circle in circles:
            wd = cyclic_word(tuple(z for i in circle for z in (-width*i-u-1,-width*P[u][i]-v-1)))
            assert wd in actual
            all_words.add(wd)
            if not omit.intersection(circle):
                retained[wd] = actual[wd]
    singleton = {cyclic_word((-width*i-a-1,-width*i-1)) for i in range(k)}
    ports = singleton & actual.keys()
    assert len(ports)==k-1 and actual.keys()==all_words|ports
    retained.update((wd,actual[wd]) for wd in ports)
    cut_normal_ribbon(f,q,[1 if x<y else -1 for x,y in enumerate(q)],retained.values())
    monochrome = [tuple(i+1 for i in c) for c in disk_cycles(bank)]
    assert width*k-binary_rank([*monochrome,*retained])==predicted
    return predicted,len(retained)


if __name__=='__main__':
    rng = Random(416)
    tests = [[p] for p in permutations(range(4))]
    tests += [[rng.sample(range(k),k) for _ in range(count)]
              for k,count in ((5,3),(7,3),(6,5),(11,5)) for _ in range(6)]
    tally = [check(table) for table in tests]
    print(f'{len(tests)} colour chains, {sum(n for _,n in tally)} certified native caps, '
          f'largest residual rank {max(r for r,_ in tally)}.')
