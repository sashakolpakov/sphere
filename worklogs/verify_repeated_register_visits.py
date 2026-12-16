"""Check closed tip-sharing schedules, group reductions and anonymous readouts."""

from collections import Counter
from math import factorial
from random import Random

from verify_adaptive_cycle_certificates import check_trivial_presentation, compose, inverse, length
from verify_clock_cycle_substitution import cycles, transitive
from verify_dyadic_dispatch import Array, Read, compile_nodes, runs
from verify_one_cheap_chord_order import toggle
from verify_register_visit_return import circle, move
from verify_rotor_point_slide import is_planar


def restricted_orders(blocks, multiplicity):
    remaining = [multiplicity]*blocks
    def extend(word, first_unused):
        if not any(remaining):
            yield tuple(word)
            return
        for index in range(min(first_unused+1, blocks)):
            if remaining[index]:
                remaining[index] -= 1
                yield from extend(word+[index], max(first_unused, index+1))
                remaining[index] += 1
    yield from extend([], 0)


def decode(clock, letters, firing_rows):
    """The clock has a marked basepoint and a constant-alphabet packet mask."""
    origin, w_marks, z_marks = letters
    cut = clock.index(origin)
    ordered = clock[cut+1:] + clock[:cut]
    w = [name for name in ordered if name in w_marks][::-1]
    z = [name for name in ordered if name in z_marks][::-1]
    when_w = {name:i for i,name in enumerate(w)}
    when_z = {name:i for i,name in enumerate(z)}
    parent = {}
    for row in firing_rows:
        (t,) = [when_w[x] for x in row if x in when_w]
        found = [when_z[x] for x in row if x in when_z and when_z[x] != t]
        assert len(found) <= 1
        parent[t] = found[0] if found else None
    roots = []
    for t in range(len(w)):
        p = parent[t]
        assert p is None or p < t
        roots.append(t if p is None else roots[p])
    return roots


def renamed_inverse(clock, marker, packets, firing, expected):
    random = Random(767 + len(clock))
    all_names = sorted(set(clock).union(*map(set,firing)))
    labels = all_names.copy()
    random.shuffle(labels)
    rename = dict(zip(all_names,labels))
    def row(word):
        k = random.randrange(len(word))
        return [rename[x] for x in word[k:]+word[:k]]
    rows = list(map(row, firing))
    random.shuffle(rows)
    markers = (rename[marker], {rename[p[0]] for p in packets}, {rename[p[1]] for p in packets})
    assert decode(row(clock), markers, rows) == expected


def compile_checked_words(reads, owner, expected_words, cell_count):
    """Rebuild the raw physical words, compile their ranges and verify every definition."""
    def cyclically_equal(a, b):
        if len(a) != len(b):
            return False
        start = b.index(a[0])
        return a == b[start:] + b[:start]

    data = Array(reads)
    raw = [[data.names[s] for s in row] for row in data.rows]
    assert all(cyclically_equal(a, b) for a, b in zip(raw, expected_words, strict=True))
    data.permutations()
    compile_nodes(data, reads, 0, cell_count, owner)
    r, f, physical = data.permutations()
    expansions = {name: [name] for row in raw for name in row}
    for i, (names, new, helper) in enumerate(data.definitions):
        defining, bigon = data.rows[len(raw)+2*i:len(raw)+2*i+2]
        assert [data.names[s] for s in defining] == names+[helper]
        assert [data.names[s] for s in bigon] == [new,helper]
        expansions[new] = [name for x in names for name in expansions[x]]
    for i, row in enumerate(raw):
        assert row == [name for s in data.rows[i] for name in expansions[data.names[s]]]
    assert len(r) == sum(len(row) for row in data.rows)
    return data, r, f, physical, sum(map(len, raw))


def check_compiled(reads, owner, expected_words, clock, marker, packets, expected):
    """Verify the anonymous inverse from the compiled rotations and protected rows."""
    data, r, f, physical, raw_cost = compile_checked_words(reads, owner, expected_words, len(packets))
    poles = {s: k for k, cycle in enumerate(cycles(r)) for s in cycle}
    rows = cycles(f)
    clock_sites = [physical[s] for s in data.rows[0]]
    clock_row, = [row for row in rows if clock_sites[0] in row]
    masks = {name: poles[site] for name,site in zip(clock,clock_sites,strict=True)}
    packet_mask = (masks[marker], {masks[p[0]] for p in packets},
                   {masks[p[1]] for p in packets})
    marked = {physical[data.rows[h][0]] for h,read in enumerate(reads) if read.tag=='B'}
    firing = [[poles[s] for s in row] for row in rows if marked.intersection(row)]
    assert decode([poles[s] for s in clock_row], packet_mask, firing) == expected
    return raw_cost, len(r)


def check(visit, simplify=True, compile_ranges=False):
    visits = list(visit)
    special = max(visits)+1
    visits.append(special)
    sizes = Counter(visits)
    size = sum(1+s for s in sizes.values())
    stacks = {}
    position = 0
    for block,size_in_block in sorted(sizes.items()):
        u = list(range(position,position+size_in_block))
        r = position+size_in_block
        stacks[block] = (u,r)
        position = r+1
    seen = Counter()
    packets = []
    for block in visits:
        seen[block] += 1
        packet_size = 3 if seen[block] < sizes[block] else 2
        packets.append(list(range(size,size+packet_size)))
        size += packet_size
    marker = size
    size += 1
    d = len(visits)
    assert size == 4*d+1
    time = [x for p in reversed(packets) for x in p]
    clock = [marker]+time
    rotor = [x for u,r in stacks.values() for x in u[::-1]+[r]]
    cells = [(x,r) if x == u[0] else (x,)
             for u,r in stacks.values() for x in reversed(u)]
    owner = {x:i for i,cell in enumerate(cells) for x in cell}
    reads = [Read('T',tuple(cells),[],clock)]
    reverse_reads = []
    previous_cell = d-1
    initial = circle(clock+rotor,size)
    ledger = [marker]
    forward, returning = [initial], []
    chosen, firing = [], []
    progress = Counter()
    tips = {block:r for block,(_,r) in stacks.items()}
    for t,block in enumerate(visits):
        packet = packets[t]
        u = stacks[block][0][progress[block]]
        r = tips[block]
        w,z = packet[:2]
        assert time[-len(packet):] == packet
        cut = rotor.index(r)
        prefix, suffix = rotor[:cut], rotor[cut:]
        assert prefix[-1] == u
        rotated = suffix+prefix
        U = rotated[1:-1]
        assert U
        mid, full = move(forward[-1],rotor,rotated,ledger[0])
        busy, end = move(full,packet+[r],packet[1:]+[r,w],u)
        alternate = toggle(end,[(inverse(full)[w],r)])
        daughter = U+packet[1:]+[r]
        if compile_ranges:
            state = tuple(cells)
            cell = owner[u]
            assert state[cell] == (u,r)
            others = [(cell+j)%d for j in range(1,d)]
            prefix_cells = [(previous_cell+j)%d
                            for j in range(1, 1+(cell-previous_cell-1)%d)]
            reads.extend([Read('A',state,[list(range(d))],[]),Read('B',state,[],packet+[r])])
            reverse_reads.append([Read('V',state,runs(others),packet[1:]+[r]),
                                  Read('L',state,runs(prefix_cells),[u])])
            if len(packet)==3:
                q = packet[2]
                owner[z], owner[q] = cell-1, cell
                assert cell > 0 and cells[cell-1] == (stacks[block][0][progress[block]+1],)
                cells[cell-1] += (z,)
                cells[cell] = (q,)
            else:
                owner[z] = cell
                cells[cell] = (z,)
            previous_cell = cell
        assert all(alternate[x] == y for x,y in zip(daughter,daughter[1:]+daughter[:1]))
        separate, undo = move(full,prefix,prefix,suffix[0])
        assert undo == forward[-1]
        forward.extend([mid,full,busy,end])
        returning.append([alternate,full,separate,undo])
        chosen.append((rotor,packet+[r],daughter,prefix))
        firing.append(packet+[r])
        time = time[:-len(packet)]
        rotor = U+packet[1:]
        ledger = [r,w,u]+ledger
        assert end == circle(time+rotor+ledger,size)
        progress[block] += 1
        tips[block] = z
    schedule = forward + [row for group in reversed(returning) for row in group]
    assert schedule[-1] == initial
    switches = [compose(inverse(a),b) for a,b in zip(schedule,schedule[1:])]
    assert len(switches) == 2*(size-1) and all(length(s) == 1 for s in switches)
    assert transitive(switches)
    first = {}
    expected = [first.setdefault(block,t) for t,block in enumerate(visits)]
    renamed_inverse(clock, marker, packets, firing, expected)
    words = [clock] + [row for a,b,_,_ in chosen for row in (a,b)]
    words += [row for _,_,v,l in chosen[::-1] for row in (v,l)]
    # Replacing P by its time complement keeps the actual chronological rotations planar.
    blocks = [[] for _ in range(size)]
    physical = []
    k = 0
    for word in words:
        current = []
        for x in word:
            current.append(k)
            blocks[x].append(k)
            k += 1
        physical.append(current)
    assert is_planar(blocks,physical)
    if simplify:
        check_trivial_presentation(size,words)
    if compile_ranges:
        for pair in reversed(reverse_reads):
            reads.extend(pair)
        return check_compiled(reads,owner,words,clock,marker,packets,expected)


if __name__ == '__main__':
    for g,b in [(1,1),(1,2),(2,2),(2,3),(3,2),(3,3),(4,2)]:
        count = 0
        for visits in restricted_orders(g,b):
            check(visits, simplify=g*b <= 6)
            count += 1
        expected = factorial(g*b)//(factorial(b)**g*factorial(g))
        assert count == expected
        print(g, b, count)
    for g,b in [(1,2),(2,2),(2,3),(4,4),(8,4),(16,4)]:
        visit = tuple(range(g))*b
        raw,compiled = check(visit,simplify=False,compile_ranges=True)
        print(g,b,'round-robin raw',raw,'compiled',compiled)
