"""Compare the extra quaternion candidate words with both clock face families."""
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


def two_clock_test(triples):
    n = 3 * len(triples)
    g = [0]*n
    z = [()] * n
    for t, (i, j, k) in enumerate(triples):
        g[i], g[j], g[k] = j, k, i
        z[j], z[k] = (2*t+1,), (2*t+2,)
    gi = inverse(g)
    a = [invert(z[gi[j]])+z[j] for j in range(n)]
    m = 2*n
    tau = [2*g[j//2] if j%2 == 0 else 2*gi[j//2]+1 for j in range(m)]
    xx = [a[i//2] if i%2 == 0 else invert(a[g[i//2]]) for i in range(m)]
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
    s = [(i+1)%n for i in range(n)]
    def rows(perm):
        return {cyclic_key(x for i in c for x in a[i]) for c in cycles(perm)} - {()}

    left = rows(compose(g, s))
    right = rows(compose(g, inverse(s)))
    assert trace([inverse(x), inverse(x), q]) == left | right
    assert trace([inverse(x), p, x, q, p]) == left


if __name__ == "__main__":
    rng = Random(3401)
    for k in range(1, 13):
        for _ in range(10):
            perm = list(range(3*k))
            rng.shuffle(perm)
            two_clock_test([tuple(perm[i:i+3]) for i in range(0, 3*k, 3)])
    print("120 schedules through 288 darts: both extra native word families agree after free reduction.")
