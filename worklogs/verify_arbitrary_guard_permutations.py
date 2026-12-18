"""Check both incidence ranks by tracing the original native words."""

from verify_ribbon_obstruction_for_one_short_return import compose, inverse, native_betti, orbits


def cycles(p):
    return orbits(range(len(p)), p)


def on_cycles(n, *parts):
    p = list(range(n))
    for part in parts:
        for i, j in zip(part, part[1:] + part[:1]):
            p[i] = j
    return tuple(p)


def decompose(g, n):
    delta = list(range(n))
    gamma = list(range(n))
    eta = {}
    for cycle in cycles(g):
        guards = [i for i in cycle if i >= n]
        if not guards:
            for i in cycle:
                gamma[i] = g[i]
            continue
        for guard in guards:
            i = g[guard]
            if i < n:
                eta[guard-n] = i
                start = i
                while g[i] < n:
                    gamma[i] = g[i]
                    i = g[i]
                gamma[i] = start
                i = g[i]
            delta[guard-n] = i-n
    p = list(range(n))
    for i, j in eta.items():
        p[i] = j
    for i in eta.keys() - eta.values():
        j = i
        while j in eta:
            j = eta[j]
        p[j] = i
    return gamma, delta, p


def check(g, s, c):
    n = len(s)
    m = 2*n
    gamma, delta, p = decompose(g, n)
    phi = compose(s, compose(delta, compose(inverse(p), compose(gamma, c))))
    connected = len(orbits(range(n), s, gamma, delta, p, phi))
    assert connected == 1
    shat = tuple(s) + tuple(range(n, m))
    core = m + len(orbits(range(m), shat, g)) - len(cycles(shat)) - len(cycles(g))
    outer = 4*n + 1 - sum(len(cycles(v)) for v in (s, gamma, delta, p, phi))
    r = tuple(range(n, m)) + tuple(c)
    aa = tuple(g) + tuple(range(2*m, 3*m)) + tuple(range(m, 2*m))
    aa += tuple(3*m + i for i in shat)
    tt = tuple(range(m, 4*m)) + r
    assert len(orbits(range(4*m), aa, tt)) == 1
    assert native_betti(aa, tt) == core + outer
    assert outer or not core
    return core + outer


if __name__ == "__main__":
    n = 8
    s = on_cycles(n, [0, 6])
    gamma = on_cycles(n, [0, 1], [2, 3])
    delta = on_cycles(n, [4, 5])
    p = on_cycles(n, [4, 0], [5, 2])
    g = on_cycles(2*n, [n+4, 0, 1, n+5, 2, 3])
    phi = on_cycles(n, [3, 7])
    c = compose(inverse(compose(s, compose(delta, compose(inverse(p), gamma)))), phi)
    assert check(g, s, c) == 0
    for n in (5, 17):
        s = on_cycles(n, list(range(n)))
        g = on_cycles(2*n, [0, 1, n, n+1, 3, n+3], [2, n+2])
        c = on_cycles(n, [1, 3, 2, 4])
        assert check(g, s, c) > 0
    print("Five-colour incidence ranks agree with literal native ranks on mixed-run charts.")
