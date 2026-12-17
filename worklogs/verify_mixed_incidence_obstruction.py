"""Check the mixed-component and clean-triple restrictions for planar hypermaps."""

from collections import Counter
from itertools import permutations, product
from math import factorial
from random import Random


def cycles(p):
    seen = set()
    answer = 0
    for i in range(len(p)):
        if i not in seen:
            answer += 1
            while i not in seen:
                seen.add(i)
                i = p[i]
    return answer


def components(size, edges):
    parent = list(range(size))

    def root(i):
        while i != parent[i]:
            i = parent[i]
        return i

    for a, b in edges:
        a, b = root(a), root(b)
        parent[a] = b
    return tuple(root(i) for i in range(size))


def check(x):
    size = len(x)
    n = size // 3
    w_target = tuple(j // 3 for j in x)
    moving = tuple((i // 3, t) for i, t in enumerate(w_target))
    parts = components(n, moving)
    after_v_inverse = tuple(3*t + (j - 1) % 3 for t, j in zip(w_target, x))
    planar = n + cycles(x) + cycles(after_v_inverse) == size + 2 * len(set(parts))
    if not planar:
        return None

    split = components(2*n, ((s, n+t) for s, t in moving))
    multiplicity = Counter(zip(split[n:], split[:n]))
    overlaps = Counter(moving)
    for (left, right), shared in overlaps.items():
        if shared >= 2:
            # Left v port is glued to the right preimage of that same old triple,
            # while right w port is glued to the correspondingly named left one.
            assert split[n+left] == split[right]
    contacts = Counter(
        tuple(sorted((split[j], split[n+j])))
        for j in range(n) if split[j] != split[n+j]
    )
    assert all(k >= 2 for k in contacts.values())
    unmatched = n - sum(k >= 2 for k in overlaps.values())
    skew = sum(max(count-multiplicity[b,a], 0) for (a,b), count in multiplicity.items())
    assert skew <= unmatched
    doubled_everywhere = unmatched == 0
    if doubled_everywhere or max(Counter(split[:n]).values()) <= 2:
        assert all(multiplicity[a,b] == multiplicity[b,a] for a, b in multiplicity)
        sheet_component = [split[i//3] for i in range(size)]
        fibres = {}
        for i in range(size):
            key = sheet_component[x[i]], sheet_component[i]
            fibres.setdefault(key, []).append(x[i])
        z = list(range(size))
        for (a, b), sites in fibres.items():
            if a < b:
                for i, j in zip(sites, fibres[b, a], strict=True):
                    z[i], z[j] = j, i
        assert all(z[z[i]] == i for i in range(size))
        inv_x = {j: i for i, j in enumerate(x)}
        assert all(sheet_component[inv_x[z[i]]] == sheet_component[i] for i in range(size))

    image = {}
    for i in range(n):
        targets = set(w_target[3*i:3*i+3])
        if len(targets) == 1:
            image[i], = targets
    dirty = n - len(image)
    good = {i for i, j in image.items() if j in image}
    exceptional = len(image) - len(good)
    assert exceptional <= dirty
    assert all(image[image[i]] == i for i in good)
    bad_sheets = {j for j in range(size) if j // 3 not in good}
    assert {x[j] for j in bad_sheets} == bad_sheets
    for i in good:
        triple = range(3*i, 3*i+3)
        squared = tuple(x[x[j]] for j in triple)
        if image[i] != i:
            assert squared == tuple(triple)
        else:
            assert squared in (tuple(triple), tuple(3*i+(j+2)%3 for j in triple))
    return dirty, exceptional, len(contacts)


def pair_component_fibre():
    base = list(range(12))
    for i in (0, 6):
        base[i+2], base[i+3] = base[i+3], base[i+2]
    for signs in product((-1, 1), repeat=4):
        for dest in permutations(range(4)):
            for turns in product(range(3), repeat=4):
                yield tuple(3*dest[i//3]+(signs[i//3]*i+turns[i//3])%3 for i in base)


if __name__ == "__main__":
    rng = Random(2047)
    for size in (3, 6, 9, 12):
        if size <= 9:
            stock = permutations(range(size))
            count = factorial(size)
        else:
            count = 12000
            stock = (tuple(rng.sample(range(size), size)) for _ in range(count))
        results = Counter(answer for x in stock if (answer := check(x)) is not None)
        print(f"{size} sheets: {sum(results.values())}/{count} planar,", end=" ")
        print(f"{sum(n for (q, r, t), n in results.items() if r)} with exceptional clean triples,", end=" ")
        print(f"{sum(n for (q, r, t), n in results.items() if t)} with mixed contacts")
    paired = Counter(row for x in pair_component_fibre() if (row := check(x)) is not None)
    assert any(q == 4 and t for q, r, t in paired)
    print("Two six-sheet components, 16 full triplet conjugator fibres:", sorted(paired.items()))
