"""Check both coefficient changes and the free-word reduction on five residues."""

from random import Random

from verify_quartic_binary_blocks import compose
from verify_quartic_rail_equation import inv, matching
from verify_schreier_fibre_forests import ct


def reduce_word(*words):
    out = []
    for word in words:
        for a in word:
            if out and out[-1] == -a:
                out.pop()
            else:
                out.append(a)
    return tuple(out)


def nc(p):
    return ct(p) + ct([(j + 1) % len(p) for j in p]) == len(p) + 1


def exposed_pair(p, b):
    covered = matching(b)
    end = 2 * p[0] + 1
    start = covered[end]
    return start < end and not any(
        i < start < end < j for i, j in enumerate(covered)
    )


def check(v, h, switch, pins=None, certificate=False):
    n = len(v)
    idn = list(range(n))
    ih = inv(h)
    f = list(compose(ih, v))
    it = compose(f, f)
    shift = [(j + 1) % n for j in idn]
    assert compose(it, shift) == tuple(idn)
    transports = {1: list(v), 2: list(h), 3: list(h)}
    transports.update({-i: inv(g) for i, g in list(transports.items())})

    def walk(i, word):
        labels = []
        for a in word:
            j = transports[a][i]
            labels.append((n * (abs(a) - 1) + (i if a > 0 else j) + 1) * (1 if a > 0 else -1))
            i = j
        return i, reduce_word(labels)

    names = [(1, -2), (1, 2), (-2, -1, 2), (-2, 1, 2, 2), (-1,)]
    if pins is not None:
        names[2] = (-2, -1, 3)
        names[3] = (-3, 1, 2, 2)
    original = [walk(j, w) for j in idn for w in names]
    p = [5 * dest + (i + 1) % 5 for i, (dest, _) in enumerate(original)]
    g = len(p)
    R = [(i + 1) % g for i in range(g)]
    a0 = [5 * j + r for j in idn for r in (0, 4, 2, 3, 1)]
    b0 = [5 * j + r for j in idn for r in (0, 1, 4, 3, 2)]
    F = compose(p, R, p)
    u = [5 * switch[j] + r if r == 1 else 5 * j + r for j in idn for r in range(5)]
    for i in pins or ():
        j = 5 * h[i]
        u[j+2], u[j+3] = j+3, j+2
    a = compose(a0, u)
    b = compose(F, u, inv(F), b0)
    assert b == compose(p, R, p, inv(a), p, p)
    assert ct(compose(R, p, p)) == 1
    assert nc(a) == nc(switch)
    if pins is not None:
        target = list(range(3 * n))
        for i in idn:
            image = F[u[inv(F)[5*i+4]]] // 5
            target[3*i+2] = 3*image+2
        for i in pins:
            j = shift[ih[i]]
            target[3*i+1], target[3*j] = 3*j, 3*i+1
        assert nc(b) == nc(target)
        if certificate:
            assert nc(a) and nc(b) and exposed_pair(p, b)
            replay_native_certificate(p, R, a)
        return two_port_words(p, R, a, original, v, h, f, switch, pins, walk)
    assert nc(b) == nc(compose(v, switch, v))
    # V is the actual switch on the target coefficient. Its target fibre
    # permutation differs from v U v by rotation in the f order.
    vs = [F[u[inv(F)[5 * j + 4]]] // 5 for j in idn]
    seam_copy = f[0]
    exposed = all((j < seam_copy) == (vs[j] < seam_copy) for j in idn)
    assert exposed == exposed_pair(p, b)

    linear = []
    k = compose(inv(a), p, p)
    for i in range(g):
        seq = [i, p[i], k[i], R[p[k[i]]]]
        puncture = seq[-1] == 0
        labels = reduce_word(*(original[t][1] for t in (seq[:-1] if puncture else seq)))
        j, r = divmod(i, 5)
        if r in (0, 3, 4):
            assert not labels
        elif r == 2:
            end, left = walk(j, (2,))
            end = switch[end]
            assert labels == reduce_word(left, walk(end, (1, 1, 2, 2))[1])
        else:
            end, left = walk(j, (1, 2, 2))
            end = shift[end]
            assert end == inv(f)[j]
            assert labels == reduce_word(left, () if puncture else walk(end, (1, -2))[1])
        linear.append(labels)

    # Impose the h-triangle returns and the seam, substituting the h-only
    # arrow for V. Each surviving row is the stated two-letter word.
    def tri_reduce(word):
        # Label the three arrow paths of each h-cycle by independent formal
        # vertex potentials. Fixed sites are set to 1 in this check.
        return reduce_word(*(
            (-(i + 1), h[i] + 1) if e > 0 else (-(h[i]+1), i+1)
            for e in word for i in [abs(e) - 1]
        ))

    for i, row in enumerate(linear):
        parts = []
        for letter in row:
            t = abs(letter) - 1
            arrow = (f[t] if t < n else t - n) + 1
            parts.append(arrow if letter > 0 else -arrow)
        if i % 5 != 2:
            assert not tri_reduce(parts)
        else:
            j = switch[h[i // 5]]
            pair = (ih[switch[j]] + 1, f[j] + 1)
            assert tri_reduce(parts) == tri_reduce(pair)
    return nc(a) and nc(b) and exposed


def two_port_words(p, R, a, original, v, h, f, switch, pins, walk):
    k = compose(inv(a), p, p)
    ih, ip = inv(h), inv(f)
    n = len(h)
    for site in range(len(p)):
        seq = [site, p[site], k[site], R[p[k[site]]]]
        puncture = seq[-1] == 0
        actual = reduce_word(*(original[t][1] for t in (seq[:-1] if puncture else seq)))
        j, r = divmod(site, 5)
        if r in (3, 4):
            assert not actual
            continue
        if r == 2:
            end, left = walk(j, (2,))
            right = walk(switch[end], (1, 2, -3, 1, 2, 2))[1]
            assert actual == reduce_word(left, right)
            continue
        if r == 0:
            end, prefix = walk(j, (1, -2, 1, 2))
            i = ih[end]
            assert j == v[h[v[i]]]
        else:
            i = j
            prefix = walk(i, (3,))[1]
        boundary = (r == 1) != (i in pins)
        if boundary:
            _, pre = walk(h[i], (-3, 1, 2, 2))
            post = () if ip[i] == 0 else walk(ip[i], (1, -2))[1]
            tail = reduce_word(pre, post)
            assert puncture == (ip[i] == 0)
        else:
            assert not puncture
            tail = walk(h[i], (-2, -1, 3, -1))[1]
        assert actual == reduce_word(prefix, tail)

        # In the pinned quotient, h-arrows are vertex potential differences
        # around each numerical triple. Both V and Q are replaced the
        # same way as in the proof. Each selected row reduces to a pin or
        # an inverse conjugate of that pin.
        def project(word):
            out = []
            for a in word:
                role, base = divmod(abs(a)-1,n)
                start = f[base] if role == 0 else base
                arrow = (-(start+1), h[start]+1)
                out.append(arrow if a > 0 else tuple(-x for x in reversed(arrow)))
            return reduce_word(*out)

        reduced = project(actual)
        if i not in pins:
            assert not reduced
        else:
            zj = walk(ih[i], (2,))[1]
            if r == 0:
                assert reduced == project(zj)
            else:
                assert reduced == project(tuple(-x for x in reversed(zj)))
    return True


def replay_native_certificate(p, successor, a):
    schedule = (
        (22, 14), (7, 18), (18, 9), (14, 41), (10, 45), (41, 3), (17, 5),
        (45, 20), (20, 10), (1, 1), (2, 2), (26, 39), (32, 4), (6, 6),
        (27, 24), (9, 8), (12, 12), (36, 29), (13, 13), (16, 16), (37, 34),
        (23, 23), (39, 28), (19, 36), (30, 15), (25, 30), (33, 25),
        (43, 44), (5, 17), (4, 21), (24, 43), (28, 38), (40, 27), (44, 40),
        (11, 42), (34, 26), (31, 7), (8, 31), (3, 33), (21, 35), (42, 32),
        (29, 37), (35, 19), (15, 22), (38, 11),
    )
    ia = inv(a)
    rows = {}
    for i, first in enumerate(p):
        middle = ia[p[first]]
        end = successor[p[middle]]
        w = (i, first, middle, end) if end else (i, first, middle)
        rows[i + 1] = tuple(j + 1 for j in w)
    assert len(set(x for _, x in schedule)) == len(rows) == 45
    for rid, x in schedule:
        row = rows.pop(rid)
        assert sum(abs(j) == x for j in row) == 1
        at = next(k for k, j in enumerate(row) if abs(j) == x)
        rhs = row[at+1:] + row[:at]
        other = tuple(-j for j in reversed(rhs))
        if row[at] > 0:
            rhs, other = other, rhs
        for i, w in rows.items():
            w = reduce_word(*(rhs if j == x else other if j == -x else (j,) for j in w))
            while len(w) > 1 and w[0] == -w[-1]:
                w = w[1:-1]
            rows[i] = w
    assert not rows


def cyclic_order(seed):
    orbit = [0]
    while seed[orbit[-1]] != 0:
        orbit.append(seed[orbit[-1]])
    return orbit


def odd_modular(n, rng):
    while True:
        labels = rng.sample(range(n), n)
        v = list(range(n))
        for a, b in zip(labels[1::2], labels[2::2]):
            v[a], v[b] = b, a
        labels = rng.sample(range(n), n)
        h = list(range(n))
        for a, b, c in zip(labels[::3], labels[1::3], labels[2::3]):
            h[a], h[b], h[c] = b, c, a
        f = compose(inv(h), v)
        order = cyclic_order(compose(inv(f), inv(f)))
        if len(order) == n:
            return [[order.index(z[i]) for i in order] for z in (v, h)]


if __name__ == "__main__":
    assert check(
        [2, 4, 0, 6, 1, 7, 3, 5, 8],
        [7, 3, 5, 8, 2, 4, 0, 6, 1],
        [0, 6, 4, 3, 2, 5, 1, 7, 8],
        {1, 3},
        certificate=True,
    )
    rng = Random(20261218)
    ncheck = admitted = 0
    for n in (9, 21, 33):
        for _ in range(6):
            v, h = odd_modular(n, rng)
            switches = [list(range(n))]
            for _ in range(16):
                u = list(range(n))
                sites = rng.sample(range(n), n)
                pairs = rng.randint(1, n // 2)
                for a, b in zip(sites[:2*pairs:2], sites[1:2*pairs:2]):
                    u[a], u[b] = b, a
                switches.append(u)
            for u in switches:
                admitted += check(v, h, u)
                ncheck += 1
                pins = frozenset(i for i in range(n) if rng.randrange(3) == 0)
                assert check(v, h, u, pins)
    print(ncheck, "single-port and", ncheck, "double-port switches checked,", admitted, "single-port cases admitted; 45 native eliminations verified.")
