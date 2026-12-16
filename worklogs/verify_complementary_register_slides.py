"""Check complementary interval slides, including their physical occurrence rotations."""

from collections import Counter
from random import Random

from verify_clock_cycle_substitution import cycles
from verify_dyadic_dispatch import Array, Read
from verify_renewed_register_cells import check, recover, restricted_orders


def align(data, row_id, names):
    """Rotate a physical row so the prescribed word starts at its beginning."""
    row = data.rows[row_id]
    pos = next(i for i, site in enumerate(row) if data.names[site] == names[0])
    row[:] = row[pos:] + row[:pos]
    assert [data.names[site] for site in row[:len(names)]] == names
    return row[:len(names)]


def copy_before(data, sites):
    """Insert one more use immediately before each given surviving occurrence."""
    fresh = []
    for site in sites:
        name = data.names[site]
        copy = data.allocate(name)
        rotation = data.orders[name]
        rotation.insert(rotation.index(site), copy)
        fresh.append(copy)
    return fresh


def slide(data, old_id, new_id, common):
    """Preserve QY, replace QX by Xh and Yh; for empty Q duplicate Y."""
    if not common:
        data.rows.append(copy_before(data, data.rows[new_id]))
        return len(data.rows) - 1
    old = align(data, old_id, common)
    new = align(data, new_id, common)
    for p, q in zip(old, new, strict=True):
        rotation = data.orders[data.names[p]]
        assert rotation[(rotation.index(p) + 1) % len(rotation)] == q
        rotation.remove(p)
    old_tail = data.rows[old_id][len(common):]
    new_tail = data.rows[new_id][len(common):]
    assert old_tail and new_tail
    helper = data.next_name
    data.next_name += 1
    h1, h2 = data.allocate(helper), data.allocate(helper)
    data.orders[helper] = [h1, h2]
    data.rows[old_id] = old_tail + [h1]
    data.rows.append(copy_before(data, new_tail) + [h2])
    return len(data.rows) - 1


def interior(row, state, owner, excluded):
    """List the full interior cells in their observed cyclic order."""
    part = [name for name in row if owner[name] not in excluded]
    read_cells = list(dict.fromkeys(owner[name] for name in part))
    assert part == [name for i in read_cells for name in state[i]]
    return read_cells


def sweep(reads, owner, words, cell_count, marker, firings, packets, answer, choice,
          postprocess=None):
    count = len(packets)
    base = 1 + 2 * count
    rows = [row.copy() for row in words]
    spans = {}
    visits = [owner[word[1]] for word, _ in firings]
    for t in range(count - 1, 0, -1):
        v = base + 2 * (count - 1 - t)
        rotor, prefix = words[1+2*t], rows[v+1]
        assert rotor[:len(prefix)] == prefix
        suffix = rotor[len(prefix):]
        # The alternative inverse cuts the leading suffix off SL and rejoins it after L.
        current, previous = visits[t], visits[t-1]
        state = reads[1+2*t].state
        excluded = {current, previous}
        linear_interior = list(range(min(excluded)+1, max(excluded)))
        use_suffix = choice == 'suffix' or choice == 'shorter' and len(suffix) < len(prefix)
        if choice == 'linear':
            use_suffix = interior(prefix, state, owner, excluded) != linear_interior
        if use_suffix:
            rows[v+1] = suffix
        cut = rows[v+1]
        inside = interior(cut, state, owner, excluded)
        if choice == 'linear':
            assert inside == linear_interior
        other = prefix if cut is suffix else suffix
        outside = interior(other, state, owner, excluded)
        assert set(inside + outside) == set(range(cell_count)) - excluded
        spans[v] = ([x for i in inside for x in state[i]],
                    [x for i in outside for x in state[i]])

    data = Array([Read('', (), [], row) for row in rows])
    data.permutations()
    for t in range(count - 1):
        old = 1 + 2*t
        changed = owner[firings[t][0][1]]
        state = reads[old].state
        common = [name for delta in range(1, cell_count)
                  for name in state[(changed + delta) % cell_count]]
        slide(data, old, old+2, common)
    interval_rows = {}
    for t in range(count - 1, 0, -1):
        v = base + 2 * (count - 1 - t)
        p, q = spans[v]
        extra = slide(data, v, v+2, q)
        if p:
            chosen = [(j, align(data, j, p)) for j in (v, v+1, extra)]
            data.replace(chosen)
            interval_rows[t] = len(data.rows)-2
        # The retained next state will be re-used across the next boundary.
        assert len(data.rows[v+2]) == len(rows[v+2])
    lengths = sum(len(p) for p, _ in spans.values())
    assert sum(map(len, data.rows)) <= lengths + 65*count + 12*cell_count
    if postprocess is not None:
        postprocess(data, visits, interval_rows, owner)
    r, f, physical = data.permutations()
    names = {site:i for i, cycle in enumerate(cycles(r)) for site in cycle}
    clock = [names[physical[site]] for site in data.rows[0]]
    original = {data.names[s]: names[physical[s]] for s in data.rows[0]}
    marked_rows = []
    for t, (_, q) in enumerate(firings):
        row = data.rows[2+2*t]
        marked_rows.append(([names[physical[s]] for s in row],
                            original[q] if q is not None else None))
    assert recover(clock, original[marker], {original[w] for _,w,_ in packets}, marked_rows) == answer
    assert len(f) == sum(map(len, data.rows))
    return sum(map(len, rows)), len(f), lengths


def main():
    cases = Counter()
    for blocks, size in ((1,1),(1,2),(2,2),(2,3),(3,2),(3,3),(4,2)):
        for visit in restricted_orders(blocks, size):
            for choice in ('prefix','suffix','shorter'):
                def compiler(*args):
                    return sweep(*args, choice)
                check(visit, False, True, compiler=compiler)
                cases[choice] += 1
    print('Verified schedules by choice', dict(cases))
    for g in (8, 16):
        visit = list(range(g))*4
        Random(1216).shuffle(visit)
        for choice in ('prefix','shorter'):
            result = check(tuple(visit), False, True, compiler=lambda *args: sweep(*args, choice))
            print(g, choice, 'raw / after both sweeps / interior lengths', result)


if __name__ == '__main__':
    main()
