"""Direct modular schedule, return and free group verification."""

from random import Random

rng = Random(130)


def compose(p, q):
    return [p[i] for i in q]


def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        cyc = []
        while i not in seen:
            seen.add(i)
            cyc.append(i)
            i = p[i]
        yield cyc


def perm(n):
    return rng.sample(range(n), n)


def constants(k):
    primes = (5, 7, 11, 13, 17, 19, 23, 29, 31)[:k]
    p = 1
    for q in primes:
        p *= q
    h = p * (8 ** (k + 1) + 1)
    j = [q * pow(2 * 8**l, -1, h) % h for l, q in enumerate(primes, 1)]
    t = [(2 - 2 * a + h) % (2 * h) for a in j]
    assert len(set(t)) == k and min(t) >= 3
    return primes, p, h, j, t


def contacts(orders):
    # Ports are +alpha, +beta, -alpha, -beta.
    primes, p, h, js, _ts = constants(len(orders))
    rem = [0] * 4
    m = [0] * 4
    for q, order in zip(primes, orders):
        b = 0
        for r, cyc in enumerate(cycles(order)):
            for a in cyc:
                g = p // q
                rem[a] += r * g * pow(g, -1, q)
                m[a] = 8 * m[a] + ((b - 4 * (a // 2)) % 8)
                b += 1
    out = []
    for r, y in zip(rem, m):
        t = 8 ** (len(orders) + 1)
        c = r % p
        a = c - p * ((t * c - h * y) // (p * t))
        assert 0 <= a < h and t * a // h == y
        out.append(a)
    for l, (q, j, order) in enumerate(zip(primes, js, orders), 1):
        z = [(2 * 8**l * a + (i // 2) * h) % (2 * h) for i, a in enumerate(out)]
        for i in range(4):
            group = [b for b in range(4) if (out[i] - out[b]) % q == 0]
            dest = min(group, key=lambda b: (z[b] - z[i] - 1) % (2 * h))
            delta = 1 + ((z[dest] - z[i] - 1) % (2 * h))
            assert delta % q == 0 and dest == order[i]
            assert i // 2 ^ ((delta // q) % 2) == dest // 2
            assert (out[i] + j * (delta // q)) % h == out[dest]
    return out


def cyclic(word):
    a = []
    for x in word:
        if a and a[-1] == -x:
            a.pop()
        else:
            a.append(x)
    while a and a[0] == -a[-1]:
        a = a[1:-1]
    return min((a[i:] + a[:i] for i in range(len(a))), default=[])


def direct(b, l):
    visits = perm(2 * b)
    sig = dict(zip(visits, visits[1:] + visits[:1]))
    siginv = {i: j for j, i in sig.items()}
    rots = [[perm(4) for _ in range(l)] for _ in range(b)]
    orders = [[compose(r, [1, 0, 3, 2]) for r in rs] for rs in rots]
    _, _, h, _js, ts = constants(l)
    xs = [v for order in orders for v in contacts(order)]
    slots = [i // 2 * h + a for i, a in enumerate(xs)]
    inv_slots = {a: i for i, a in enumerate(slots)}
    U = list(range(2 * b * h))
    for i in range(2 * b):
        U[slots[2 * i]] = slots[2 * sig[i]]
        U[slots[2 * i + 1]] = slots[2 * siginv[i] + 1]
    H = [i // h * h + (i + 1) % h for i in range(len(U))]
    V = compose(H, U)
    assert len(list(cycles(V))) == 2 * b
    for a, t in enumerate(ts):
        A = [((q // h) ^ 1) * h + (q - t * ((h + 1) // 2)) % h for q in V]
        seen = set()
        for cycle in cycles(A):
            inputs = [inv_slots[i] for i in cycle if i in inv_slots]
            word = []
            for i in cycle:
                # Read E^{-1} on this layer, expressed via g.
                y = i // h
                word.extend([1 + (y ^ 1), -1 - y])
            target = []
            for i, j in zip(inputs, inputs[1:] + inputs[:1]):
                u = i // 2
                seen.add(i)
                v = sig[u] if i % 2 == 0 else siginv[u]
                dart = 2 * v + 1 - i % 2
                assert j == dart // 4 * 4 + rots[dart // 4][a][dart % 4]
                target.extend([-u - 1, 1 + v])
            assert cyclic(word) == cyclic(target)
        assert len(seen) == 4 * b


def main():
    for count in range(1, 10):
        for _ in range(100):
            contacts([perm(4) for _ in range(count)])
    for _ in range(30):
        direct(rng.randint(1, 10), 1)
    direct(3, 2)
    print("900 modular schedules and 31 direct free-word tests passed.")


if __name__ == "__main__":
    main()
