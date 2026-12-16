"""Check sphere schedules with registered triple packets and exact clock-digit cost."""

from itertools import permutations
from math import factorial

from verify_clock_cycle_substitution import cycles
from verify_dyadic_dispatch import Array, Read
from verify_moving_pivot_packet_return import circle_on
from verify_one_cheap_chord_order import toggle


def register_state(g, alpha, active, beta):
    """Apply the current p permutation, then the active disjoint q-clock switches."""
    time = {j:t for t,j in enumerate(beta)}
    result = ([g+(alpha[i]-1) % g for i in range(g)] +
              [(j+1) % g for j in range(g)] +
              [2*g+(t+1) % g for t in range(g)])
    for j in active:
        q, w = g+(j-1) % g, 2*g+(time[j]-1) % g
        result[q], result[w] = result[w], result[q]
    return result


def erase_copy(data, row_number, reference, names):
    row = data.rows[row_number]
    at = next(k for k,s in enumerate(row) if data.names[s] == names[0])
    row[:] = row[at:] + row[:at]
    sites = row[:len(names)]
    assert [data.names[s] for s in sites] == names
    for j in (0, len(names)-1):
        order = data.orders[names[j]]
        assert order[(order.index(reference[j])+1) % len(order)] == sites[j]
    for name,s in zip(names,sites,strict=True):
        data.orders[name].remove(s)
    del row[:len(names)]


def check(beta):
    g = len(beta)
    position = {i:t for t,i in enumerate(beta)}
    clock = list(range(2*g, 3*g))
    def q(i):
        return g+(i-1) % g
    packets = [[i,q(i)] for i in range(g)]
    triples = [pair+[clock[position[i]]] for i,pair in enumerate(packets)]
    current = register_state(g, circle_on(list(range(g)), g), (), beta)
    initial = current.copy()
    initial_rows = cycles(initial)
    assert len(initial_rows) == 2

    # The extra out-and-back excursion pins q(0) and joins the two switch supports.
    pin_state = toggle(current, [(g-1,q(0))])
    assert [q(0)] in [list(c) for c in cycles(pin_state)]
    path_one = [current]
    for k in range(1,g):
        current = register_state(g, circle_on(list(range(k,g)), g), (), beta)
        path_one.append(current)
    for k in range(1,g):
        current = current[:2*g] + [2*g+j for j in circle_on(list(range(k,g)),g)]
        path_one.append(current)
    assert {tuple(c) for c in cycles(current)} == {tuple(p) for p in packets} | {(w,) for w in clock}
    for j in beta:
        current = toggle(current, [(q(j),clock[position[j]])])
        path_one.append(current)
    assert {tuple(c) for c in cycles(current)} == {tuple(triple) for triple in triples}

    path_two = [initial, register_state(g,circle_on(list(range(g)),g), [0], beta)]
    daughters = []
    digits = []
    for i in range(1,g):
        p = i-1
        mid = register_state(g,circle_on(list(range(p,g)),g), range(i+1), beta)
        row, = [list(c) for c in cycles(mid) if p in c]
        at = row.index(p)
        row = row[at:]+row[:at]
        expected = [p,q(i),clock[position[i]]]
        idle = []
        digit = 0
        t = (position[i]+1) % g
        while beta[t] != p:
            j = beta[t]
            if j < p:
                expected.extend(triples[j])
                idle.append(j)
            else:
                expected.append(clock[t])
                digit += 1
            t = (t+1) % g
        assert row == expected
        daughters.append((row,idle))
        digits.append(digit)
        path_two.extend([mid,register_state(g,circle_on(list(range(i,g)),g), range(i+1), beta)])
    for k in range(1,g):
        current = path_two[-1].copy()
        remaining = circle_on(list(range(k,g)),g)
        for t in range(g):
            current[clock[t]] = beta[remaining[t]]
        path_two.append(current)
    assert path_two[-1] == path_one[-1]
    assert len(path_one)-1 == len(path_two)-1 == 3*g-2
    full = [initial,pin_state,*path_one,*reversed(path_two[:-1])]
    assert len(full)-1 == 2*(3*g-1)
    graph = {s:set() for s in range(3*g)}
    for left,right in zip(full,full[1:]):
        u,v = [s for s in graph if left[s]!=right[s]]
        assert left[u] == right[v] and left[v] == right[u]
        graph[u].add(v)
        graph[v].add(u)
    seen = {0}
    stack = [0]
    while stack:
        for v in graph[stack.pop()] - seen:
            seen.add(v)
            stack.append(v)
    assert len(seen) == 3*g

    raw = [*initial_rows,[q(0)],*packets,*[[w] for w in clock],*triples]
    first_triple = 3+2*g
    first_daughter = len(raw)
    raw.extend(row for row,_ in reversed(daughters))
    data = Array([Read('',(),[],row) for row in raw])
    data.permutations()
    for row_id, (_, idle) in enumerate(reversed(daughters), first_daughter):
        for j in idle:
            erase_copy(data,row_id,data.rows[first_triple+j],triples[j])
    r,f,physical = data.permutations()
    assert len(f) == 12*g-2+sum(digits)
    # Decode using the two rooted initial row cycles and the masked Q triple cycles.
    final_names = {s:k for k,c in enumerate(cycles(r)) for s in c}
    decode = lambda row: [final_names[physical[s]] for s in row]
    old = list(map(decode,data.rows[:2]))
    for k, name in enumerate([0,clock[0]]):
        ref = final_names[physical[next(s for s in data.rows[k] if data.names[s] == name)]]
        at = old[k].index(ref)
        old[k] = old[k][at:]+old[k][:at]
    times = {v:k for k,v in enumerate(old[1])}
    indices = {v:k for k,v in enumerate(old[0][::2])}
    result = [-1]*g
    for row in data.rows[first_triple:first_daughter]:
        names = decode(row)
        t, = [times[x] for x in names if x in times]
        i, = [indices[x] for x in names if x in indices]
        result[t] = i
    assert result == beta
    # The digits invert even without a time or packet naming dictionary.
    circle = [g-1]
    for i in reversed(range(1,g)):
        pos = circle.index(i)
        circle = circle[pos:]+circle[:pos]
        circle.insert(digits[i-1]+1, i-1)
    pos = circle.index(0)
    assert circle[pos:]+circle[:pos] == beta
    return tuple(digits)


if __name__ == '__main__':
    for g in range(2,9):
        digits = {check([0,*perm]) for perm in permutations(range(1,g))}
        assert len(digits) == factorial(g-1)
        print(g,len(digits),'minimum and maximum inactive clock costs',
              min(sum(d) for d in digits),max(sum(d) for d in digits))
