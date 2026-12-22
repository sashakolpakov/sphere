from random import Random

from verify_commutator_no_tree import c, comm, conj, inv, match, mul, ncomp, xm


def check(H, C, J, A, B):
    d = len(C)
    k = d // 4
    K = mul(H, C)
    G = mul(C, H)
    assert mul(B, A) == J
    a = ncomp(K, A) - 1
    b = ncomp(H, B) - 1
    X = xm(K, A)
    Y = xm(H, B)
    L = (G, conj(C, X))
    U = (H, conj(H, Y))
    assert mul(comm(*U), comm(*L)) == mul(J, inv(C))
    slots = [[] for i in range(d)]
    records = []
    for t, (p, q) in enumerate([U, (C, J), L]):

        def role(i, h, t=t):
            return t, i, h

        for i in range(d):
            for h in (1, 2) if t == 1 else range(4):
                slots[i].append(role(i, h))
            j = q[i]
            if t == 1:
                if i < j:
                    records.append(
                        (role(i, 1), role(p[i], 2), role(j, 1), role(p[j], 2))
                    )
                if i == j:
                    records.append((role(i, 1), role(p[i], 2)))
            else:
                records.append((role(i, 1), role(p[i], 2), role(p[j], 3), role(j, 0)))
    lab = {r: i for i, r in enumerate(r for block in slots for r in block)}
    n = len(lab)
    assert n == 10 * d
    R = match(n, [[lab[i] for i in block] for block in slots])
    left, right = [0] * n, [0] * n
    for w in records:
        a1 = [lab[i] for i in w]
        for i, x in enumerate(a1):
            T = right if i % 2 else left
            y = a1[(i + 1) % len(a1)]
            T[x], T[y] = y, x
    assert ncomp(left, R) == 1
    assert c(mul(R, left)) == 2 + n // 2 - d
    assert c(mul(R, right)) == 4 * d + 2 + 2 * (a + b - k)
    f = mul(R, right)
    for i in range(d):
        assert f[lab[1, i, 1]] == lab[2, C[J[i]], 0]
    return a + b == k and ncomp(right, R) == 1


def ext(J, rng):
    d = len(J)
    v = [(i, j) for i, j in enumerate(J) if i < j]
    rng.shuffle(v)
    B = list(range(d))
    while v:
        x = v.pop()
        y = v.pop()
        if rng.randrange(2):
            y = y[::-1]
        for i, j in zip(x, y):
            B[i] = j
            B[j] = i
    B = tuple(B)
    return mul(B, J), B


def main():
    rng = Random(0)
    total = possible = 0
    for k in range(1, 11):
        for i in range(80):
            a = [-1]
            for j in range(2 * k):
                t = rng.randrange(len(a) + 1)
                a[t:t] = [j, j]
            d = len(a)
            C = tuple((i + 1) % d for i in range(d))
            J = match(d, [[i for i, w in enumerate(a) if w == j] for j in range(2 * k)])
            T = ext(J, rng)
            r = rng.randrange(d)
            H = tuple((r - i) % d for i in range(d))
            total += 1
            possible += int(check(H, C, J, *T))
    assert total and possible
    print("Checked", total, "signed middle layers, including", possible, "plane pairs")


if __name__ == "__main__":
    main()
