"""Verify mixed-only cancellation of positive crossing rank on both banks."""

from itertools import product

from regina import engine as regina
from verify_cubic_prism_sphere_actions import original_group
from verify_fourth_involution_rank_repair import ACTIVE, parent_drill
from verify_mixed_face_port_maps import compose, inverse
from verify_six_sheet_three_page_returns import cycles, path


def involutions(sites):
    if not sites:
        yield {}
        return
    i, *others = sites
    for rest in involutions(others):
        yield {i: i, **rest}
    for j in others:
        for rest in involutions([k for k in others if k != j]):
            yield {i: j, j: i, **rest}


def letters(p, previous=0):
    ids = [0]*len(p)
    for i, j in enumerate(p):
        if i < j:
            previous += 1
            ids[i], ids[j] = previous, -previous
    return ids, previous


def cyclic_reduction(tokens):
    stack = []
    for x in tokens:
        if not x:
            continue
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    while len(stack) > 1 and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    return tuple(stack)


def returns(maps, names, family, discard_ends=False):
    for word in family:
        permutation = path(*(maps[colour] for colour in word))
        for circuit in cycles(permutation):
            relator = []
            omit = False
            for start in circuit:
                i = start
                for colour in word:
                    if discard_ends and colour == 'd' and i in (0, len(permutation)-1):
                        omit = True
                    relator.append(names[colour][i])
                    i = maps[colour][i]
            if not omit:
                yield cyclic_reduction(relator)


def eliminates(n, rows):
    live = set(range(1, n+1))
    while live:
        reduced = [cyclic_reduction(t for t in row if abs(t) in live) for row in rows]
        units = {abs(r[0]) for r in reduced if len(r) == 1}
        if not units:
            return False
        live -= units
    return True


def rank(n, words):
    group = regina.GroupPresentation(n)
    for w in words:
        rel = regina.GroupExpression()
        for t in w:
            rel.addTermLast(abs(t)-1, 1 if t > 0 else -1)
        group.addRelation(rel)
    return group.abelianisation().rank()


def bank_rank(p, b, d, side):
    n = len(p)
    ids, generators = letters(p)
    maps = {'a': p, 'b': b, 'c': p, 'd': d}
    names = {'a': ids, 'c': ids, 'b': [0]*n, 'd': [0]*n}
    order = path(b, d) if side == 'red' else path(d, b)
    genus = (1 + generators - len(list(cycles(path(p, order)))))//2
    words = ('ab', 'abd') if side == 'red' else ('bc', 'bcd')
    found = rank(generators, returns(maps, names, words))
    assert found >= genus
    return found


def short_rows(a, b, c, d, discard):
    xx, k = letters(a)
    yy, n = letters(c, k)
    maps = {'a': a, 'c': c, 'b': b, 'd': d}
    names = {'a': xx, 'c': yy, 'b': [0]*len(a), 'd': [0]*len(a)}
    return n, list(returns(maps, names, ('ab', 'bc', 'abd', 'bcd', 'acdb'), discard))


def tiles():
    b, d = (1, 0, 3, 2, 5, 4), (0, 2, 1, 4, 3, 5)
    stock = [tuple(p[i] for i in range(6)) for p in involutions(list(range(6)))]
    assert len(stock) == 76
    red = [p for p in stock if bank_rank(p, b, d, 'red') > 0]
    blue = [p for p in stock if bank_rank(p, b, d, 'blue') > 0]
    accepted = []
    for a, c in product(red, blue):
        if eliminates(*short_rows(a, b, c, d, True)):
            accepted.append((a, b, c, d))
    assert len(accepted) == 30
    return accepted


def check_assembly(blocks, setup):
    columns = [[], [], [], []]
    for block in blocks:
        start = len(columns[0])
        for col, p in zip(columns, block):
            col.extend(start+j for j in p)
        if start:
            columns[-1][start-1:start+1] = [start, start-1]
    a, b, c, d = map(tuple, columns)
    assert min(bank_rank(a, b, d, 'red'), bank_rank(c, b, d, 'blue')) >= len(blocks)
    assert eliminates(*short_rows(a, b, c, d, False))
    x, y, edges = setup
    e = len(a)
    identity = tuple(range(e))
    images = dict(zip(ACTIVE, (a, b, c, d)))
    yy = []
    for i in range(24):
        q = identity
        for sym in edges[i+1]:
            voltage = images.get(abs(sym), identity)
            q = compose(voltage if sym > 0 else inverse(voltage), q)
        yy.extend(e*y[i]+j for j in q)
    xx = tuple(e*x[i]+j for i in range(24) for j in range(e))
    native = original_group(xx, yy)
    native.simplify()
    assert native.countGenerators() == 0


if __name__ == '__main__':
    examples = tiles()
    setup = parent_drill()
    for block in examples:
        check_assembly([block], setup)
    for count in (2, 3, 6):
        check_assembly([examples[(7*i+1) % 30] for i in range(count)], setup)
    print("30 mixed unit systems; assemblies through six independent crossing ranks on both banks.")
