"""Unweld forward path contacts, append radial slot codes, and read the knot-cover comb."""

from itertools import permutations
from random import Random

from verify_burst_marks_in_sheet_actions import rename, unweld
from verify_fixed_knot_contact_inventory import sheet_involutions
from verify_positive_genus_hyperbolic_plat import check_monodromy, check_plat, check_twists, orbits
from verify_symmetric_plat_sphere_covers import compose


def step(rotation, point, distance):
    for _ in range(distance):
        point = rotation[point]
    return point


def offset(rotation, first, last):
    for d in range(9):
        if first == last:
            return d
        first = rotation[first]
    raise AssertionError('Ports do not belong to the same nine-site orbit')


def native_path(m, permutation, slots, rich):
    j = len(permutation)
    forwards = [1]*m
    for s, (target, (a, f, r)) in enumerate(zip(permutation, slots, strict=True)):
        assert 1 <= f < r <= 8
        if rich:
            forwards[2*s+2] = a%8 + 1
        forwards[m-2*j-1+2*target] = f
    contacts = []
    for v in range(m-1):
        if v % 2 == 0:
            contacts.append((v//2, forwards[v], (v+1)//2, 0))
        else:
            contacts.append(((v+1)//2, 0, v//2, forwards[v]))
    for s, (target, (a, f, r)) in enumerate(zip(permutation, slots, strict=True)):
        target_module = m-2*j-1+2*target
        contacts.append((s+1, a, target_module//2, r))
    return sheet_involutions(m//2, m//2, contacts)


def modules(action):
    a, b, c = action
    blocks = [part for part in orbits((a, b)) if len(part) == 18]
    owner = {v: i for i, block in enumerate(blocks) for v in block}
    ports = [{v for v in block if c[v] in owner and owner[c[v]] != i}
             for i, block in enumerate(blocks)]
    tripod, = (x for x in range(len(a)) if x not in owner and all(row[x] != x for row in action))
    distinguished = b[c[b[tripod]]]
    return compose(b, a), owner, ports, distinguished


def old_forward_cuts(action, m, j, rich):
    rotation, owner, ports, entry = modules(action)
    c = action[2]
    cuts, distal_ports, variable_edges = [], [], []
    for v in range(1, m-1):
        occupied = {offset(rotation, entry, v) for v in ports[owner[entry]] if v != entry}
        distance = min(occupied)
        if rich and v % 2 == 0 and 2 <= v <= 2*j:
            a, = [d for d in occupied if d%8+1 in occupied]
            distance = a%8+1
        forward = step(rotation, entry, distance)
        if v % 2 == 0 and 2 <= v <= 2*j:
            cuts.append((forward, c[forward]))
            match, = ports[owner[entry]] - {entry, forward}
            variable_edges.append((match, c[match]))
        if v % 2 == 1 and v < 2*j:
            # After cutting, this points from the distal old sink to its own source.
            distal_ports.append(forward)
        entry = c[forward]
    assert len(cuts) == len(distal_ports) == len(variable_edges) == j
    return cuts, distal_ports, variable_edges


def attach_grafts(action, grafts):
    # Attach a fresh bare module to a free port by welding its C-tip to a sink joint.
    a, b, c = [list(row) for row in action]
    deleted = set()
    pending = list(grafts)
    while pending:
        old_entry, branches = pending.pop()
        for digit, child in branches:
            x = old_entry
            for _ in range(digit+1):
                x = b[a[x]]
            start = len(a)
            for row in (a, b, c):
                row.extend(range(start, start+27))
            for i in range(9):
                centre, joint = start+i, start+9+i
                following = start+(i+1)%9
                a[centre], a[joint] = joint, centre
                b[joint], b[following] = following, joint
                c[centre], c[start+18+i] = start+18+i, centre
            if c[x] == x:
                centre, joint = start, x
                next_entry = centre
            else:
                centre, joint = x, start+9
                next_entry = joint
            tip = c[centre]
            assert a[tip] == b[tip] == tip and c[joint] == joint
            c[centre], c[joint], c[tip] = joint, centre, tip
            deleted.add(tip)
            pending.append((next_entry, child))
    keep = [v for v in range(len(a)) if v not in deleted]
    new = {v: i for i, v in enumerate(keep)}
    return tuple(tuple(new[row[v]] for v in keep) for row in (a, b, c))


def read_comb(action):
    rotation, owner, ports, distinguished = modules(action)
    c = action[2]
    # Find the first sink from the unique tripod, then its old source successor and chord.
    source_entry = c[rotation[distinguished]]
    chord, = ports[owner[source_entry]] - {source_entry}
    special_port = c[chord]
    special_node = owner[special_port]
    ordered = [step(rotation, special_port, d) for d in range(1, 9)]
    first_back, first_forward = [v for v in ordered if v in ports[special_node]]

    def walk(exit_site, direction):
        targets = []
        while True:
            entry = c[exit_site]
            sites = ports[owner[entry]]
            if len(sites) == 1:
                return targets
            assert len(sites) in (2, 3)
            exit_site = next(step(rotation, entry, (direction*d)%9) for d in range(1, 9)
                             if step(rotation, entry, (direction*d)%9) in sites)
            if len(sites) == 3:
                branch, = sites - {entry, exit_site}
                back, forward = (entry, exit_site) if direction == 1 else (exit_site, entry)
                targets.append((back, forward, branch))

    def tree(entry):
        children = []
        for digit in range(8):
            x = step(rotation, entry, digit+1)
            if x in ports[owner[entry]]:
                children.append((digit, tree(c[x])))
        return tuple(children)

    before = walk(first_back, -1)
    after = walk(first_forward, 1)
    targets = [*reversed(before), (first_back, first_forward, special_port), *after]
    assert len({owner[v] for v, _, _ in targets}) == len(targets)
    marked, colours = {}, []
    for rank, (back, forward, branch) in enumerate(targets):
        src = c[branch]
        source_back, = ports[owner[src]] - {src}
        colours.append((offset(rotation, source_back, src), offset(rotation, back, forward),
                        offset(rotation, back, branch)))
        distal = c[source_back]
        if rank == len(before):
            assert owner[distal] == owner[distinguished]
        else:
            name = tree(distal)
            if name:
                assert name not in marked
                marked[name] = rank
    return len(before), marked, colours


def code(index, length):
    return tuple((index // 8**p) % 8 for p in reversed(range(length)))


def chain(digits):
    result = ()
    for d in reversed(digits):
        result = ((d, result),)
    return result


def graft_size(tree):
    return sum(1+graft_size(subtree) for _, subtree in tree)


def check(permutation, tagged, slots, rng, replay=False, rich=False, names=None):
    j, k = len(permutation), len(tagged)
    m = 4*j+4
    length = 2
    while 8**length < k:
        length += 2
    if names is None:
        names = [chain(code(i, length)) for i in range(k)]
    added = sum(map(graft_size, names))
    assert added % 2 == 0
    action = rename(native_path(m, permutation, slots, rich), rng)
    cuts, distal, chords = old_forward_cuts(action, m, j, rich)
    if replay:
        check_twists(action, m, cuts)
        check_monodromy(action, m, j)
        check_plat(action)
    repaired = unweld(action, cuts)
    assert all(repaired[2][x] == y for x, y in chords)
    assert len(repaired[0]) == 26*m+4
    grafts = [(distal[source], name) for source, name in zip(tagged, names, strict=True)]
    result = rename(attach_grafts(repaired, grafts), rng)
    assert len(result[0]) == 26*(m+added)+4
    special, marked, colours = read_comb(result)
    assert special == permutation[0]
    assert marked == {name: permutation[s] for s, name in zip(tagged, names, strict=True)}
    assert all(colours[t] == slots[s] for s, t in enumerate(permutation))
    if replay:
        check_monodromy(result, m+added, 0)
        if max(map(len, modules(result)[2])) <= 3:
            check_twists(result, m+added, [])
        check_plat(result)
    return special, tuple(marked[name] for name in names)


def main():
    rng = Random(52817)
    cases = 0
    for j in range(1, 5):
        for k in range(j):
            choices = set()
            tagged = tuple(range(1, k+1))
            for index, p in enumerate(permutations(range(j))):
                slots = [(rng.randrange(2, 9), 1, rng.randrange(2, 9)) for _ in p]
                choices.add(check(p, tagged, slots, rng, replay=(k == j-1 and index == 0)))
                cases += 1
            expected = set((v[0], tuple(v[1:])) for v in permutations(range(j), k+1))
            assert choices == expected
    p = rng.sample(range(70), 70)
    tagged = tuple(rng.sample(range(1, 70), 67))
    check(p, tagged, [(2+i%7, 1, 2+i//7%7) for i in range(70)], rng)
    options = [(a, f, r) for a in range(1, 9) for f in range(1, 8) for r in range(f+1, 9)]
    names = [chain((a, b)) for a in range(8) for b in range(8)]
    names.extend(((a, ()), (b, ())) for a in range(8) for b in range(a+1, 8))
    assert len(set(names)) == 92
    mixed = tuple(rng.sample(range(224), 224))
    check(mixed, tuple(range(1, 93)), options, rng, rich=True, names=names)
    # This graft puts a trivalent chamber between the tooth and a degree-nine vertex.
    deep = ((0, ((1, ()), (4, tuple((d, ()) for d in range(8))))), (7, ()))
    check((2, 0, 1), (1,), [(8, 2, 6), (1, 5, 7), (4, 3, 5)], rng,
          rich=True, replay=True, names=[deep])
    print(f'{cases} small comb constructions; 70 contacts with 49 slot pairs and 67 four-digit tags; '
          '224 contacts with all 224 slot states and all 92 two-module rooted trees; deep-graft inverse passed')


if __name__ == '__main__':
    main()
