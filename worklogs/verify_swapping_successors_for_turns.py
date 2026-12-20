"""Moving independent turns, including changes to both registration permutations."""

from random import Random

from verify_fixed_noncrossing_mother import canonical, relations, step
from verify_fixed_noncrossing_mother import cycles as count
from verify_inserting_four_names import cycle
from verify_one_walk_free_group import mul
from verify_shift_four_plane_pairs import cycles, pairing


def register(p, s):
    return [
        [a for i in row for a in (-i, p[i])] for row in cycles({i: s[p[i]] for i in p})
    ]


def normalized(words, pins):
    result = []
    for word in words:
        w = mul([pins.get(abs(i), abs(i)) * (1 if i > 0 else -1) for i in word])
        while len(w) >= 2 and w[0] == -w[-1]:
            w = w[1:-1]
        if w:
            result.append(canonical(w))
    return sorted(result)


def turns(a, b):
    match = {}
    labels = {}
    link = {}
    for i in a:
        assert i in b
        step(match, i, -i)
        labels[i] = i
        labels[-i] = -i
        link[i] = b[i]
        link[-i] = -a[i]
    return relations(match, link, labels)


def select(order, occupied, rng):
    n = len(order)
    options = [(i, j) for i in range(n) for j in range(i + 2, n) if j - i < n - 1]
    rng.shuffle(options)
    chosen = []
    active = set()
    for i, j in options:
        if any(v in occupied for v in (order[i], order[i + 1], order[j - 1])):
            continue
        if {i, j - 1, j, i + 1} & active:
            continue
        if any((i < x < j) != (i < y < j) for x, y in chosen):
            continue
        chosen.append((i, j))
        active.update((i, i + 1, j - 1, j))
        if len(chosen) >= n // 6:
            break
    v = [i for k, i in enumerate(order) if all(k not in z for z in chosen)]
    u = pairing(len(v) // 2, rng, nc=True)
    m = {i: v[u[k]] for k, i in enumerate(v)}
    for i, j in chosen:
        step(m, order[i], order[j])
        occupied.update((order[i], order[i + 1], order[j - 1]))
    return m, [(order[i], order[j]) for i, j in chosen]


def check_rotation(p, s, links):
    t = {}
    slots = {}
    for i in p:
        seq = [0, 1, 2] + ([3] if i in links[0][1] else [])
        slots[i] = seq
        t.update(cycle([(i, k) for k in seq]))
    for h, (c, (first, second)) in enumerate(zip((p, s), links)):
        j = {}
        for i in p:
            step(j, (i, 2 - 2 * h), (c[i], 2 * h))
            j[i, 1] = (first[i], 1)
            if 3 in slots[i]:
                j[i, 3] = (second[i], 3)
        assert count(t) + count(j) + count({i: t[j[i]] for i in t}) == len(t) + 2


def case(n, rng):
    order = list(range(1, n + 1))
    lists = [order, rng.sample(order, n)]
    occ = set()
    inp = [select(c, occ, rng) for c in lists]
    p, s = map(cycle, lists)
    orig = [p.copy(), s.copy()]
    changed = [p.copy(), s.copy()]
    active = [(links.copy(), {}) for links, _ in inp]
    pins = {}
    e = 0
    for h, (old, moves) in enumerate(inp):
        c, z = changed[h], changed[1 - h]
        origc = orig[h]
        inv = {j: i for i, j in origc.items()}
        for i, j in moves:
            assert old[i] == j
            k = inv[j]
            a, b = n + 2 * e + 1, n + 2 * e + 2
            e += 1
            v = origc[i]
            origc[i], origc[k] = j, v
            c[i], c[a] = a, v
            c[k], c[b] = b, j
            z[v], z[a], z[b] = a, b, z[v]
            pins[a] = pins[b] = v
            x = active[h][0]
            del x[i], x[j]
            step(x, i, a)
            step(x, j, b)
            step(active[1 - h][0], a, b)
            for _, right in active:
                step(right, a, b)
    assert count(changed[0]) == count(changed[1]) == 1
    check_rotation(*changed, active)
    assert normalized(register(*changed), pins) == normalized(register(*orig), {})
    assert normalized(turns(inp[0][0], inp[1][0]), {}) == normalized(
        turns(active[0][0], active[1][0]), pins
    )
    for i, j in pins.items():
        if (i - n) % 2:
            assert [-i, j] in register(*changed) or [-j, i] in register(*changed)
    return e


def main():
    rng = Random(817)
    moved = sum(case(n, rng) for n in (6, 12, 24, 36) for _ in range(8))
    print(
        f"Verified {moved} moved turns on the two circles including both registration products."
    )


if __name__ == "__main__":
    main()
