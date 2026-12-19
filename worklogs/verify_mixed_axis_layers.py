"""Check mixed-axis prefix layers and decode after changing birth order."""

from itertools import product
from random import Random

from verify_arbitrary_guest_splice import (
    group,
    orbits,
    prefix,
    returns,
    splice,
    stars,
)
from verify_connected_site_recorder import build, choose
from verify_splice_mother import direct
from verify_uniform_eight_cycle import cycles, inv, mul, perm

FLAGS = tuple(product(range(2), repeat=3))


def array(state):
    a, x, y = state
    return a, mul(x, a), mul(a, y), mul(x, a, y)


def local(state, flags):
    a, x, y = state
    v, f, e = flags
    if v:
        return (
            mul(x if f else perm(len(a)), a, y if e else perm(len(a))),
            y,
            mul(y if e else perm(len(a)), inv(a), x, a, y if e else perm(len(a))),
        )
    return (
        mul(a, y if f else perm(len(a)), x if e else perm(len(a))),
        x,
        mul(x, y, x) if e else y,
    )


def global_names(state, flags):
    u, x, y = state
    v, f, e = flags
    t = x if e else perm(len(u))
    if v:
        z = mul(u, y, inv(u))
        return mul(z if f else perm(len(u)), u, t), z, x
    z = mul(t, y, t)
    return mul(u, t, z if f else perm(len(u))), x, z


def lift(p, sites, n):
    out = list(range(n))
    for i, j in enumerate(p):
        out[sites[i]] = sites[j]
    return tuple(out)


def complements(host, hs):
    a, x, y = host
    c = perm(len(hs), tuple(range(len(hs))))
    assert len(orbits(x, y)) == 1
    assert returns(mul(a, y), hs) == returns(mul(a, y, x), hs) == c
    pair = tuple(mul(c, inv(returns(t, hs))) for t in (a, mul(a, x)))
    assert len(orbits(*pair)) == 1
    return pair


def apply(state, flags, host, hs, js):
    # Actual insertion in local coordinates, independently checked against
    # the global four permutations and their first returns.
    old = local(state, flags)
    assert global_names(old, flags) == state
    pair = complements(host, hs)
    # The low-level splice routine appends its second set and sends
    # old to new first. Rotate its new list to implement W j_i = h_(i-1).
    out = global_names(splice(old, host, js, hs[-1:] + hs[:-1]), flags)
    n = len(state[0])
    h = global_names(host, flags)
    a, x, y = [direct(p, q) for p, q in zip(state, h)]
    w = list(range(len(a)))
    for i, s in enumerate(js):
        w[s] = n + hs[i - 1]
        w[n + hs[i]] = s
    v, f, e = flags
    moved = mul(w, x, inv(w)) if v else x
    assert out == (mul(w, a), moved, y)
    second = tuple(w) if v else mul(x, w, x)
    for j, (p, q) in enumerate(zip(array((a, x, y)), array(out))):
        assert q == mul(second if j % 2 else w, p)
    for j, (p, q) in enumerate(zip(array(state), array(out))):
        row, col = divmod(j, 2)
        active, side = (col, row) if v else (row, col)
        k = perm(n)
        if active == f:
            k = lift(pair[side ^ e], js, n)
            if not v and col:
                k = mul(state[1], k, state[1])
        assert prefix(k, p)
        assert returns(q, range(n)) == mul(inv(k), p)
    assert sum(map(cycles, array(out))) == len(a) + 4
    return out


def sample(state, flags, rng, r, base=None, avoid=()):
    a, x, _ = local(state, flags)
    # Keep only old sites outside the other step's full touched set.
    free = {i for i in a if i not in avoid and state[1][i] not in avoid}
    parts = [orbits(t) for t in (a, mul(a, x))]
    groups = [{i: s for s in p for i in s} for p in parts]
    if base is None:
        base = rng.choice(sorted(free))
    js = [base]
    for _ in range(r - 1):
        avail = free.intersection(j for g in groups for i in js for j in g[i]) - set(js)
        if not avail:
            break
        js.append(rng.choice(sorted(avail)))
    rng.shuffle(js)
    p, q = returns(a, js), returns(mul(a, x), js)
    k, l = choose(p, q)
    if rng.randrange(2):
        l, k = choose(q, p)
    c = mul(k, l)
    order = row(c, 0)
    return (
        flags,
        build(k, l),
        tuple(4 * c[i] for i in order),
        tuple(js[i] for i in order),
    )


def touch(state, js):
    return set(js).union(state[1][i] for i in js)


def rename(state, names):
    return tuple(mul(names, p, inv(names)) for p in state)


def squares(rng):
    # Exercise every ordered pair of coordinate choices. Reverse order
    # changes the site numbers of both insertions.
    start = stars(10)[0]
    n = len(start[0])
    for left, right in product(FLAGS, repeat=2):
        s = sample(start, left, rng, 3)
        tmp = apply(start, *s)
        avoid = touch(start, s[-1]).union(range(n, len(tmp[0])))
        for _ in range(80):
            t = sample(tmp, right, rng, 4, avoid=avoid)
            if len(t[-1]) == 4:
                break
        assert len(s[-1]) == 3 and len(t[-1]) == 4
        first = apply(tmp, *t)
        second = apply(apply(start, *t), *s)
        cut = n + len(s[1][0])
        names = (
            tuple(range(n)) + tuple(range(cut, len(first[0]))) + tuple(range(n, cut))
        )
        assert rename(second, names) == first
        assert group(first)


def row(p, i):
    seq = [i]
    while p[seq[-1]] != i:
        seq.append(p[seq[-1]])
    return seq


def emit(old, host, hs, js, root):
    a, x, _ = old
    turns = [a, mul(a, x)]
    out = []
    queue = [root]
    seen = [set(), set()]
    kpair = tuple(lift(k, js, len(a)) for k in complements(host, hs))
    for i in queue:
        for b, k in enumerate(kpair):
            if i in seen[b]:
                continue
            line = row(k, i)
            out.append(len(line))
            seen[b].update(line)
            for j in line[:0:-1]:
                c = row(turns[b], i)
                d = c.index(j)
                out.append(d if 2 * d <= len(c) else d - len(c))
                turns[b] = mul(perm(len(a), (i, j)), turns[b])
                if j not in queue:
                    queue.append(j)
    assert set(queue) == set(js)
    # Send only the contact subset on the host and one host seed.
    return tuple(sorted(hs)), hs[js.index(root)], tuple(out)


def recover(old, host, root, packet):
    subset, seed, words = packet
    a, x, _ = old
    walk = [a, mul(a, x)]
    queue = [root]
    kpair = [{}, {}]
    stream = iter(words)
    for i in queue:
        for b, k in enumerate(kpair):
            if i in k:
                continue
            seq = [i]
            for _ in range(next(stream) - 1):
                dist = next(stream)
                p = walk[b] if dist > 0 else inv(walk[b])
                j = i
                for _ in range(abs(dist)):
                    j = p[j]
                if j not in queue:
                    queue.append(j)
                walk[b] = mul(perm(len(a), (i, j)), walk[b])
                seq.append(j)
            line = seq[:1] + seq[:0:-1]
            k.update(zip(line, line[1:] + line[:1]))
    assert next(stream, None) is None
    c = returns(mul(host[0], host[2]), subset)
    hs = tuple(subset[i] for i in row(c, subset.index(seed)))
    pair = complements(host, hs)
    image = {0: root}
    for i in orbits(*pair)[0]:
        for p, k in zip(pair, kpair):
            assert image.setdefault(p[i], k[image[i]]) == k[image[i]]
    assert set(image.values()) == set(queue)
    return hs, tuple(image[i] for i in range(len(hs)))


def encode(start, history, stats):
    # Names in history are consecutive in the original chronology.
    state = start
    layers = []
    latest = {}
    for record in history:
        birth = tuple(range(len(state[0]), len(state[0]) + len(record[1][0])))
        touched = touch(state, record[-1]).union(birth)
        height = 1 + max(latest.get(i, -1) for i in touched)
        latest.update(dict.fromkeys(touched, height))
        if height == len(layers):
            layers.append([])
        layers[height].append((record, birth, touched))
        state = apply(state, *record)
    reference = state
    state = start
    names = list(range(len(start[0])))
    previous = set(names)
    code = []
    for layer in layers:
        order = sorted(previous, key=names.index)
        # Representatives are distinct. Prefer an X mate to exercise
        # the extra bit, even when another valid representative exists.
        steps = {}
        for item in layer:
            js = item[0][-1]
            available = previous & item[2]
            rep = min(available, key=lambda i: (i in js, names.index(i)))
            steps[rep] = item
        assert len(steps) == len(layer)
        bitmap = tuple(i in steps for i in order)
        previous = set()
        table = []
        for rep in order:
            if rep not in steps:
                continue
            (flags, host, hs, original), birth, support = steps[rep]
            js = tuple(names.index(i) for i in original)
            mate = rep not in original
            marker = names.index(rep)
            root = state[1][marker] if mate else marker
            assert root in js
            stats["mates"] += mate
            stats["born"] += rep >= len(start[0])
            packet = emit(local(state, flags), host, hs, js, root)
            table.append((mate, flags, host, packet))
            assert support == set(birth).union(names[i] for i in touch(state, js))
            assert previous.isdisjoint(support)
            previous.update(support)
            state = apply(state, flags, host, hs, js)
            names.extend(birth)
        code.append((bitmap, table))
    assert rename(state, tuple(names)) == reference
    assert sum(len(mask) for mask, _ in code) <= 3 * len(names)
    stats["reordered"] += names != list(range(len(names)))
    stats["layers"] += len(layers)
    return code, state


def decode(start, code):
    state = start
    previous = set(range(len(start[0])))
    for mask, table in code:
        assert len(mask) == len(previous)
        assert {state[1][i] for i in previous} == previous
        reps = [i for i, t in zip(sorted(previous), mask) if t]
        assert len(reps) == len(table)
        previous = set()
        for rep, (mate, flags, host, packet) in zip(reps, table):
            root = state[1][rep] if mate else rep
            hs, js = recover(local(state, flags), host, root, packet)
            support = touch(state, js)
            n = len(state[0])
            state = apply(state, flags, host, hs, js)
            support.update(range(n, len(state[0])))
            assert previous.isdisjoint(support)
            previous.update(support)
    return state


def main():
    rng = Random(626)
    squares(rng)
    stats = {"layers": 0, "reordered": 0, "mates": 0, "born": 0}
    # The first host has K=L=(01), outside the four-site tree formula.
    special = ((0, 2, 3, 4, 5, 1), (1, 0, 3, 2, 5, 4), (5, 2, 1, 4, 3, 0))
    assert group(special)
    assert complements(special, (0, 3)) == ((1, 0), (1, 0))
    for flags in FLAGS:
        start = stars(9)[0]
        sites = (16, 17) if flags[0] and flags[1] else (7, 8)
        history = [(flags, special, (0, 3), sites)]
        state = apply(start, *history[0])
        for i in range(14):
            last = len(state[0]) - 1
            # Some starts force a dependency on the previous birth.
            base = last if i % 4 == 0 else None
            step = sample(state, rng.choice(FLAGS), rng, rng.randrange(1, 6), base=base)
            history.append(step)
            state = apply(state, *step)
        code, want = encode(start, history, stats)
        assert decode(start, code) == want
    assert all(stats.values())
    print("64 orientation pairs and 120 layered insertions verified", stats)


if __name__ == "__main__":
    main()
