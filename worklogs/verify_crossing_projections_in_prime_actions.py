"""Check the two planar banks and the sphere criterion over a fixed long polygon."""

import itertools
from functools import cache
from math import comb

from regina import engine as regina
from verify_complementary_matching_forests import inverse
from verify_complementary_matching_forests import product as compose
from verify_prime_block_symmetric_monodromy import insert_melon, two_colour_return


def matchings(items):
    if not items:
        yield ()
        return
    for j in range(1, len(items)):
        for tail in matchings(items[1:j] + items[j+1:]):
            yield ((items[0], items[j]),) + tail


def orbit_count(*perms):
    rest = set(range(len(perms[0])))
    count = 0
    while rest:
        queue = [rest.pop()]
        for i in queue:
            for perm in perms:
                j = perm[i]
                if j in rest:
                    rest.remove(j)
                    queue.append(j)
        count += 1
    return count


def crossing_rows(pairs):
    def cross(a, b, c, d):
        return a < c < b < d or c < a < d < b
    return [sum(1 << j for j, (c, d) in enumerate(pairs) if cross(a, b, c, d))
            for a, b in pairs]


def rank(rows):
    pivots = {}
    for word in rows:
        while word:
            i = word.bit_length()
            if i not in pivots:
                pivots[i] = word
                break
            word ^= pivots[i]
    return len(pivots)


def idempotent(rows):
    for i, row in enumerate(rows):
        square = sum(((row & other).bit_count() % 2) << j for j, other in enumerate(rows))
        if square != row:
            return False
    return True


def shore_table(beta, r, z):
    k = len(beta)
    identity = tuple(range(2*k))
    v = tuple((i+k) % (2*k) for i in identity)
    r_pair = tuple(k + j for j in r) + inverse(r)
    x = z + tuple(k + j for j in inverse(z))
    t = inverse(x)
    return r_pair, compose(t, v), identity, t


def normalized(rows):
    return [two_colour_return(rows, j, 3) for j in (3, 1, 2, 0)]


def check_native(rows, success):
    rows = normalized(rows)
    for b in rows[2:]:
        a = rows[1]
        assert (orbit_count(a) + orbit_count(b) + orbit_count(compose(inverse(a), b))
                == len(a) + 2*orbit_count(a, b))
    n = len(rows[0])
    tri = regina.Triangulation3()
    tets = tri.newTetrahedra(2*n)
    for c, perm in enumerate(rows):
        for i, j in enumerate(perm):
            tets[i].join(c, tets[n+j], regina.Perm4())
    tri.simplify()
    assert tri.isSphere() == success


@cache
def kernels(j):
    if j == 1:
        return 1
    return sum(kernel_tuple(j, arity) for arity in range(3, j+1, 2))


@cache
def kernel_tuple(j, arity):
    if arity == 1:
        return kernels(j)
    return sum(kernels(i)*kernel_tuple(j-i, arity-1) for i in range(1, j-arity+2))


@cache
def fillings(j):
    if j == 0:
        return 1
    return sum(kernels(h)*gaps(j-h, 2*h) for h in range(1, j+1, 2))


@cache
def gaps(j, slots):
    if slots == 1:
        return fillings(j)
    return sum(fillings(i)*gaps(j-i, slots-1) for i in range(j+1))


def kernel_order(ends, same_order):
    if len(ends) == 1:
        return True
    cuts = [0]
    for j in range(1, len(ends)):
        separated = max(ends[:j]) < min(ends[j:]) if same_order else min(ends[:j]) > max(ends[j:])
        if separated:
            cuts.append(j)
    cuts.append(len(ends))
    return (len(cuts) >= 4 and len(cuts) % 2 == 0
            and all(kernel_order(ends[i:j], not same_order) for i, j in itertools.pairwise(cuts)))


def belongs_to_fillings(pairs):
    if not pairs:
        return True
    rows = crossing_rows(pairs)
    group = {0}
    queue = [0]
    for i in queue:
        for j in range(len(rows)):
            if rows[i] >> j & 1 and j not in group:
                group.add(j)
                queue.append(j)
    kernel = [pairs[i] for i in sorted(group)]
    if (max(a for a, b in kernel) > min(b for a, b in kernel)
            or not kernel_order([b for a, b in kernel], True)):
        return False
    ends = sorted(x for i in group for x in pairs[i])
    parts = {}
    for i, (a, b) in enumerate(pairs):
        if i in group:
            continue
        left = sum(x < a for x in ends)
        right = sum(x < b for x in ends)
        if left != right:
            return False
        parts.setdefault(left, []).append((a, b))
    return all(belongs_to_fillings(part) for part in parts.values())


def partial_matchings(items):
    if not items:
        yield ()
        return
    yield from partial_matchings(items[1:])
    for j in range(1, len(items)):
        for tail in partial_matchings(items[1:j] + items[j+1:]):
            yield ((items[0], items[j]),) + tail


def marked_member(k, pairs, allow_marks=True):
    if not pairs:
        return not k or allow_marks
    if pairs[0][0] != 0:
        return allow_marks and marked_member(k-1, [(a-1, b-1) for a, b in pairs])
    rows = crossing_rows(pairs)
    group = {0}
    queue = [0]
    for i in queue:
        for j in range(len(rows)):
            if rows[i] >> j & 1 and j not in group:
                group.add(j)
                queue.append(j)
    kernel = [pairs[i] for i in sorted(group)]
    if (max(a for a, b in kernel) > min(b for a, b in kernel)
            or not kernel_order([b for a, b in kernel], True)):
        return False
    ends = sorted(x for pair in kernel for x in pair)
    bounds = ends + [k]
    for gap, (left, right) in enumerate(itertools.pairwise(bounds), 1):
        sub = [(a-left-1, b-left-1) for a, b in pairs if left < a < right]
        if any(b >= right-left-1 for a, b in sub):
            return False
        marked = allow_marks and gap in (len(kernel), 2*len(kernel))
        if not marked_member(right-left-1, sub, marked):
            return False
    return True


@cache
def marked_count(k):
    if k == 0:
        return 1
    result = marked_count(k-1)
    for b in range(1, k//2+1, 2):
        for unmarked in range((k-2*b)//2+1):
            empty = (unmarked == 0) if b == 1 else gaps(unmarked, 2*b-2)
            remaining = k-2*b-2*unmarked
            result += kernels(b)*empty*sum(
                marked_count(a)*marked_count(remaining-a) for a in range(remaining+1))
    return result


def check_partial(k):
    total = successes = family = 0
    r = tuple((i+1) % k for i in range(k))
    for pairs in partial_matchings(tuple(range(k))):
        beta = list(range(k))
        for i, j in pairs:
            beta[i], beta[j] = j, i
        singles = [i for i in range(k) if beta[i] == i]
        z = compose(r, beta)
        nodes = orbit_count(beta, compose(r, compose(beta, inverse(r))))
        euler = orbit_count(z) - len(pairs) - len(singles) + nodes
        rows = crossing_rows(pairs)
        signatures = set()
        for i in singles:
            col = sum(1 << t for t, (a, b) in enumerate(pairs) if a < i < b)
            signatures.add(tuple((row & col).bit_count() % 2 for row in rows))
        success = idempotent(rows) and len(signatures) <= 1
        assert success == (euler == (1 if singles else 2))
        if k <= 6:
            check_native(shore_table(beta, r, z), success)
        member = marked_member(k, pairs)
        assert not member or success
        family += int(member)
        successes += int(success)
        total += 1
    assert family == marked_count(k)
    print("partial", k, total, successes, family)


def main():
    for m in range(1, 7):
        k = 2*m
        r = tuple((i+1) % k for i in range(k))
        positives = nested = total = 0
        for pairs in matchings(tuple(range(k))):
            beta = list(range(k))
            for i, j in pairs:
                beta[i], beta[j] = j, i
            z = compose(r, beta)
            dual = compose(z, compose(beta, inverse(z)))
            rows = crossing_rows(pairs)
            nodes = orbit_count(beta, dual)
            faces = orbit_count(z)
            assert faces == 1 + m - rank(rows)
            assert nodes == 1 + m - rank([row ^ (1 << i) for i, row in enumerate(rows)])
            success = idempotent(rows)
            assert success == (nodes - m + faces == 2)
            if m <= 4:
                table = shore_table(beta, r, z)
                check_native(table, success)
                if m == 3:
                    decorated = [list(p) for p in table]
                    for colour in (0, 1, 1, 3, 3, 3, 3):
                        insert_melon(decorated, colour, 0)
                    check_native(decorated, success)
            positive_subfamily = belongs_to_fillings(pairs)
            assert not positive_subfamily or success
            positives += int(success)
            nested += int(positive_subfamily)
            total += 1
        assert nested == fillings(m)
        assert nested >= comb(2*m, m)//(m+1)
        print(m, total, positives, nested)
    for k in range(1, 10):
        check_partial(k)


if __name__ == "__main__":
    main()
