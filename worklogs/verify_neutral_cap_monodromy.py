"""Trace the three boundary-word generators through native Schreier switches."""


def product(*words):
    reduced = []
    for word in words:
        for letter in word:
            if reduced and reduced[-1] == -letter:
                reduced.pop()
            else:
                reduced.append(letter)
    return tuple(reduced)


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def orbit(permutation, start):
    result = [start]
    site = permutation[start]
    while site != start:
        result.append(site)
        site = permutation[site]
    return result


# i, j, splitting rotation, and which arc between the cuts determines z.
LOOPS = (
    ((3, 4, "d", "-"), (1, 4, "x", "+"), (1, 3, "d", "-"), (1, 4, "x", "+")),
    ((3, 4, "d", "-"), (2, 4, "x", "+"), (3, 4, "d", "-"), (2, 3, "x", "+")),
    ((2, 5, "d", "-"), (4, 1, "d", "+"), (1, 7, "x", "+"),
     (4, 7, "d", "+"), (1, 7, "x", "+"), (2, 5, "x", "+")),
)


def trace(genus, vacancies, block, kind):
    size = 4 * genus + vacancies
    wires = [site ^ 2 if site < 4 * genus else site for site in range(size)]
    old_wires = wires.copy()
    weights = []
    for handle in range(genus):
        a, b = 2 * handle + 1, 2 * handle + 2
        weights.extend(((a,), (b,), (-a,), (-b,)))
    weights.extend([()] * vacancies)
    old_weights = weights.copy()
    first = 4 * block
    width = 8 if kind == 2 else 4
    for i, j, splitting, arc in LOOPS[kind]:
        i, j = first + i - 1, first + j - 1
        delta = [(target - 1) % size for target in wires]
        x_orbit, d_orbit = orbit(wires, i), orbit(delta, i)
        assert (j in x_orbit, j in d_orbit) == (splitting == "x", splitting == "d")
        cut = x_orbit if splitting == "x" else d_orbit
        position = cut.index(j)
        sites = cut[1:position + 1] if arc == "+" else cut[position + 1:] + [i]
        assert all(first <= s < first + width for s in sites)
        z = product(*(weights[s] for s in sites))
        if arc == "-":
            z = inverse(z)
        weights[i] = product(weights[i], z)
        weights[j] = product(weights[j], inverse(z))
        wires[i], wires[j] = wires[j], wires[i]

    assert wires == old_wires
    a, b = old_weights[first:first + 2]
    expected = old_weights.copy()
    if kind == 0:
        expected[first] = product(a, b)
    elif kind == 1:
        expected[first + 1] = product(a, b)
    else:
        c, d = old_weights[first + 4:first + 6]
        h = product(c, d, inverse(c), inverse(b), a, b)
        expected[first + 1] = product(b, inverse(h))
        expected[first + 4] = product(h, c)
    # The returned matching gives the inverse at each opposite dart. Only the
    # old positive darts are used as free generators at the closed interface.
    positive = [s for s in range(4 * genus) if s % 4 < 2]
    assert all(weights[s] == expected[s] for s in positive)
    assert all(weights[s] == () for s in range(4 * genus, size))


def check_doubled_access(original):
    # The old sites are odd and their canonical preceding spares are even.
    size = 2 * len(original)
    wires = list(range(size))
    for i, target in enumerate(original):
        wires[2 * i + 1] = 2 * target + 1
    seen = set()
    for old in range(len(original)):
        if old in seen:
            continue
        cycle = orbit(original, old)
        seen.update(cycle)
        if len(cycle) < 3:
            continue
        cycle = [2 * i + 1 for i in cycle]
        for step in range(len(cycle) - 2):
            pivot = cycle[-step]
            j = wires[pivot]
            k = wires[j]
            assert j % 2 == 1
            spare = j - 1
            assert wires[spare] == spare
            for i, target in ((pivot, spare), (spare, k)):
                delta = [(end - 1) % size for end in wires]
                assert (target in orbit(wires, i)) != (target in orbit(delta, i))
                wires[i], wires[target] = wires[target], wires[i]
            assert wires[j] == k and wires[k] == j
    assert all(wires[wires[i]] == i for i in range(size))
    assert any(wires[i] == i for i in range(0, size, 2))


if __name__ == "__main__":
    from itertools import permutations

    checks = 0
    for g in range(1, 9):
        for vacancies in (0, 1, 5):
            for kind in range(3):
                for block in range(g - int(kind == 2)):
                    trace(g, vacancies, block, kind)
                    checks += 1
    print(f"{checks} native switch traces verified.")
    doubling_checks = 0
    for n in range(1, 7):
        for original in permutations(range(n)):
            check_doubled_access(original)
            doubling_checks += 1
    check_doubled_access(tuple(range(1, 75)) + (0,))
    print(f"{doubling_checks} canonical doubled charts and one 75-cycle verified.")
