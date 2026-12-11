"""Trace the actual guard fragments, spoke endpoints and all exchange intersections."""

from itertools import permutations

from rectilinear_donor_cuff_graph import strip_variations
from verify_native_rectilinear_slit import neutral_slit


def after(cycle, label):
    i = cycle.index(label)
    return cycle[i + 1 :] + cycle[:i]


def native_data(p):
    n = len(p)
    sites = [*range(0, 3 * n, 3), *range(1, 3 * n, 3), *(3 * i + 2 for i in p)]
    boundary, matching, upper, lower, start, _ = neutral_slit(sites)
    words = strip_variations(sites)
    assert all(len(w) <= 4 for w in words[::3])
    size = len(boundary)
    successor = {j: (j + 1) % size for j in range(size)}
    rim = {}
    passage = {}
    spoke = {}
    for i, word in enumerate(words):
        if i % 3 == 0:
            continue
        top = [upper[i, abs(z)] for z in word]
        bottom = [lower[i, abs(z)] for z in word]
        for a, b in zip(top, bottom, strict=True):
            del successor[a], successor[b]
            passage[a], passage[b] = b, a
            if i % 3 == 1:
                spoke[a] = spoke[b] = i // 3
        successor[top[0]] = (bottom[0] + 1) % size
        successor[bottom[-1]] = (top[-1] + 1) % size
        if i % 3 == 1:
            rim[top[0]] = rim[bottom[-1]] = ("red", i // 3)

    owner = {}
    cycles = []
    for origin in successor:
        if origin in owner:
            continue
        j = origin
        cycle = []
        while j not in owner:
            owner[j] = len(cycles)
            cycle.append(j)
            j = successor[j]
        cycles.append(cycle)
    cuff = {owner[start[i + 1]]: 2 * i for i in range(n)}
    cuff.update({owner[start[2 * n + s + 1]]: 2 * i + 1 for s, i in enumerate(p)})
    intersections = set()
    for j, z in enumerate(boundary):
        if z >= 0 or j in passage:
            continue
        t = -z
        k = matching[j]
        hits = []
        while k in passage:
            hits.append(k)
            k = matching[passage[k]]
        if t < n and cuff[owner[j]] != cuff[owner[k]]:
            assert not hits
            assert (cuff[owner[j]], cuff[owner[k]]) == (2 * t - 2, 2 * t)
            label = ("bank", t)
        elif 2 * n <= t < 3 * n:
            row = t - 2 * n
            source = 2 * p[row - 1] + 1 if row else 2 * n - 2
            assert (cuff[owner[j]], cuff[owner[k]]) == (source, 2 * p[row] + 1)
            intersections.update((row, spoke[h]) for h in hits if h in spoke)
            label = ("green", row)
        else:
            continue
        rim[j] = rim[k] = label

    slots = {cuff[u]: [rim[j] for j in c if j in rim] for u, c in enumerate(cycles)}
    for i in range(1, n):
        edge = ("bank", i)
        slots[0] = after(slots[0], edge) + after(slots.pop(2 * i), edge)
    return slots, intersections


def verify(p):
    n = len(p)
    slots, observed = native_data(p)
    reds = [("red", i) for i in [n - 1, *range(n - 1)]]
    assert after(slots[0], ("green", 0)) == reds
    expected = set()
    for s, i in enumerate(p, 1):
        incident = [("green", s - 1)]
        if s < n:
            incident.insert(0, ("green", s))
        assert after(slots[2 * i + 1], ("red", i)) == incident
        sense = i == n - 1
        for t, x in enumerate(p[:s]):
            if sense != (x < i):
                expected.add((t, i))
            sense = x < i
    assert observed == expected


if __name__ == "__main__":
    count = 0
    for n in range(1, 8):
        for p in permutations(range(n)):
            verify(p)
            count += 1
    print(
        f"{count} native guard contractions, cuff rotations and exchange matrices checked"
    )
