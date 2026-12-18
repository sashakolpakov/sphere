"""A signed based commutator reattaches non-basis sphere tags and preserves the clock."""

from itertools import combinations
from math import comb

from verify_folded_double_star_packets import count, mul
from verify_two_step_matching_rotation import cycles, inverse, mod_two_rank


def orbit_table(n, orbit):
    p = list(range(n))
    for x, y in zip(orbit, orbit[1:] + orbit[:1]):
        p[x] = y
    return p


def native_rank(rows):
    n = len(rows[0])
    vectors = []
    for i, j in combinations(range(4), 2):
        for orbit in cycles(mul(inverse(rows[j]), rows[i])):
            mask = sum(1 << x for x in orbit)
            vectors.append((mask << (i * n)) | (mask << (j * n)))
    return 2 * n + 1 - mod_two_rank(vectors)


def joined(disjoint, attachments):
    i, a, b, c = (list(p) for p in disjoint)
    for centre, tag in attachments:
        c[centre], c[tag] = c[tag], c[centre]
    return i, a, b, c


def run(k=14, length=9):
    t = orbit_table(length, list(range(length)))
    ids = list(range(k))
    a = orbit_table(k, list(range(k - 1)))
    b = orbit_table(k, [k - 2, k - 1])
    original = [ids, a, b, ids.copy()]
    attachments = []
    for j, triple in zip(range(k), combinations(range(length), 3)):
        ident = list(range(length))
        tag = [ident, ident, t, orbit_table(length, list(triple))]
        assert native_rank(tag) == 0
        assert count(mul(tag[3], t)) == 1
        # The retained basis length has two extra transpositions in each tag.
        assert sum(length - count(p) for p in tag[1:]) == length + 1
        offset = k + j * length
        for out, p in zip(original, tag):
            out.extend(offset + x for x in p)
        attachments.append((j, offset))
    before = joined(original, attachments)
    clock = mul(before[3], mul(before[2], before[1]))
    assert count(clock) == 1 and native_rank(before) == 0
    _, a, b, c = before
    w = mul(mul(a, b), mul(inverse(a), inverse(b)))
    assert sorted(len(rot) for rot in cycles(w) if len(rot) > 1) == [3]
    assert all(w[i] == i for i in range(k, len(a)))
    after = before[:3] + (mul(mul(w, c), inverse(w)),)
    expected = joined(original, [(w[j], root) for j, root in attachments])
    assert all(tuple(p) == tuple(q) for p, q in zip(after, expected))
    assert count(mul(after[3], mul(b, a))) == 1 and native_rank(after) == 0
    back = inverse(after[3])
    assert [back[w[j]] for j, _ in attachments] == [r for _, r in attachments]
    # Rooted ternary branch series D=1+zD^3 counts the three-basis tags.
    coefficients = [1]
    for n in range(1, 13):
        coeff = sum(coefficients[i] * coefficients[j] * coefficients[n-1-i-j]
                    for i in range(n) for j in range(n-i))
        assert coeff == comb(3 * n, n) // (2 * n + 1)
        coefficients.append(coeff)
    print(f'{k} distinct non-basis tags; actual commutator, all six returns, full clock and root inverse checked at {len(a)} sites.')


if __name__ == '__main__':
    run()
