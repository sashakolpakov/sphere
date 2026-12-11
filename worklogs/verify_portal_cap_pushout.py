"""Check the two different cap maps on the literal orientation double."""

from itertools import permutations, product

from verify_paired_block_region_graphs import presentation_input
from verify_two_tree_sphere_registrations import presentation


def reversed_word(word):
    return [-x for x in reversed(word)]


def core_data(perm):
    h = len(perm)
    positive = (0, *range(2, 2 * h + 1, 2), *(2 * i - 1 for i in perm))
    green = (0, *(j for i in perm for j in (2 * i - 1, 2 * i)))
    r, g, old, repair = presentation_input(positive, green)
    size = len(r)
    parent = list(range(2 * size))

    def root(x):
        while x != parent[x]:
            x = parent[x]
        return x

    edges = []
    label = {}
    for row in (r, g):
        for x, y in enumerate(row):
            e = len(edges) + 1
            edges.append((x, y))
            for shore in (0, 1):
                a, b = root(2 * x + shore), root(2 * y + 1 - shore)
                if a == b:
                    label[e, shore] = 1 + len(label)
                else:
                    parent[a] = b

    def lift(word, shore):
        start = None
        end = None
        translated = []
        for signed in word:
            x, y = edges[abs(signed) - 1]
            pos = signed > 0
            tail, head = (x, y) if pos else (y, x)
            if start is None:
                start = (tail, shore)
            else:
                assert end == (tail, shore)
            letter = label.get((abs(signed), shore if pos else 1 - shore))
            if letter:
                translated.append(letter if pos else -letter)
            shore = 1 - shore
            end = (head, shore)
        assert start == end
        return translated

    old = [*old, *(repair((2 * i - 1, 2 * i), size) for i in range(1, h + 1))]
    relations = [lift(w, shore) for w in old for shore in (0, 1)]
    banks = [
        [lift(repair((0, j), 0), shore) for j in range(1, 2 * h + 1)]
        for shore in (0, 1)
    ]
    return len(label), relations, banks


def cap(kind, offset):
    x, y = offset + 1, offset + 2
    if kind == "trefoil":
        meridian = [x, -y]
        longitude = [x, x] + reversed_word(meridian) * 6
        return 2, [[x, x, -y, -y, -y]], longitude, meridian
    # The two slopes have intersection one on a solid torus at h=1.
    return 1, [], [x], [x] * kind


def s3_homomorphisms(group):
    """Count all homomorphisms to the symmetric group, including non-surjections."""
    identity = (0, 1, 2)
    elements = list(permutations(identity))
    words = []
    for i in range(group.countRelations()):
        relation = group.relation(i)
        words.append([(t.generator, t.exponent) for t in relation.terms()])
    total = 0
    for images in product(elements, repeat=group.countGenerators()):
        for word in words:
            result = identity
            for generator, exponent in word:
                p = images[generator]
                if exponent < 0:
                    p = tuple(p.index(j) for j in identity)
                for _ in range(abs(exponent)):
                    result = tuple(p[j] for j in result)
            if result != identity:
                break
        else:
            total += 1
    return total


def check(perm, kinds):
    generators, rels, banks = core_data(perm)
    for words, kind in zip(banks, kinds):
        n, extra, a, b = cap(kind, generators)
        generators += n
        rels.extend(extra)
        for i, core_word in enumerate(words):
            # At higher genus use homomorphisms supported on the first
            # peripheral subgroup to stress the two separate pushouts.
            target = a if i == 0 else b if i == 1 else []
            rels.append(core_word + reversed_word(target))
    filled = presentation(generators, rels)
    filled.simplify()
    orders = [k for k in kinds if k != "trefoil" and k != 1]
    assert filled.countGenerators() == len(orders)
    expected = {0: 6, 2: 4, 3: 3}
    count = 1
    for k in orders:
        count *= expected[k]
    assert s3_homomorphisms(filled) == count


if __name__ == "__main__":
    cap_pairs = [("trefoil", "trefoil"), (2, "trefoil"), ("trefoil", 3), (2, 3), (0, 0)]
    for h in range(1, 5):
        orders = list(permutations(range(1, h + 1)))
        for perm, kinds in product(orders, cap_pairs):
            check(perm, kinds)
        print(
            f"{len(orders) * len(cap_pairs)} two-cap presentations at genus {h} per boundary"
        )
