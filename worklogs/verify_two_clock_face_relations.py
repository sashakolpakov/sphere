"""Compare the extra quaternion candidate words with both clock face families."""
from itertools import permutations
from random import Random

from verify_factorial_three_corner_registrations import compose, inverse, cycles


def invert(word):
    return tuple(-x for x in reversed(word))


def cyclic_key(word):
    stack = []
    for x in word:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    while len(stack) > 1 and stack[-1] == -stack[0]:
        stack = stack[1:-1]
    if not stack:
        return ()
    w = tuple(stack)
    return min(v[i:] + v[:i] for v in (w, invert(w)) for i in range(len(w)))


def binary_rank(words):
    pivots = {}
    for word in words:
        row = 0
        for letter in word:
            row ^= 1 << (abs(letter) - 1)
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    return len(pivots)


def two_clock_test(triples, flips):
    n = 3 * len(triples)
    g = [0]*n
    z = [()] * n
    for t, (i, j, k) in enumerate(triples):
        g[i], g[j], g[k] = j, k, i
        z[j], z[k] = (2*t+1,), (2*t+2,)
    gi = inverse(g)
    m = 2*n
    standard = [2*g[j//2] if j%2 == 0 else 2*gi[j//2]+1 for j in range(m)]
    swap = [j ^ flips[j//2] for j in range(m)]
    tau = compose(swap, compose(standard, swap))
    ti = inverse(tau)
    xx = [invert(z[ti[i]//2])+z[i//2] for i in range(m)]
    p, q, u = ([0]*(4*m) for _ in range(3))
    for i in range(m):
        f = i ^ 1
        t = tau[i]
        for j, k in ((i, m+i), (2*m+i, 3*m+f)):
            p[j], p[k] = k, j
        for j, k in ((i, 2*m+t), (m+i, 3*m+(t^1))):
            q[j], q[k] = k, j
        u[i], u[m+i], u[2*m+i], u[3*m+i] = (i+1)%m, 2*m+i, 3*m+i, m+i
    x = compose(p, inverse(u))
    def value(i):
        return () if i<m else xx[i%m]
    def trace(steps):
        weight = [[] for _ in p]
        full = list(range(len(p)))
        for step in steps:
            for root, old in enumerate(full):
                new = step[old]
                if step is q:
                    weight[root].extend(invert(value(old)) + value(new))
                full[root] = new
        return {cyclic_key(x for i in c for x in weight[i]) for c in cycles(full)} - {()}
    D = [(i+2)%m if i%2 == 0 else i for i in range(m)]
    def rows(perm):
        return {cyclic_key(x for i in c for x in xx[i]) for c in cycles(perm)} - {()}

    positive = compose(tau, D)
    negative = compose(tau, inverse(D))
    left = rows(positive)
    right = rows(negative)
    assert trace([inverse(x), inverse(x), q]) == left | right
    assert trace([inverse(x), p, x, q, p]) == left
    mixed = sum(len({flips[i] for i in t}) > 1 for t in triples)
    dim = 2*len(triples) - binary_rank(left | right)
    assert dim >= mixed
    if mixed == 0:
        s = [(i+1)%n for i in range(n)]
        even_rotation = [tau[2*i]//2 for i in range(n)]
        face_count = len(cycles(compose(even_rotation, s))) + len(cycles(compose(even_rotation, inverse(s))))
        assert dim == 2+2*len(triples)-face_count



def arbitrary_clock_test(gamma):
    n = len(gamma)
    s = [(i+1)%n for i in range(n)]
    families = [cycles(gamma), cycles(compose(gamma, s)), cycles(compose(gamma, inverse(s)))]
    rows = [tuple(i+1 for i in c) for family in families for c in family]
    group_rank = n-binary_rank(rows)

    # First n ends are incoming, next n are outgoing; s pairs the ends of an edge.
    rotate = [n+gamma[i] for i in range(n)] + list(gamma)
    match = [n+(i-1)%n for i in range(n)] + s
    vertices = cycles(rotate)
    component = [-1]*(2*n)
    count = 0
    for i in range(2*n):
        if component[i] != -1:
            continue
        todo = [i]
        component[i] = count
        while todo:
            j = todo.pop()
            for h in (rotate[j], match[j]):
                if component[h] == -1:
                    component[h] = count
                    todo.append(h)
        count += 1
    faces = cycles(compose(rotate, match))
    assert len(faces) == len(families[1]) + len(families[2])
    twice_genus = 2*count - len(vertices) + n - len(faces)
    split_count = sum(len(block)%2 == 0 for block in families[0])
    assert group_rank == twice_genus+split_count-count+1


if __name__ == "__main__":
    checked = 0
    for n in range(1, 8):
        for gamma in permutations(range(n)):
            arbitrary_clock_test(gamma)
            checked += 1
    print(f"{checked} permutations through seven sites satisfy the split-rotation rank formula.")
    rng = Random(3401)
    for k in range(1, 13):
        for _ in range(10):
            perm = list(range(3*k))
            rng.shuffle(perm)
            triples = [tuple(perm[i:i+3]) for i in range(0, 3*k, 3)]
            two_clock_test(triples, [0] * (3*k))
            two_clock_test(triples, [rng.randrange(2) for _ in range(3*k)])
    print("240 schedules through 288 darts: both return formulas, the mixed-block obstruction, and the homogeneous rank formula agree.")
