"""Check the physical returns, switch budget, two clocks and charged pairs."""

from collections import Counter
from itertools import permutations

from verify_protected_rungs_on_unequal_reversing_intervals import Components


def rotation(words):
    return {x: word[(i + 1) % len(word)] for word in words for i, x in enumerate(word)}


def cycles(p):
    seen = set()
    for start in p:
        if start in seen:
            continue
        row = []
        x = start
        while x not in seen:
            seen.add(x)
            row.append(x)
            x = p[x]
        assert x == start
        yield row


def variable(j, phase):
    a, c, x, d, y = [(role, j) for role in 'acxdy']
    words = {
        'T': [(a,y), (c,x,d)],
        'L1': [(a,), (c,x,d), (y,)],
        'L2': [(a,d,c,x), (y,)],
        'L3': [(a,d,x), (c,), (y,)],
        'B': [(a,d,x), (c,y)],
        'H1': [(a,), (d,x), (c,y)],
        'H2': [(a,x,d), (c,y)],
        'H3': [(a,y,c,x,d)],
    }
    return rotation(words[phase])


def guard(j, active):
    a, c = ('a', j), ('c', j)
    return rotation([(a,c)] if active else [(a,), (c,)])


def cyclic_eq(xs, ys):
    return len(xs) == len(ys) and any(xs == ys[k:] + ys[:k] for k in range(len(ys)))


def check_rotation(rows):
    """Euler test on the actual column permutations after the erasures."""
    poles = {}
    relators = []
    size = 0
    for row in rows:
        if not row:
            continue
        relators.append(list(range(size, size + len(row))))
        for variable_name in row:
            poles.setdefault(variable_name, []).append(size)
            size += 1
    r = rotation(poles.values())
    f = rotation(relators)
    fi = {j:i for i,j in f.items()}
    ri = {j:i for i,j in r.items()}
    s = {i:fi[r[f[i]]] for i in f}
    faces = {i:ri[s[i]] for i in f}
    comp = Components(size)
    for i in f:
        comp.join(i,r[i])
        comp.join(i,s[i])
    components = len({comp.root(i) for i in f})
    assert 2*len(poles) + len(list(cycles(faces))) == size + 2*components


def shortened_rows(records, use_y):
    for kind,row in records:
        if kind in ('pin','bigon'):
            yield row
            continue
        keep = []
        for k,(role,j) in enumerate(row):
            if (role == 'a' and j != 0) or (role == 'y' and not use_y):
                continue
            if role in ('x','d'):
                if kind == 'heavy' or (use_y and kind == 'clock'):
                    continue
                if use_y and kind == 'light':
                    neighbour = row[(k + (1 if role == 'd' else -1)) % len(row)]
                    if neighbour == ('x' if role == 'd' else 'd', j):
                        continue
            keep.append((role,j))
        yield keep


def check(order):
    n = len(order)
    # A negative name -j is the guard between variables j and j+1 in C.
    a_order = [0]
    for j in order:
        if j < n:
            a_order.append(-j)
        a_order.append(j)
    c_order = [0]
    for j in range(1, n+1):
        c_order.append(j)
        if j < n:
            c_order.append(-j)
    clock = rotation([[('a', j) for j in a_order], [('c', j) for j in c_order]])
    table = {}
    for j in c_order:
        table.update(variable(j, 'B') if j > 0 else guard(j, False))
    index = {x:i for i,x in enumerate(table)}
    comps = Components(len(table))
    steps = 0

    def physical():
        return {x:clock.get(y,y) for x,y in table.items()}

    def account(a,b):
        nonlocal steps
        comps.join(index[a],index[b])
        steps += 1

    def change(block):
        u,v = [x for x in block if table[x] != block[x]]
        assert block[u] == table[v] and block[v] == table[u]
        account(u,v)
        table.update(block)

    def row_at(x):
        return next(row for row in cycles(physical()) if x in row)

    def short_row(row, pair, permit_single):
        # Start at a C name to keep the ends of a token together.
        letters = [x for x in row if x[0] not in ('a','y')]
        cut = next(i for i,x in enumerate(letters) if x[0] == 'c')
        letters = letters[cut:] + letters[:cut]
        out = []
        paid = 0
        i = 0
        while i < len(letters):
            role, j = letters[i]
            if role == pair[0] and i+1 < len(letters) and letters[i+1] == (pair[1],j):
                paid += 1
                i += 2
            else:
                assert permit_single or role not in ('x','d')
                out.append(letters[i])
                i += 1
        return out, paid

    b = physical()
    records = [('clock',row) for row in cycles(b)]
    for j in a_order[1:]:
        a = ('a', j)
        pred = next(x for x in b if b[x] == a)
        account(pred,a)
        account(pred,a)
        switched = b.copy()
        switched[pred], switched[a] = switched[a], switched[pred]
        assert switched[a] == a
        records.append(('pin',[a]))
    for j in range(1, n+1):
        change(variable(j,'H1'))
        assert cyclic_eq(row_at(('x',j)), [('x',j),('d',j)])
        records.append(('bigon',row_at(('x',j))))
        change(variable(j,'H2'))
    change(variable(1,'H3'))
    early_y = 0
    for j in range(1, n):
        change(variable(j+1,'H3'))
        daughter = row_at(('c',j+1))
        records.append(('heavy',daughter))
        early_y += sum(role == 'y' and i < j for role,i in daughter)
        heavy, _ = short_row(daughter, 'xd', False)
        assert cyclic_eq(heavy, [('c',-j),('c',j+1)])
        change(variable(j,'T'))
    change(guard(0,True))
    assert short_row(row_at(('c',0)), 'xd', False)[0] == [('c',0)]
    records.append(('heavy',row_at(('c',0))))
    change(variable(n,'T'))
    t = physical()
    records.extend(('clock',row) for row in cycles(t))
    assert len(list(cycles(b))) == 2 and len(list(cycles(t))) == 1
    x_orders = lambda p: [[j for role,j in row if role == 'x'] for row in cycles(p)]
    assert any(cyclic_eq(seq,list(order)) for seq in x_orders(b))
    assert cyclic_eq(x_orders(t)[0], list(range(1,n+1)))
    def y_orders(p):
        return [[j for role,j in row if role == 'y'] for row in cycles(p)]
    assert any(cyclic_eq(seq,list(range(1,n+1))) for seq in y_orders(b))
    assert cyclic_eq(y_orders(t)[0],list(order))

    for j in range(1, n+1):
        change(variable(j,'L1'))
        assert row_at(('y',j)) == [('y',j)]
        records.append(('pin',[('y',j)]))
    total_paid = 0
    for left,right in zip(c_order, c_order[1:]):
        change(variable(right,'L2') if right > 0 else guard(right,True))
        reduced, paid = short_row(row_at(('c',right)), 'dx', True)
        records.append(('light',row_at(('c',right))))
        expected = [('c',right)]
        if right > 0:
            expected.append(('x',right))
        if left > 0:
            expected.append(('d',left))
        assert cyclic_eq(reduced,expected)
        total_paid += paid
        change(variable(left,'L3') if left > 0 else guard(left,False))
    change(variable(n,'L3'))
    for j in range(1, n+1):
        change(variable(j,'B'))
    assert physical() == b and steps == 2*(7*n-1)
    assert len({comps.root(i) for i in range(len(table))}) == 1

    previous = {v:order[i-1] for i,v in enumerate(order)}
    insertion_sum = 0
    for j in range(1, n):
        p = previous[j]
        while p != j+1:
            insertion_sum += p < j
            p = previous[p]
    assert insertion_sum == total_paid == early_y
    check_rotation(row for _,row in records)
    check_rotation(shortened_rows(records, use_y=False))
    check_rotation(shortened_rows(records, use_y=True))
    return total_paid


if __name__ == '__main__':
    expected = Counter({0:1})
    for n in range(1,7):
        hist = Counter(check((1,) + p) for p in permutations(range(2,n+1)))
        if n > 1:
            updated = Counter()
            for value,ways in expected.items():
                for i in range(n-1):
                    updated[value+i] += ways
            expected = updated
        assert hist == expected
        print(f'{n} variables, {sum(hist.values())} cyclic orders, paid pairs up to {max(hist)}')
