"""Compare the four native families with two independent local states."""

from itertools import permutations

from verify_three_role_transporter_states import canonical, cycles, inverse, involution, mul, submatchings, transporters


def check(a, pi, b, c):
    p = len(a)
    one = list(range(p))
    s = mul(inverse(pi), mul(inverse(a), pi))
    r0 = inverse(b)
    r3 = mul(inverse(r0), a)
    r2 = mul(inverse(pi), mul(c, pi))
    r1 = mul(inverse(r2), s)
    red = [r0, r1, r2, r3]
    assert sum(p-len(cycles(u)) for u in red) == p-1
    R = [j*p+v for j, u in enumerate(red) for v in u]
    V = [((j+1) % 4)*p+v for j in range(4) for v in one]
    T = [((j-1) % 4)*p+v for j, u in enumerate((one, pi, one, inverse(pi))) for v in u]
    number = {v: i for i, cycle in enumerate(cycles(a), 1) for v in cycle}
    words = []
    for phi in [T, mul(T, V), mul(T, inverse(R)), mul(mul(T, V), inverse(R))]:
        family = set()
        for circuit in cycles(phi):
            w = []
            for x in circuit:
                j, v = divmod(x, p)
                if j not in (0, 2):
                    continue
                value = number[v] if j == 0 else -number[pi[v]]
                if w and w[-1] == -value:
                    w.pop()
                else:
                    w.append(value)
            if w:
                assert all(x > 0 for x in w) or all(x < 0 for x in w)
                family.add(canonical(w if w[0] > 0 else [-x for x in reversed(w)]))
        words.append(family)
    def projected(u):
        return {canonical([number[i] for i in cycle]) for cycle in cycles(u)}
    assert not words[0] and not words[2]
    assert words[1] == projected(pi)
    assert words[3] == projected(mul(pi, b)) | projected(mul(pi, c))


def main():
    n = 0
    for p in (3, 5, 7):
        a, s = involution(p, 0), involution(p, 1)
        states = list(submatchings(a))
        for pi in transporters(a, s):
            for b in states:
                for c in states:
                    check(a, pi, b, c)
                    n += 1
    # One 4-cycle hub and three leaves on each shore of a double star.
    a = [1, 2, 3, 0, 4, 5, 6]
    pi = [0, 4, 5, 6, 1, 2, 3]
    for order in permutations((4, 5, 6)):
        pi[1:4] = order
        states = []
        for perm in permutations(range(4)):
            b = list(perm)+[4, 5, 6]
            if (7-len(cycles(b))) + (7-len(cycles(mul(inverse(b), inverse(a))))) == 3:
                states.append(b)
        for b in states:
            for c in states:
                check(a, pi, b, c)
                n += 1
    print(f'{n} four-role registrations verified')


if __name__ == '__main__':
    main()
