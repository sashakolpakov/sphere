"""Check guard excursions and materialize every regular core as a native pin."""

from collections import defaultdict

from verify_adaptive_cycle_certificates import check_trivial_presentation, compose, length
from verify_clock_cycle_substitution import inverse, transitive
from verify_complementary_register_slides import align, slide
from verify_dyadic_dispatch import Array, Read
from verify_one_cheap_chord_order import toggle
from verify_register_visit_return import circle, move
from verify_renewed_register_cells import check, restricted_orders


def erase(data, pin, row):
    assert len(data.rows[pin]) == 1
    site, = data.rows[pin]
    name = data.names[site]
    target, = [s for s in data.rows[row] if data.names[s] == name]
    ring = data.orders[name]
    i = ring.index(site)
    assert target in (ring[(i+1) % len(ring)], ring[i-1])
    data.rows[row].remove(target)
    ring.remove(target)


def verify(reads, owner, words, G, marker, firings, packets, answer, *,
           open_targets=False, inspect=None):
    d = len(packets)
    g = G-1
    guard = list(range(marker+1, marker+1+g))
    degree = marker+1+g
    extra = list(range(degree, degree+g)) if open_targets else []
    degree += len(extra)
    if open_targets:
        assert all(not H for H, _, _ in packets) and g + 1 == d

    def register_state(state):
        if not open_targets:
            return state
        return tuple((core[0], extra[i], core[1]) if i < g and len(core) == 2 else core
                     for i, core in enumerate(state))

    initial = register_state(reads[1].state)
    rotor = [a for i, cell in enumerate(initial)
             for a in (guard[i:i+1]+list(cell))]
    start = circle(words[0]+rotor, degree)
    forward, returning = [start], []
    pins = [list(cell) for cell in initial[:g]]
    for e, pin in zip(guard, pins, strict=True):
        mid = toggle(start, [(e, pin[-1])])
        assert all(mid[x] == y for x,y in zip(pin, pin[1:]+pin[:1]))
        forward.extend([mid, start])
    rows = pins+[words[0]]
    ais, reverse_words, states, active = [], [], [], []
    ledger = [marker]
    for t, ((H,w,J), (B,_)) in enumerate(zip(packets, firings, strict=True)):
        i = owner[J[0]]
        state = register_state(reads[1+2*t].state)
        width = 2 if open_targets and i < g else 1
        D, R = list(state[i][:width]), list(state[i][width:])
        split = rotor.index(R[0])
        L = rotor[:split]
        rotated = rotor[split:]+L
        U = rotated[len(R):-len(D)]
        middle, full = move(forward[-1],rotor,rotated,ledger[0])
        busy, end = move(full,B,J+R+[w],D[0])
        other = toggle(end,[(inverse(full)[w],R[-1])])
        V = U+J+R
        assert all(other[x] == y for x,y in zip(V,V[1:]+V[:1]))
        second, undo = move(full,L,L,R[0])
        assert undo == forward[-1]
        forward.extend([middle, full, busy, end])
        back = [other, full]
        return_rows = [V]
        if open_targets and i < g:
            target_pin = [guard[i], D[0]]
            daughter = toggle(full, [(inverse(full)[target_pin[0]], target_pin[-1])])
            assert all(daughter[x] == y for x, y in zip(target_pin, target_pin[::-1]))
            back.extend([daughter, full])
            return_rows.append(target_pin)
        returning.append(back + [second, undo])
        ais.append(len(rows))
        active.append(i)
        states.append(state)
        rows.extend([rotor, B])
        reverse_words.append(return_rows + [L])
        rotor = H+U+J
        ledger = R+[w]+D+ledger
    schedule = forward+[v for step in reversed(returning) for v in step]
    switches = [compose(inverse(v), z) for v,z in zip(schedule,schedule[1:])]
    assert schedule[-1] == start and len(switches) == 2*(degree-1)
    assert all(length(u) == 1 for u in switches) and transitive(switches)
    rows.extend(word for pair in reversed(reverse_words) for word in pair)
    if d <= 7:
        check_trivial_presentation(degree, rows)

    data = Array([Read('', (), [], word) for word in rows])
    data.permutations()
    catalog = defaultdict(list)
    for i in range(g):
        catalog[initial[i]].append(i)
    for a, state in zip(ais, states, strict=True):
        for core in state[:g]:
            catalog[core].append(a)
    reps, definitions = {}, {}
    for core, indexes in catalog.items():
        selected = [(index, align(data,index,list(core))) for index in indexes]
        c = data.next_name
        definitions[c] = len(data.rows)
        data.replace(selected)
        reps[core] = c
    links = []
    for t, a in enumerate(ais[:-1]):
        state = states[t]
        i = active[t]
        common = []
        for delta in range(1,G):
            j = (i+delta) % G
            common += (guard[j:j+1]+[reps[state[j]]]
                       if j < g else list(state[j]))
        common += [guard[i]]
        new = slide(data,a,ais[t+1],common)
        links.append((i,a,new))
    data.permutations()

    core_pin = list(range(g))
    all_pins = {reps[initial[i]]:i for i in range(g)}
    for i, old, new in links:
        erase(data, core_pin[i], old)
        erase(data, old, new)
        core_pin[i] = new
        c = data.names[data.rows[new][0]]
        all_pins[c] = new
    for core, c in reps.items():
        word = definitions[c]
        erase(data,all_pins[c],word+1)
        erase(data,word+1,word)
        assert [data.names[s] for s in data.rows[word]] == list(core)
    assert len(all_pins) == len(catalog) == g+d-1
    data.permutations()
    if d <= 7:
        check_trivial_presentation(data.next_name, [[data.names[s] for s in row] for row in data.rows])
    if inspect is not None:
        return inspect(data, states, ais, guard, active, reps, definitions, all_pins, reverse_words)
    return len(all_pins)


if __name__ == '__main__':
    count = number_of_pins = 0
    for g,b in ((1,1),(1,2),(2,2),(2,3),(3,2),(3,3),(4,2)):
        for visit in restricted_orders(g,b):
            number_of_pins += check(visit,False,True,compiler=verify)
            count += 1
    print('Checked', count, 'partitions and', number_of_pins, 'literal core pins.')
