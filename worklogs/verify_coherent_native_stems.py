"""Compute the free cut group and its based words in the native 24-coset action."""

from collections import Counter
from itertools import product


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def reduced(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def cyclic_reduction(word):
    word = reduced(word)
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def host():
    sheets = [v for v in product(range(5), repeat=2) if v != (0, 0)]
    x = [sheets.index((-v % 5, u)) for u, v in sheets]
    t = [sheets.index((v, (v - u) % 5)) for u, v in sheets]
    return [x[i] for i in t], t


def cycles(p):
    remaining = set(range(len(p)))
    result = []
    while remaining:
        cycle = []
        i = min(remaining)
        while i in remaining:
            remaining.remove(i)
            cycle.append(i)
            i = p[i]
        result.append(cycle)
    return result


def relative_group(selected, keep_boundaries=False):
    a, t = host()
    orbits = cycles(a)
    owner = {i: j for j, cycle in enumerate(orbits) for i in cycle}
    marked = {j for j, cycle in enumerate(orbits) if cycle[0] in selected}
    new = {j: len(orbits) + pos for pos, j in enumerate(sorted(marked))}
    parent = list(range(len(orbits) + len(new)))

    def component(j):
        while j != parent[j]:
            j = parent[j]
        return j

    labels = []
    count = 0
    for i, target in enumerate(t):
        start = component(owner[i])
        end = component(new.get(owner[target], owner[target]))
        if start == end:
            count += 1
            labels.append((count,))
        else:
            parent[start] = end
            labels.append(())
    assert len({component(j) for j in range(len(parent))}) == 1

    incoming = [()] * len(a)
    outgoing = [()] * len(a)
    if keep_boundaries:
        for number, orbit_index in enumerate(sorted(marked)):
            end = orbits[orbit_index][-1]
            outgoing[end] = (count + 1 + 2 * number,)
            incoming[end] = (count + 2 + 2 * number,)

    relations = []
    paths = {}
    for i in range(len(t)):
        d = t.index(a[t[i]])
        p = a[d]
        assert t[p] == i
        word = reduced(labels[i] + incoming[t[i]] + inverse(labels[d]) + outgoing[d] + labels[p])
        if owner[i] in marked:
            paths[i] = word
        elif cyclic_reduction(word):
            relations.append(cyclic_reduction(word))

    generators = set(range(1, count + 1))
    while relations:
        for index, word in enumerate(relations):
            counts = Counter(map(abs, word))
            private = next((k for k, v in counts.items() if v == 1 and k in generators), None)
            if private is not None:
                break
        else:
            raise ValueError("no elementary elimination remains")

        pivot = next(j for j, letter in enumerate(word) if abs(letter) == private)
        substitution = word[pivot + 1:] + word[:pivot]
        if word[pivot] > 0:
            substitution = inverse(substitution)

        def replace(w):
            result = []
            for letter in w:
                if letter == private:
                    result.extend(substitution)
                elif letter == -private:
                    result.extend(inverse(substitution))
                else:
                    result.append(letter)
            return reduced(result)

        del relations[index]
        relations = list(filter(None, (cyclic_reduction(replace(w)) for w in relations)))
        paths = {i: replace(w) for i, w in paths.items()}
        generators.remove(private)
    return generators, [[paths[i] for i in cycle] for cycle in orbits if cycle[0] in selected]


def main():
    for first in range(4):
        generators, orbits = relative_group({first})
        assert not generators and orbits == [[()] * 5]

    generators, orbits = relative_group({0, 3})
    assert generators == {3, 7, 15}
    a, b, c = (3,), (-3, 7), (-7, 15)
    ab = reduced(a + b)
    assert orbits[0] == [(), c, b, a, ()]
    assert orbits[1] == [(), a, reduced(a + b + inverse(a)),
                         reduced(ab + c + inverse(ab)), ()]
    generators, orbits = relative_group({0, 3}, keep_boundaries=True)
    assert generators == {3, 7, 15}
    assert orbits[0][1:-1] == [c, b, a]
    assert orbits[1][1:-1] == [a, reduced(a + b + inverse(a)), reduced(ab + c + inverse(ab))]
    boundary = [orbits[0][-1], orbits[0][0], orbits[1][-1], orbits[1][0]]
    assert all(len(w) == 1 for w in boundary)
    assert [w[0] for w in boundary] == list(range(boundary[0][0], boundary[0][0] + 4))
    assert boundary[0][0] > max(generators)
    print("With both incoming and outgoing boundary clocks open the core is F7.")
    print("All four single stems have trivial core. The opposite pair gives F3 and ten based pointers.")


if __name__ == "__main__":
    main()
