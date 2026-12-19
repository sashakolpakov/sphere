"""Compare the rooted-tree test to the five-residue mother returns."""

from random import Random

from verify_paired_square_ports import D, Z, copies, rank
from verify_positive_tree_branch_extension import cycles, inverse, product, word_rows


def join(table, x, y):
    table[x], table[y] = y, x


def rooted_tree_matching(k, rng):
    # Local roles are b ports 0,3 (child region) and 2,4 (parent region).
    regions = [[] for _ in range(k + 1)]
    for i in range(k):
        parent = rng.randrange(i + 1)
        regions[parent].append((4 * i + 2, 4 * i + 3))
        regions[i + 1].append((4 * i, 4 * i + 1))
    matching = [None] * (4 * k)
    for region in regions:
        rng.shuffle(region)
        region = [pair if rng.randrange(2) else pair[::-1] for pair in region]
        for src, target in zip(region, region[1:] + region[:1], strict=True):
            join(matching, src[1], target[0])
    return matching


def components(*matchings):
    unseen = set(range(len(matchings[0])))
    result = []
    while unseen:
        start = min(unseen)
        unseen.remove(start)
        block = [start]
        for x in block:
            for p in matchings:
                y = p[x]
                if y in unseen:
                    unseen.remove(y)
                    block.append(y)
        result.append(block)
    return result


def star_test(first, second):
    local = [x ^ 1 for x in range(len(first))]
    first_circles = [row[0] for row in components(first, local)]
    second_circles = [row[0] for row in components(second, local)]
    faces = [row[0] for row in components(first, second)]
    for row in components(first, second, local):
        sites = set(row)
        nfirst = len(sites.intersection(first_circles))
        nsecond = len(sites.intersection(second_circles))
        nfaces = len(sites.intersection(faces))
        if nsecond != 1 or nfirst + nsecond + nfaces != len(row) // 2 + 2:
            return False
    return True


def native(first, second):
    k = len(first) // 4
    slots = 15 * k
    p = lambda role, i, site: 5 * (role * k + i) + site
    a_term = [(0, 2), (0, 4), (2, 0), (2, 3)]
    b_term = [0, 3, 2, 4]
    a = [p(role, i, slot) for i in range(k) for role, slot in a_term]
    b = [p(1, i, slot) for i in range(k) for slot in b_term]
    psi = list(range(slots))
    for i in range(k):
        join(psi, p(2, i, 4), p(0, i, 3))
        join(psi, p(0, i, 0), p(2, i, 2))
    for i in range(4 * k):
        psi[a[i]] = a[first[i]]
        psi[b[i]] = b[second[i]]

    d = []
    labels = []
    for i in range(3 * k):
        for r, q in enumerate((0, -1, -2, 1, 2)):
            j, word = i, []
            for _ in range(abs(q)):
                if q > 0:
                    word.append(j + 1)
                    j = (j + k) % (3 * k)
                else:
                    j = (j - k) % (3 * k)
                    word.append(-j - 1)
            d.append(5 * j + D[r])
            labels.append(tuple(word))
    incoming = [labels[i] for i in inverse(d)]
    c = product(product(d, inverse(copies(Z, 3 * k))), psi)
    native_rank = rank(word_rows(c, incoming)) - 2 * k
    predicted = star_test(first, second)
    assert (native_rank == k - 1) == predicted
    if predicted:
        for row in cycles(c):
            left = set(a).intersection(row)
            right = set(b).intersection(row)
            if left and right:
                x, y = min(left), min(right)
                switched = list(c)
                switched[x], switched[y] = switched[y], switched[x]
                assert rank(word_rows(switched, incoming)) == 3 * k
                break
        else:
            raise AssertionError("missing a mixed return")
    return predicted


def main():
    rng = Random(110375)
    total = successful = 0
    for k in range(1, 14):
        for _ in range(24):
            first = rooted_tree_matching(k, rng)
            second = list(first)
            for step in range(5):
                successful += native(first, second)
                total += 1
                if k == 1:
                    continue
                x = rng.randrange(4 * k)
                choices = [j for j in range(4 * k) if j not in (x, second[x])]
                y = rng.choice(choices)
                u, v = second[x], second[y]
                join(second, x, v)
                join(second, y, u)
    assert 0 < successful < total
    print(f"Verified {total} rooted-tree rank tests and {successful} seam pins.")


if __name__ == "__main__":
    main()
