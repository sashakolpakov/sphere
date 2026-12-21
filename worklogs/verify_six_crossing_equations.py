"""Check transpose invariants, cycle equations, witnesses and unordered replay.

python3 -B worklogs/verify_six_crossing_equations.py
"""

from collections import Counter
from itertools import permutations
from random import Random

from verify_cubic_extension_cube import orbits
from verify_residue_complements import cycles, inv, mul

rng = Random(38291)
stats = Counter()


def rank(rows):
    base = {}
    for v in rows:
        while v:
            bit = v.bit_length()
            if bit not in base:
                base[bit] = v
                break
            v ^= base[bit]
    return len(base)


def cycle_ids(p):
    return {i: j for j, c in enumerate(cycles(p)) for i in c}


def internal(g, order):
    """Encode openings, closings and retention bits, and reconstruct inside arrows."""
    parts = cycle_ids(g)
    result = {}
    for F in cycles(order):
        first, last = {}, {}
        for x in F:
            first.setdefault(parts[x], x)
            last[parts[x]] = x
        stack = []
        next_name = {}
        for x in F:
            if x != first[parts[x]]:
                v, start = stack.pop()
                assert parts[v] == parts[x]
                next_name[v] = x
            else:
                start = x
            if x != last[parts[x]]:
                stack.append((x, start))
            else:
                next_name[x] = start
        assert not stack
        for x in F:
            if g[x] in F:
                result[x] = next_name[x]
                assert result[x] == g[x]
    return result


def decode(y, z, k, c, a):
    n = len(k)
    w = mul(c, a)
    target = cycles(w)
    ii = cycle_ids(w)
    h = len(target)
    sigma = tuple(rng.sample(range(n), n))
    back = inv(sigma)
    W = mul(back, w, sigma)
    C = mul(back, c, sigma)
    source = cycles(W)
    jj = cycle_ids(W)
    phases = [target[ii[sigma[t[0]]]].index(sigma[t[0]]) for t in source]
    cross = "sS"
    forward = "SCsy"
    inverse = "YScs"
    word = (forward * 2 + "Y" + inverse + "Z").replace("yY", "")
    assert word == "SCsySCsYScsZ"
    step = {
        "s": sigma,
        "S": back,
        "C": C,
        "c": inv(C),
        "y": y,
        "Y": inv(y),
        "Z": inv(z),
    }
    reverse = dict(zip("sSCcyYZz", "SscCYyzZ"))
    step["z"] = z
    assert reverse == {v: x for x, v in reverse.items()}

    bits = []
    paths = []
    for i in range(n):
        x = i
        seq = []
        for j, m in enumerate(word):
            if m in cross:
                u = x if m == "s" else back[x]
                seq.append((j, jj[u], u))
            x = step[m][x]
        assert x == i and len(seq) == 6
        assert [ii[sigma[u]] for _, _, u in seq] == [
            ii[i],
            ii[c[i]],
            ii[k[i]],
            ii[c[k[i]]],
            ii[c[z[i]]],
            ii[z[i]],
        ]
        bit = 0
        for _, r, _ in seq:
            bit ^= 1 << r
        bits.append(bit)
        paths.append(seq)
    assert rank(bits) == h - 1

    def witness(seq, r):
        hits = [(j, u) for j, t, u in seq if t == r]
        for (j, u), (l, v) in zip(hits, hits[1:] + hits[:1]):
            if word[j] != word[l]:
                continue
            run = (word * 2)[j + 1 : l if l > j else l + len(word)]
            if word[j] == "s":
                run = "".join(reverse[m] for m in run[::-1])
                u = v
            assert jj[u] == r
            stats["repeated target"] += len(hits) > 1
            return u, run
        raise AssertionError("target occurrences alternate")

    given = {rng.randrange(h)}
    known = set(given)
    tasks = {}
    while len(known) < h:
        options = []
        for bit, seq in zip(bits, paths):
            true = {r for _, r, _ in seq if bit >> r & 1}
            if true & known and true - known:
                options.append((true - known, seq))
        todo, seq = rng.choice(options)
        r = rng.choice(sorted(todo))
        given.update({t for _, t, _ in seq} - known - {r})
        known.update(t for _, t, _ in seq)
        tasks[r] = witness(seq, r)
    assert 5 * len(given) <= 4 * h + 1

    f, g = {}, {}

    def install(r, t):
        for j, x in enumerate(source[r]):
            v = target[t][(j + phases[r]) % len(target[t])]
            assert x not in f and v not in g
            f[x], g[v] = v, x

    for r in given:
        install(r, ii[sigma[source[r][0]]])
    step["s"], step["S"] = f, g
    waiting = rng.sample(list(tasks), len(tasks))
    while waiting:
        rest = []
        for r in waiting:
            x, run = tasks[r]
            for m in run:
                if m in cross and x not in step[m]:
                    rest.append(r)
                    stats["blocked"] += 1
                    break
                x = step[m][x]
            else:
                install(r, ii[x])
                stats["decoded"] += 1
        assert len(rest) < len(waiting)
        waiting = rest
    assert tuple(f[i] for i in range(n)) == sigma

    # Move the internal arrows to the other side before erasing the matching.
    for m in "Cc":
        step["~" + m] = internal(mul(sigma, step[m], back), w if m == "C" else inv(w))
    for m in "YyZz":
        step["~" + m] = internal(mul(back, step[m], sigma), W if m in "Yz" else inv(W))
    f.clear()
    g.clear()
    graph = [[] for _ in range(h)]
    for seq in paths:
        for first in range(6):
            at = lambda j: seq[j % 6]  # noqa: B023
            for u, v in ((1, 3), (1, 4), (2, 4)):
                if any(at(first + j)[1] != at(first + j + 1)[1] for j in (u, v)):
                    continue
                # Walk after the first remaining crossing, through the other one.
                j, root, x = at(first)
                todo = [word[j + 1]]
                for i in range(1, 6):
                    l, t, _ = at(first + i)
                    if i in (u, v):
                        todo.append("~" + word[l + 1])
                    elif i in (u + 1, v + 1):
                        todo.append(word[l + 1])
                    else:
                        mid = t
                        todo.extend([word[l], word[l + 1]])
                if root == mid:
                    continue
                if word[j] == "s":
                    todo = [
                        ("~" if len(m) == 2 else "") + reverse[m[-1]]
                        for m in reversed(todo)
                    ]
                graph[mid].append((root, x, todo))
    seeds = 0
    for j in range(h):
        if source[j][0] in f:
            continue
        install(j, ii[sigma[source[j][0]]])
        seeds += 1
        stack = [j]
        for q in stack:
            for root, x, todo in graph[q]:
                v = x
                for m in todo:
                    v = step[m][v]
                assert ii[v] == ii[sigma[x]]
                if x not in f:
                    install(root, ii[v])
                    stack.append(root)
                    stats["adjacent decoded"] += 1
                stats["adjacent reads"] += 1
    assert tuple(f[i] for i in range(n)) == sigma
    stats["connected"] += seeds == 1 and h > 1


def check(k, z):
    n = len(z)
    y = mul(k, k, inv(z), inv(k))
    w = mul(inv(y), z)
    if len(list(orbits(y, z))) != 1:
        return
    c, a = mul(inv(y), k), mul(inv(k), z)
    assert mul(c, a) == w and mul(k, z, inv(k)) == c
    assert mul(k, k, a, inv(k), inv(k)) == inv(y)
    m = [(1 << i) ^ (1 << k[i]) ^ (1 << z[i]) for i in range(n)]
    b = n - rank(m)
    components = list(orbits(c, a))
    assert len(components) <= 1 + b
    test = []
    for component in components:
        vector = [int(i in component) for i in range(n)]
        u = [vector[i] ^ vector[k[i]] for i in range(n)]
        residual = 0
        for j, v in enumerate(u):
            if v:
                residual ^= m[j]
        assert residual == 0
        test.append(sum(x << i for i, x in enumerate(u)))
    assert rank(test) == len(components) - 1
    stats["transpose"] += 1
    if b == 0 and sum(len(cycles(f)) for f in [y, z, w]) == n + 2:
        decode(y, z, k, c, a)
        stats["full rank"] += 1
        stats["general order"] += mul(y, y) != tuple(range(n))


if __name__ == "__main__":
    for n in range(2, 7):
        for z in permutations(range(n)):
            # One standard representative per cycle shape.
            cs = cycles(z)
            if list(map(len, cs)) != sorted(map(len, cs)) or any(
                tuple(range(c[0], c[0] + len(c))) != c for c in cs
            ):
                continue
            for k in permutations(range(n)):
                check(k, z)
    print(dict(stats))
    assert stats["repeated target"] and stats["blocked"] and stats["general order"]
