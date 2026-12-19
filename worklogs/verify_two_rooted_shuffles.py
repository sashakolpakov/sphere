"""Verify the four rooted side presentations by independent physical face traversal."""

from random import Random


def inverse(p):
    return {v: k for k, v in p.items()}


def compose(p, q):
    return {i: p[q[i]] for i in q}


def cyc(xs):
    return dict(zip(xs, xs[1:] + xs[:1]))


def orbit(p, i):
    order = [i]
    while (i := p[i]) != order[0]:
        order.append(i)
    return order


def roots(s, t, m, n, a, d):
    f, k = compose(s, m), compose(t, n)
    orders = [(orbit(s, a), orbit(t, t[d])), (orbit(f, a), orbit(k, k[d]))]
    if any(len(o) != len(s) for pair in orders for o in pair):
        return None
    adj = {i: set() for i in s}
    for u, v in orders:
        ix = {i: j for j, i in enumerate(v)}
        for j, i in enumerate(u):
            for l in u[j + 1 :]:
                if ix[i] > ix[l]:
                    adj[i].add(l)
                    adj[l].add(i)
    col = {}
    for i in s:
        if i in col:
            continue
        col[i] = 0
        stack = [i]
        while stack:
            j = stack.pop()
            for l in adj[j]:
                if l in col:
                    if col[l] == col[j]:
                        return None
                else:
                    col[l] = 1 - col[j]
                    stack.append(l)
    return col


def reduced(word):
    out = []
    for x in word:
        if not x:
            continue
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def check(s, t, m, n, a, d, col):
    f, k = compose(s, m), compose(t, n)
    delta = inverse(k)
    alpha_n = inverse(t)
    # Each right-hand endpoint follows its D dart, except d across the seam.
    sites = []
    for i in orbit(s, a):
        sites.extend((("L", i), ("A", i)))
    for i in orbit(delta, d):
        sites.extend((("R", i), ("D", delta[i])))
    # p refers to bridge L->R; zero labels are erased.
    p = {i: i + 1 if i != d else 0 for i in s}
    h = -p[a]
    A_step = {i: [p[i], -(0 if f[i] == a else p[f[i]])] for i in s}
    D_step = {i: [-p[i], p[a] if alpha_n[i] == d else p[alpha_n[i]]] for i in s}
    ix = {item: j for j, item in enumerate(sites)}
    for anchor in ("A", "D"):
        for c in (0, 1):
            active = [
                u
                for u in sites
                if u[0] == anchor or (u[0] in ("L", "R") and col[u[1]] == c)
            ]
            rot = cyc(active)
            mate = {}
            labels = {}
            for item in active:
                kind, i = item
                if kind == "L":
                    mate[item] = ("R", i)
                    labels[item] = [p[i]]
                elif kind == "R":
                    mate[item] = ("L", i)
                    labels[item] = [-p[i]]
                elif kind == "A":
                    mate[item] = ("A", m[i])
                    labels[item] = A_step[i]
                else:
                    mate[item] = ("D", n[i])
                    labels[item] = D_step[k[i]]
            unseen = set(active)
            while unseen:
                current = min(unseen)
                word = []
                while current in unseen:
                    unseen.remove(current)
                    w = mate[current]
                    z = rot[w]
                    word += labels[current]
                    if ix[z] <= ix[w]:
                        word.append(h)
                    current = z
                if reduced(word):
                    raise AssertionError(
                        (anchor, c, word, reduced(word), a, d, s, t, m, n, col)
                    )


def samples():
    r = Random(74471)
    count = 0
    unequal = 0
    for size in (4, 8, 12):
        s = cyc(list(range(size)))
        for _ in range(16):
            while True:
                order = r.sample(list(s), size)
                m = {}
                for i, j in zip(order[::2], order[1::2]):
                    m[i] = j
                    m[j] = i
                if len(orbit(compose(s, m), 0)) == size:
                    break
            for tweak in range(3):
                tau = {i: i for i in s}
                if tweak:
                    j = r.randrange(size)
                    l = s[j] if tweak == 1 else compose(s, m)[j]
                    tau[j], tau[l] = l, j
                t = compose(tau, compose(s, tau))
                n = compose(tau, compose(m, tau))
                for a in range(size):
                    for d in range(size):
                        col = roots(s, t, m, n, a, d)
                        if col is not None and len(set(col.values())) == 2:
                            check(s, t, m, n, a, d, col)
                            count += 1
                            unequal += t != s
                            break
                    else:
                        continue
                    break
    return count, unequal


if __name__ == "__main__":
    count, unequal = samples()
    print(
        f"All face substitutions reduce freely on {count} stocks ({unequal} with unequal numerical orders)."
    )
