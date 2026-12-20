"""Check neutral-letter registration, both rotations and based returns."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_five_directed_returns import plane
from verify_individual_cycle_thinning import rotations
from verify_single_group_walks import tables
from verify_uniform_eight_cycle import inv, mul, transitive


def matching(circle, rng):
    if not circle:
        return []
    i = rng.randrange(1, len(circle), 2)
    return (
        [(circle[0], circle[i])]
        + matching(circle[1:i], rng)
        + matching(circle[i + 1 :], rng)
    )


def build(a, b, extra, left, right):
    s = len(a)
    assert s >= 1 and len(b) == s
    I = range(s)
    n = sum(map(len, a))
    J = range(s, s + n)
    assert (
        sorted([x for l in a for x in l])
        == sorted([x for l in b for x in l])
        == list(J)
    )
    u = {j: i for i in I for j in a[i]}
    v = {j: i for i in I for j in b[i]}
    uses = []
    steps = []

    def word(letters):
        z = list(range(len(uses), len(uses) + len(letters)))
        uses.extend(letters)
        for h, x in enumerate(z):
            steps.append((x, z[h - 1], z[(h + 1) % len(z)]))
        return z

    c = [word([i, (i + 1) % s]) for i in I]
    w = {j: word([j, v[j], v[j], j, u[j], u[j]]) for j in J}
    d = len(uses)
    X = []
    for i, h in enumerate(extra):
        X.append(list(range(len(uses), len(uses) + h)))
        uses.extend([i] * h)
    order = []
    for i in I:
        order.append(
            [c[i - 1][1]]
            + X[i]
            + [w[j][h] for j in a[i] for h in [5, 4]]
            + [w[j][h] for j in b[i] for h in [1, 2]]
            + [c[i][0]]
        )
    for j in J:
        order.append([w[j][0]] + X[j] + [w[j][3]])
    t = rotations(order)
    p, q = [None] * len(t), [None] * len(t)
    for x, h, k in steps:
        p[x], q[x] = (h, k) if x % 2 == 0 else (k, h)
    for tab, pairs in [(p, left), (q, right)]:
        for l, r in pairs:
            tab[l + d], tab[r + d] = r + d, l + d
    p, q = tuple(p), tuple(q)
    assert mul(p, p) == mul(q, q) == tuple(range(len(t)))
    assert all(p[i] != i and q[i] != i for i in range(len(t)))
    assert transitive(t, p) and transitive(t, q)
    assert plane(inv(t), p) and plane(inv(t), q), (
        a,
        b,
        extra,
        plane(inv(t), p),
        plane(inv(t), q),
    )
    return t, p, q, c, w, X


def trial(rng, a, b, extra, test_group=False):
    d = 0
    bits = {}
    for k, u in enumerate(extra):
        bits[k] = list(range(d, d + u))
        d += u
    circles = [
        [z for i, g in enumerate(L) for h in [i] + g for z in bits[h]] for L in [a, b]
    ]
    left, right = [matching(c, rng) for c in circles]
    t, p, q, c, _w, X = build(a, b, extra, left, right)
    # Recover using only the block sizes and a single rooted occurrence.
    ren = list(range(len(t)))
    rng.shuffle(ren)
    t, p, q = (mul(ren, h, inv(ren)) for h in (t, p, q))

    def orbit(x):
        out = [x]
        while t[out[-1]] != x:
            out.append(t[out[-1]])
        return out

    labels = {}
    s = len(a)
    x = ren[c[0][0]]
    neutral = []
    for i in range(s):
        neutral.append(x)
        for e in orbit(x):
            labels[e] = i
        x = inv(t)[q[x]]
    assert x == ren[c[0][0]]
    rec_a = [[] for _ in a]
    rec_b = [[] for _ in b]
    slots = [[] for _ in extra]
    for i in range(s):
        h = orbit(q[neutral[i - 1]])[1:-1]
        k = len(h) - 2 * (len(a[i]) + len(b[i]))
        slots[i] = h[:k]
        for x in h[k : k + 2 * len(a[i])]:
            if p[x] not in labels:
                j = s + sum(map(len, rec_a))
                rec_a[i].append(j)
                row = orbit(p[x])
                for y in row:
                    labels[y] = j
                slots[j] = row[1:-1]
    for i in range(s):
        h = orbit(q[neutral[i - 1]])[1:-1]
        for x in h[len(h) - 2 * len(b[i]) :]:
            if labels[q[x]] >= s and labels[q[x]] not in rec_b[i]:
                rec_b[i].append(labels[q[x]])
    assert a == rec_a and b == rec_b, (a, b, rec_a, rec_b)
    flat = [x for l in slots for x in l]
    assert flat == [ren[y] for h in X for y in h]
    for g, pairs in [(p, left), (q, right)]:
        assert all(g[flat[l]] == flat[r] for l, r in pairs)
    if test_group:
        words = []
        unseen = set(flat)
        while unseen:
            x = next(iter(unseen))
            word = []
            while x in unseen:
                unseen.remove(x)
                if labels[x] >= s:
                    word.append(labels[x] - s + 1)
                x = q[x]
                unseen.remove(x)
                if labels[x] >= s:
                    word.append(-(labels[x] - s + 1))
                x = p[x]
            if word:
                words.append(word)
        # Add an empty relation for the all-neutral case.
        expect = invariants(len(extra) - s, words or [[]])
        assert invariants(3 * len(t), tables(t, p, q)[0]) == expect


def main():
    rng = Random(52729)
    for k in range(50):
        s = 1 + k % 9
        n = s if k % 2 == 0 else rng.randrange(2, 15)
        a = [[] for _ in range(s)]
        b = [[] for _ in range(s)]
        for j, i in enumerate(
            range(s) if k % 2 == 0 else sorted(rng.randrange(s) for _ in range(n))
        ):
            a[i].append(s + j)
        for j, l in enumerate(rng.sample(range(s, s + n), n)):
            b[j if k % 2 == 0 else rng.randrange(s)].append(l)
        count = [rng.randrange(6) for _ in range(n + s)]
        count[0] += sum(count) % 2
        trial(rng, a, b, count, k in [0, 2, 9, 11])
    print("Two rotations, anonymous recovery and the based returns verified.")


if __name__ == "__main__":
    main()
