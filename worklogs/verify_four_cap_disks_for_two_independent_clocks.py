"""Register four jointly disjoint paths at every name of two independent clocks."""
from verify_half_turn_gates_in_ordered_chunks import half_turn_gates, chunk_clocks
from verify_two_matching_batches_on_paired_prisms import cap_batch
from cut_registered_corner_ribbon import disk_cycles
from verify_primitive_ribbon_fillings import freely_reduce, inverse_word
from itertools import permutations
from random import Random

def four_poles(first_clock, second_clock):
    """Build the two signed copies and the two gauge-zero registrations."""
    h = len(first_clock)
    if any(len(list(disk_cycles(c))) != 1 for c in (first_clock, second_clock)):
        raise ValueError("Both active clocks must be full cycles")
    B = chunk_clocks((tuple(range(h)), first_clock, second_clock))
    n = len(B)
    f, q, nm, p, upper, lower, rr = half_turn_gates(B, 3, True)
    Binv = {v: i for i, v in enumerate(B)}
    pinv = {v: i for i, v in enumerate(p)}

    def val(i):
        x, r = divmod(i, 3)
        return () if x == 0 or r == 0 else (2 * x + (r - 1),)

    def red(*seq):
        return freely_reduce((x for v in seq for x in v), int.__neg__)
    dx = [red(inverse_word(val(Binv[i])), val(i)) for i in range(n)]
    w = []
    for side, s, sign, role in nm:
        if role != 'e':
            w.append(())
            continue
        i, v = divmod(s, 2)
        ww = dx[i] if not v else inverse_word(dx[pinv[i]])
        w.append(ww if sign == 1 else inverse_word(ww))
    f, q, w, H = cap_batch(f, q, w, upper + lower)
    D = list(disk_cycles(f))
    own = {v: i for i, d in enumerate(D) for v in d}
    where = {s: (len(upper) + j, k) for j, r in enumerate(rr) for k, s in enumerate(r)}
    cap = {H[x][:3]: x for x in range(len(H)) if isinstance(H[x], tuple) and H[x][3] == 1}

    def at(raw, side, t):
        c, i = where[raw]
        return cap[c, 2 * i + t, side]

    def old(x):
        return nm[H[x]] if isinstance(H[x], int) else None

    def gauge(dart):
        a, t, side, inner = H[dart]
        raw = rr[a - len(upper)][0]
        i, v = divmod(raw, 2)
        return val(pinv[i] if v else Binv[i])

    def im(ds):
        return red(gauge(ds[0]), *(w[x] for x in ds), inverse_word(gauge(q[ds[-1]])))

    def wire(start, end, roles):
        """List the actual band paths with the given interior roles."""
        ways = [(start,)]
        for role in roles:
            ways = [(*walk, x) for walk in ways for x in D[own[q[walk[-1]]]]
                    if old(x) is not None and old(x)[-1] == role and x != q[walk[-1]]]
        return [(*walk, q[end]) for walk in ways if own[q[walk[-1]]] == own[q[end]]]
    paths = []
    tags = []
    for x in range(h):
        i = 3 * x + 2
        j = 3 * x
        s = 2 * i + 1
        t = 2 * j + 1
        g = red(val(3 * x + 1), inverse_word(val(3 * x + 2)))
        routes = [
            ('plus', at(s, 1, 0), at(2*i, 0, 1), 'c', g),
            ('minus', at(t, 0, 0), at(2*j+2, 1, 1), 'c', inverse_word(g)),
            ('A', at(s, 1, 1), at(2*j+2, 1, 0), 'rr', ()),
            ('P', at(t, 0, 1), at(2*i, 0, 0), 'rr', ()),
        ]
        for label, st, en, role, want in routes:
            ds = [d for d in wire(st, en, role) if im(d) == want]
            assert ds, (label, x)
            if label in ('plus', 'minus'):
                ds = [d for d in ds if old(d[1])[1] % 2 == (1 if label == 'plus' else 0)]
            path, = ds
            paths.append(path)
            tags.append((label, x))
    used = set()
    arc = {}
    for tag, ds in zip(tags, paths):
        for d in ds:
            assert d not in used and q[d] not in used
            used.add(d)
        for a, b in zip(ds, ds[1:]):
            x = q[a]
            arc[x] = b
            arc[b] = x
    for face in D:
        pos = {v: i for i, v in enumerate(face)}
        st = []
        for i, v in enumerate(face):
            if v not in arc:
                continue
            j = pos[arc[v]]
            if j > i:
                st.append(j)
            else:
                assert st and st.pop() == i
        assert not st
    return (f, q, w, H, dict(zip(tags, paths)))

def successor(order):
    out = [None] * len(order)
    for i, j in zip(order, order[1:] + order[:1]):
        out[i] = j
    return out
if __name__ == '__main__':
    for h in range(2, 6):
        for tail in permutations(range(1, h)):
            four_poles(successor(list(range(h))), successor([0, *tail]))
    rng = Random(743)
    for h in (7, 11):
        four_poles(successor(rng.sample(range(h), h)), successor(rng.sample(range(h), h)))
    print('Checked both independent clocks, all signed paths and both simultaneous rung families.')
