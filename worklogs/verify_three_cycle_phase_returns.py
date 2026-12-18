"""Compare both six-slot returns with the actual clock permutations."""

from verify_modular_corner_returns import cycles


def check(k, perm, phases):
    j = (k - 1) // 6
    assert k == 6*j + 1
    n, h = 41*k, 82*j + 14
    root = list(range(n))
    slots = set()
    for i, target in enumerate(perm):
        root[41*i+21], root[41*i+28] = 41*i+28, 41*i+21
        for s in range(3):
            a = 41*i+s
            b = 41*target+5+(s+phases[i]) % 3
            root[a], root[b] = b, 41*i+(s+1) % 3
            slots.update((a, b))
    complement = [i for i in range(n) if i not in slots and i % 41 not in (21, 28)]
    for t, i in enumerate(complement):
        root[i] = complement[(t+(len(complement)+1)//2) % len(complement)]

    back = [0]*n
    preimage = [0]*k
    for i, t in enumerate(root):
        back[t] = i
    for i, t in enumerate(perm):
        preimage[t] = i
    c = [(t-h) % n for t in root]
    a = [(t+2*h) % n for t in back]

    def site(i, s, right=False):
        return 41*(i % k) + 5*right + s

    def first(p, i):
        i = p[i]
        while i not in slots:
            i = p[i]
        return i

    for i in range(k):
        x, y = perm[i], preimage[i]
        for s in range(3):
            assert first(c, site(i, s)) == site(x-j, (s+phases[i]) % 3)
            t = (phases[y]-1-s) % 3
            assert first(c, site(i, s, True)) == site(y+(2*j if t == 2 else 0), t, True)
            w = (s+phases[i]-1) % 3
            outputs = (site(x-j, 1), site(x-j, 2), site(x, 0, True))
            assert first(a, site(i, s)) == outputs[w]
            w = (s-phases[y]) % 3
            outputs = (site(y+j, 0), site(y, 1, True), site(y, 2, True))
            assert first(a, site(i, s, True)) == outputs[w]
    assert sum(slots.isdisjoint(row) for row in cycles(c)) == 2*k
    assert all(not slots.isdisjoint(row) for row in cycles(a))


if __name__ == '__main__':
    for k in (1, 7, 13):
        tests = ([(-i) % k for i in range(k)], [(i+1) % k for i in range(k)])
        for perm in tests:
            for phases in ([2]*k, [i % 3 for i in range(k)], [(i*i+1) % 3 for i in range(k)]):
                check(k, perm, phases)
    print("Verified both induced returns with uniform and variable phases.")
