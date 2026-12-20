"""Read signed track matchings with three independently renamed vertex sets."""

from collections import Counter
from random import Random

from verify_idempotent_registration_wires import full
from verify_paired_registration_wires import PORTS, paired
from verify_residue_complements import from_cycles, inv


def physical_track(mu, start):
    row = [start]
    i = mu[start]
    while i % 8 in (2, 3, 5, 6):
        at_y = i % 8 in (2, 3)
        row.append(i - i % 8 + (2 if at_y else 6))
        other = {2: 3, 3: 2, 5: 6, 6: 5}[i % 8]
        i = mu[i - i % 8 + other]
    return (*row, i)


def links(mu, active):
    def local(i):
        return i - i % 8 + {0: 1, 1: 0, 4: 2, 7: 6, 2: 4, 6: 7}[i % 8]

    out = {}
    for i in active:
        j = local(i)
        while j not in active:
            j = local(mu[j])
        out[i] = j
    assert len(out) == len(active) and all(
        i != j and out[j] == i for i, j in out.items()
    )
    return out


def circuits(link, cross, label):
    left = set(cross)
    result = []
    while left:
        u = v = min(left)
        row = []
        while True:
            left.remove(v)
            left.remove(cross[v])
            row.append(label[v])
            v = link[cross[v]]
            if u == v:
                break
        result.append(sorted(row))
    return sorted(result)


def recover(mu, matching):
    # Work only on the independently renamed graph and the active matching.
    yz = {}
    xnames = {}
    starts = []
    for a, b in matching:
        for i, j in zip(a[1:-1], b[1:-1], strict=True):
            assert {i % 8, j % 8} == {2, 6}
            yz[i], yz[j] = j, i
        starts.extend(((a[0], b[0]), (a[-1], b[-1])))
    while starts:
        x, y = starts.pop()
        if x % 8 > 1:
            x, y = y, x
        assert (x % 8, y % 8) in ((0, 7), (1, 4))
        xname = x // 8
        i = y - 1 if y % 8 == 7 else y - 2
        if i % 8 == 6:
            i = yz[i]
        names = (i // 8, yz[i] // 8)
        if xname in xnames:
            assert xnames[xname] == names
            continue
        xnames[xname] = names
        for j, k in [(8 * xname, 8 * names[1] + 7), (8 * xname + 1, 8 * names[0] + 4)]:
            if mu[j] % 8 in (0, 1, 4, 7):
                starts.append((mu[j], mu[k]))
    return xnames


def suppress(link, bypass):
    out = {}
    for u, i in link.items():
        if u not in bypass:
            while i in bypass:
                i = link[bypass[i]]
            out[u] = i
    return out


def saving(matching, markers, link, cross, label):
    bypass = {}
    forced = set()
    for (a, b), (t, z) in zip(matching, markers, strict=True):
        if link[a[t]] == a[z] or link[b[t]] == b[z]:
            for row in (a, b):
                bypass[row[t]] = row[z]
                bypass[row[z]] = row[t]
        else:
            assert link[a[t]] == b[z] or link[b[t]] == a[z]
            forced.add(label[a[0]])
            for i in a + b:
                bypass[i] = cross[i]
    reduced = suppress(link, bypass)
    newcross = {i: j for i, j in cross.items() if i not in bypass}
    for row, _ in matching:
        if label[row[0]] not in forced:
            assert sum(i in newcross for i in row) == len(row) - 2

    def parity(rows):
        cols = [
            tuple(x for x, k in Counter(c).items() if k % 2 and x not in forced)
            for c in rows
        ]
        return sorted(c for c in cols if c)

    assert parity(circuits(reduced, newcross, label)) == parity(
        circuits(link, cross, label)
    )


def check(wires, starts, rng, idempotent=False):
    n = len(starts)
    raw = from_cycles([x for a, b in wires for x in zip(a, b, strict=True)])
    lanes = [tuple(physical_track(raw, i) for i in pair) for pair in starts]
    assert sum(len(a) - 2 for a, _ in lanes) == n
    labels = {j: p for p, pair in enumerate(lanes) for row in pair for j in row}
    ordinary = [tuple(1 + labels[i * 8 + k] for k in (0, 1, 2)) for i in range(n)]
    rank = full(ordinary, n)
    # Components of the empty edges, and the rank defect if one is a cycle.
    components = [{i} for i in range(n)]
    empty = set()
    for p, (a, b) in enumerate(lanes):
        assert len(a) == len(b)
        if len(a) == 2:
            i, j = (v // 8 for v in a)
            if components[i] is components[j]:
                assert not rank
                return 0
            piece = components[i] | components[j]
            for r in piece:
                components[r] = piece
            empty.add(p)
    expected = []
    for i, c in enumerate(components):
        if min(c) == i:
            expected.append(
                sorted(
                    labels[8 * j + k]
                    for j in c
                    for k in (0, 1, 2)
                    if labels[8 * j + k] not in empty
                )
            )
            assert len(expected[-1]) == 2 + len(c)
    # Forget the association among the X,Y,Z copies before constructing links.
    x, y, z = (rng.sample(range(n), n) for _ in range(3))
    rename = tuple(
        8 * perm[i] + k
        for i in range(n)
        for k, perm in enumerate((x, x, y, y, y, z, z, z))
    )
    back = inv(rename)
    mu = tuple(rename[raw[i]] for i in back)
    matching = []
    markers = []
    for p, (a, b) in enumerate(lanes):
        if p in empty:
            continue
        if idempotent:
            hit = next(j for j in range(1, len(a) - 1) if a[j] // 8 == a[0] // 8)
            markers.append((0, hit))
        pair = []
        for row in (a, b):
            seen = physical_track(mu, rename[row[0]])
            assert seen == tuple(rename[i] for i in row)
            pair.append(seen)
        matching.append(tuple(pair))
    cross = {}
    for a, b in matching:
        for r, s in zip(a, b, strict=True):
            cross[r], cross[s] = s, r
    label = {j: labels[back[j]] for j in cross}
    link = links(mu, set(cross))
    got = circuits(link, cross, label)
    assert got == sorted(expected)
    assert full([tuple(j + 1 for j in row) for row in got], n - len(empty)) == rank
    assert recover(mu, matching) == {x[i]: (y[i], z[i]) for i in range(n)}
    if idempotent:
        saving(matching, markers, link, cross, label)
    return 1 + rank


def port(i, k):
    return tuple(8 * i + j for j in PORTS[k])


def arbitrary(n, rng):
    ends = [port(i, k) for i in range(n) for k in (0, 1)]
    rng.shuffle(ends)
    middle = [[] for _ in range(n)]
    for i in rng.sample(range(n), n):
        j = rng.randrange(2)
        middle[rng.randrange(n)].extend((port(i, 2 + j), port(i, 3 - j)))
    wires = []
    for i in range(n):
        seq = [ends[2 * i], *middle[i], ends[2 * i + 1]]
        for a, b in zip(seq[::2], seq[1::2], strict=True):
            wires.append((a, b[:: rng.choice((-1, 1))]))
    return check(wires, ends[::2], rng)


def lists(n, rng):
    q = rng.randint(1, n)
    roots = rng.sample(range(n), q)
    f = rng.sample(range(n), n)
    g = [j if j in roots else rng.choice(roots) for j in f]
    order = rng.sample(range(n), n)
    eps, delta = (rng.choices((-1, 1), k=n) for _ in range(2))
    wires = paired(f, g, order, eps, delta)
    return check(wires, [port(i, 0) for i in range(n)], rng, True)


def main():
    rng = Random(9014)
    for example in (arbitrary, lists):
        counts = Counter(example(n, rng) for n in range(1, 20) for _ in range(30))
        assert min(counts[i] for i in range(3)) > 0
    print(
        "Signed track circuits, independent vertex names and idempotent savings verified."
    )


if __name__ == "__main__":
    main()
