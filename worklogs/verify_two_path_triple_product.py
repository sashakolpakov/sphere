"""Check the two path turns, contour orders, interpretation and inverse."""

from random import Random

from verify_shift_four_plane_pairs import count, cycles, pairing
from verify_uniform_eight_cycle import inv, mul, perm, transitive


def orders(f):
    N = len(f) - 1
    (order,) = cycles(f)

    def leaf(j):
        return [N + j] if j else []

    return [k for i in order for k in leaf((i + 1) % (N + 1)) + [i]], [
        k for i in range(N, -1, -1) for k in [i] + leaf(f[i])
    ]


def model(f, extra):
    N = len(f) - 1
    n = 4 * N + sum(extra)
    l, r = list(range(n)), list(range(n))
    slots = [{} for _ in extra]
    for i in range(1, N + 1):
        a, p, c, b = [(i - 1) * 4 + j for j in range(4)]
        slots[N + i]["leaf"] = a
        slots[i - 1]["p"] = p
        slots[i]["c"] = c
        slots[inv(f)[i]]["b"] = b
        l[a], l[p], l[c], l[b] = p, a, b, c
        r[a], r[p], r[c], r[b] = b, c, p, a
    free = []
    j = 4 * N
    rotations = []
    for s, v in zip(slots, extra):
        free.append(list(range(j, j + v)))
        j += v
        rotations.append(
            [s[k] for k in ["c", "p", "leaf"] if k in s]
            + free[-1]
            + ([s["b"]] if "b" in s else [])
        )
    t = perm(n, *rotations)
    visit = []
    for a, o in zip([l, r], orders(f)):
        (tour,) = cycles(mul(t, a))
        expected = [u for i in o for u in free[i]]
        actual = [x for x in tour if x >= 4 * N]
        if actual:
            start = actual.index(expected[0])
            assert actual[start:] + actual[:start] == expected
        visit.append(expected)
    return t, l, r, free, visit


def recover(t, l, r, x, N):
    label = {i: k for k, d in enumerate(cycles(t)) for i in d}
    names = [label[x]]
    leaves = []
    src = []
    marked = set()
    for i in range(1, N + 1):
        leaves.append(label[l[x]])
        names.append(label[r[x]])
        src.append(label[l[r[x]]])
        assert r[l[x]] == l[r[x]]
        marked.update([x, l[x], r[x], l[r[x]]])
        x = t[r[x]]
    assert len(set(names + leaves)) == 2 * N + 1
    p = [names.index(a) for a in src]
    (last,) = set(range(N + 1)) - set(p)
    z = names + leaves
    extra = [[] for _ in z]
    for d in cycles(t):
        i = z.index(label[d[0]])
        # The extra slots are one interval after a known slot.
        anchor = next((j for j in d if j in marked and t[j] not in marked), None)
        if anchor is not None:
            j = t[anchor]
            while j not in marked:
                extra[i].append(j)
                j = t[j]
        assert set(extra[i]) == set(d) - marked
    return inv([last] + p), extra


def check(f, extra, rng):
    N = len(f) - 1
    t, l, r, free, visit = model(f, extra)
    for a, ordering in zip([l, r], visit):
        if ordering:
            m = pairing(len(ordering) // 2, rng, nc=True)
            for i, j in enumerate(m):
                a[ordering[i]] = ordering[j]
        assert transitive(t, a)
        assert count(t) + count(a) + count(mul(t, a)) == len(t) + 2
    shuffle = tuple(rng.sample(range(len(t)), len(t)))
    moves = [mul(shuffle, a, inv(shuffle)) for a in [t, l, r]]
    g, slots = recover(*moves, shuffle[1], N)
    assert g == f and slots == [[shuffle[j] for j in c] for c in free]


if __name__ == "__main__":
    rng = Random(630021)
    for N in range(1, 35):
        for _ in range(8):
            f = perm(N + 1, [0] + rng.sample(range(1, N + 1), N))
            extra = [rng.randrange(4) for _ in range(2 * N + 1)]
            extra[0] += sum(extra) % 2
            check(f, extra, rng)
    print("Verified both path contours, turn matchings and shuffled inverse.")
