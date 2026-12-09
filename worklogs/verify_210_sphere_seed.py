"""Verify the two explicit lifts used in the 210-sheet sphere certificate.

No actions are enumerated. The full C7 group reduction is in the accompanying
mathematical note; this checks its input presentation and the subsequent lift.
Slots of the double cover are 2*i+s, and of its sevenfold cover are 7*j+r.
"""


def permutation(cycles, degree):
    p = list(range(degree))
    for cycle in cycles:
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            p[a] = b
    return tuple(p)


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    q = [0] * len(p)
    for a, b in enumerate(p):
        q[b] = a
    return tuple(q)


def power(p, exponent):
    q = tuple(range(len(p)))
    for _ in range(exponent):
        q = compose(p, q)
    return q


def cycles(p):
    seen, result = set(), []
    for a in range(len(p)):
        if a in seen:
            continue
        cycle, b = [], a
        while b not in seen:
            seen.add(b)
            cycle.append(b)
            b = p[b]
        result.append(cycle)
    return result


def orbits(generators, points):
    remaining, result = set(points), []
    while remaining:
        a = min(remaining)
        reached, todo = {a}, [a]
        while todo:
            b = todo.pop()
            for p in generators:
                c = p[b]
                if c not in reached:
                    reached.add(c)
                    todo.append(c)
        assert reached <= remaining
        remaining -= reached
        result.append(reached)
    return result


def word(permutations):
    result = tuple(range(len(permutations[0])))
    for p in permutations:
        result = compose(result, p)
    return result


def reduce_word(letters):
    result = []
    for a in letters:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    while len(result) > 1 and result[0] == -result[-1]:
        result = result[1:-1]
    return result


x15 = permutation([[0, 9], [1, 6], [2, 12], [3, 5], [8, 14], [11, 13]], 15)
y15 = permutation([[0, 1, 10], [2, 6, 4], [3, 7, 12], [5, 9, 11], [8, 13, 14]], 15)
x30 = tuple(2*x15[i] + (s ^ (i in (7, 10))) for i in range(15) for s in range(2))
y30 = tuple(2*y15[i] + s for i in range(15) for s in range(2))
w30 = word([x30, y30, x30, y30, x30, inverse(y30)])
assert len(orbits([x30, y30], range(30))) == 1
assert [len(c) for c in cycles(w30)] == [5]*6

# These five oriented x edges complement the lexicographic spanning tree of
# the graph obtained by contracting each y cycle and deleting x-fixed leaves.
free_edges = [(6, 10), (7, 11), (16, 28), (17, 29), (20, 21)]
letter = {}
for a, (i, j) in enumerate(free_edges, 1):
    assert x30[i] == j
    letter[i], letter[j] = a, -a
yc = cycles(y30)
vertex = {i: v for v, cycle in enumerate(yc) for i in cycle}
parent = list(range(len(yc)))


def root(a):
    while parent[a] != a:
        a = parent[a]
    return a


tree_edges = []
for i, j in enumerate(x30):
    if i >= j or i in letter:
        continue
    a, b = root(vertex[i]), root(vertex[j])
    assert a != b
    parent[a] = b
    tree_edges.append((i, j))
assert len(tree_edges) == len(yc)-1
rows = []
for cycle in cycles(w30):
    start = cycle[0]
    i, letters = start, []
    for _ in cycle:
        for p, is_x in [(inverse(y30), False), (x30, True), (y30, False),
                        (x30, True), (y30, False), (x30, True)]:
            if is_x and i in letter:
                letters.append(letter[i])
            i = p[i]
    assert i == start
    rows.append(reduce_word(letters))
assert rows == [[5,4,4,4,-2,1,1], [-5,3,3,3,-1,2,2],
                [-3,-3,-1,5], [-4,-4,-2,-5], [1,-3,5,-2], [2,-4,-5,-1]]

# The hand Tietze reduction gives a=e^4,b=e^3,c=e^2,d=e^5,e^7=1.
values = [4, 3, 2, 5, 1]
voltage = {}
for (i, j), a in zip(free_edges, values):
    voltage[i], voltage[j] = a, -a
assert all(sum((1 if a > 0 else -1)*values[abs(a)-1] for a in row) % 7 == 0
           for row in rows)
x = tuple(7*x30[i] + (r+voltage.get(i, 0)) % 7 for i in range(30) for r in range(7))
y = tuple(7*y30[i] + r for i in range(30) for r in range(7))
w = word([x, y, x, y, x, inverse(y)])
identity = tuple(range(210))
assert power(x, 2) == power(y, 3) == power(w, 5) == identity
assert len(orbits([x, y], range(210))) == 1

t = compose(y, x)
v = inverse(compose(x, t))
k_plus = word([t, y, inverse(t)])
k_minus = word([v, y, inverse(v)])
fixed = {i for i in range(210) if x[i] == i}
assert len(fixed) == 14
turns = []
for k in [k_plus, k_minus]:
    assert sorted(map(len, orbits([x, k], range(210)))) == [30]*7
    s = word([k, x, power(k, 2), x, k, x, power(k, 2), x, k])
    assert power(s, 2) == identity and compose(s, x) == compose(x, s)
    assert {s[i] for i in fixed} == fixed and all(s[i] != i for i in fixed)
    turns.append(s)
assert turns[0][7*8] == turns[1][7*8] == 7*9+4
assert all(compose(turns[1], turns[0])[i] == i for i in fixed)
components = orbits(turns, fixed)
assert sorted(map(len, components)) == [2]*7
print('Verified: full thirty-sheet presentation, sevenfold voltage lift,')
print('210-sheet relations and transitivity, local C2 stabilizers at both endpoints,')
print('and seven singular link components (longitude image zero).')

# Full one-component quotient: retain meridians f_0 and g_4.
orb_rows = [[5,4,4,4,-2,1,1], [-5,3,3,3,-1,2,2], [-3,-3,-1,5,7],
            [-4,-4,-2,-5,6], [6,1,-3,6,5,-2], [7,2,-4,7,-5,-1], [6,6], [7,7]]
char = [0,4,3,2,5,1,0,0]
ids = {(a,j): n+1 for n,(a,j) in enumerate(
       (a,j) for a in range(1,8) for j in range(7) if a != 5 or j == 6)}
rels = []
for start in range(7):
    for row in orb_rows:
        state, lifted = start, []
        for x in row:
            a = abs(x)
            nxt = (state + (char[a] if x > 0 else -char[a])) % 7
            edge = (a, state if x > 0 else nxt)
            if edge in ids:
                lifted.append(ids[edge] * (1 if x > 0 else -1))
            state = nxt
        assert state == start
        rels.append(reduce_word(lifted))
rels += [[ids[a,j]] for a in (6,7) for j in range(7) if (a,j) not in [(6,0),(7,4)]]
keep, eliminated = ids[6,0], []
inv_word = lambda row: [-x for x in reversed(row)]
# Each substitution below removes a generator occurring once in a relator.
while True:
    rels = [r for row in rels if (r := reduce_word(row))]
    choices = []
    for ri,row in enumerate(rels):
        for a in set(map(abs,row)):
            if a == keep or sum(abs(x)==a for x in row) != 1:
                continue
            occ = sum(sum(abs(x)==a for x in r) for r in rels)-1
            choices.append((occ*(len(row)-2),len(row),a,ri))
    if not choices:
        break
    _,_,a,ri = min(choices)
    row = rels.pop(ri)
    j = next(j for j,x in enumerate(row) if abs(x)==a)
    sub = inv_word(row[:j])+inv_word(row[j+1:]) if row[j]>0 else row[j+1:]+row[:j]
    assert all(abs(x)!=a for x in sub)
    eliminated.append(a)
    rels = [[z for x in row for z in (sub if x==a else inv_word(sub) if x==-a else [x])]
            for row in rels]
assert len(ids)==43 and len(set(eliminated))==42
assert rels and all(r in ([keep,keep],[-keep,-keep]) for r in rels)
print('Verified: one-component quotient is C2 by 42 elementary Tietze eliminations.')
