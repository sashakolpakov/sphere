"""Check packet words, binary ranks, and the three-bank square at its seam."""

from itertools import accumulate

from verify_original_index_mixed_direction import determinant
from verify_three_moved_letters import cycles, inverse, mul, orbit_labels, word_group


def permutation(n, lists):
    result = list(range(n))
    for row in lists:
        for i, j in zip(row, row[1:] + row[:1]):
            result[i] = j
    return tuple(result)


def packet_stock(count, chain):
    n = 8 * count
    p = tuple(i // 8 * 8 + (i % 8 + (1 if i % 2 else -1)) % 8 for i in range(n))
    l = tuple(i ^ 1 for i in range(n))
    other = [[8 * j] for j in range(count)]
    if chain:
        for j in range(1, count):
            other[j].append(8 * (j - 1) + 1)
    off_root = {i for row in other for i in row}
    root = [
        8 * j + i
        for j in range(count)
        for i in reversed(range(8))
        if 8 * j + i not in off_root
    ]
    return p, l, permutation(n, [root, *other]), root


def square(p, l, f):
    n = len(p)
    r = mul(p, mul(l, p))
    s = mul(r, mul(f, mul(l, r)))
    k = tuple(range(n, 2 * n)) + tuple(2 * n + i for i in r) + l
    z = tuple(2 * n + i for i in p) + tuple(n + i for i in s) + tuple(range(n))
    y = tuple(2 * n + i for i in p) + tuple(n + i for i in l) + inverse(f)
    assert mul(k, k) == mul(y, mul(k, z))
    return k, y, z


def binary_rank(bits):
    pivots = {}
    for word in bits:
        while word and word.bit_length() in pivots:
            word ^= pivots[word.bit_length()]
        if word:
            pivots[word.bit_length()] = word
    return len(pivots)


def chi(y, z):
    return sum(len(cycles(p)) for p in (y, z, mul(inverse(y), z))) - len(y)


def native_nullity(k, z):
    return len(k) - binary_rank(
        (1 << i) ^ (1 << k[i]) ^ (1 << z[i]) for i in range(len(k))
    )


def check_numerical(p, l, f):
    k, _, z = square(p, l, f)
    packets, _ = orbit_labels(p, l)
    masks = [sum(1 << j for j, c in enumerate(packets) if c == i) for i in packets]
    rows = [(1 << i) ^ (1 << f[i]) ^ masks[i] for i in range(len(p))]
    assert native_nullity(k, z) == len(f) - binary_rank(rows)


def inverse_word(w):
    return [-a for a in reversed(w)]


def packet_word(p, l, words, i):
    orbit = list(accumulate((l, p) * 3 + (l,), lambda j, g: g[j], initial=i))
    word = []
    for k, j in enumerate(orbit):
        word.extend(inverse_word(words[j]) if k % 2 else words[j])
    return word


def check_words(p, l):
    n = len(l)
    r = mul(p, mul(l, p))
    u = [[i + 1] for i in range(n)]
    a = [u[i] + inverse_word(u[l[i]]) for i in range(n)]
    v = [a[p[i]] + u[r[i]] for i in range(n)]
    for i in range(n):
        delta = a[i] + a[r[p[i]]] + inverse_word(a[r[i]]) + inverse_word(a[p[i]])
        assert delta == packet_word(p, l, u, i)
        assert packet_word(p, l, v, i) == inverse_word(delta) * 3


def check_seam(p, l, f, root):
    m = len(f)
    k, y, z = square(p, l, f)
    assert orbit_labels(y, z)[1] == 2 and chi(y, z) == 4
    group = word_group(3 * m, k, z)
    assert (group.countGenerators(), group.countRelations()) == (1, 0)
    for h in {root[0], root[-1]}:
        ff = list(f) + [f[h]]
        ff[h] = m
        k, y, z = square((*p, m), (*l, m), tuple(ff))
        n = m + 1
        cut = list(z)
        cut[m], cut[2 * n + m] = cut[2 * n + m], cut[m]
        cut = tuple(cut)
        yy = mul(mul(k, k), mul(inverse(cut), inverse(k)))
        old = (len(cycles(z)), len(cycles(y)), len(cycles(mul(inverse(y), z))))
        new = (len(cycles(cut)), len(cycles(yy)), len(cycles(mul(inverse(yy), cut))))
        assert tuple(b - a for a, b in zip(old, new)) == (1, -1, -2)
        assert orbit_labels(yy, cut)[1] == 1 and chi(yy, cut) == 2
        assert word_group(3 * n, k, cut).countGenerators() == 0


def check_cyclic_assignments():
    for count in (2, 3, 5):
        p, l, _, _ = packet_stock(count, False)
        clock = tuple((i + 1) % count for i in range(count))
        root = [8 * j + i for j in range(count) for i in range(3, 8)]
        for pi in (clock, inverse(clock), permutation(count, [[0, 1]])):
            triples = [[8 * j, 8 * pi[j] + 1, 8 * pi[j] + 2] for j in range(count)]
            f = permutation(8 * count, [root, *triples])
            assert chi(f, p) == 2
            faces = len(cycles(pi)) + len(cycles(mul(inverse(pi), clock)))
            assert chi(f, l) == faces - count + 1
            check_numerical(p, l, f)
            k, _, z = square(p, l, f)
            group = word_group(len(k), k, z)
            assert (group.countGenerators(), group.countRelations()) == (1, 0)
            if faces == count + 1:
                check_seam(p, l, f, root)


def check_integral(p, l, f, h):
    m = len(f)
    packets = m // 8
    faces = [face for face in cycles(f) if h not in face]
    assert len(faces) == packets
    signed = [[0] * packets for _ in faces]
    for j, face in enumerate(faces):
        for i in face:
            signed[j][i // 8] += (-1) ** (i % 2)
    ff = list(f) + [f[h]]
    ff[h] = m
    k, _, z = square((*p, m), (*l, m), tuple(ff))
    n = m + 1
    zz = list(z)
    zz[m], zz[2 * n + m] = zz[2 * n + m], zz[m]
    abelian = [[0] * len(k) for _ in k]
    for i, row in enumerate(abelian):
        row[i] += 1
        row[k[i]] += 1
        row[zz[i]] -= 1
    expected = abs(determinant(signed))
    assert abs(determinant(abelian)) == expected**2
    return expected


def check_signed_stocks():
    for count in (1, 2, 3):
        p, l, _, _ = packet_stock(count, False)
        for selected, expected in (([0], 1), ([2, 0], 2), ([4, 2, 0], 3), ([1, 0], 0)):
            faces = [[8 * j + i for i in selected] for j in range(count)]
            root = [i for i in range(len(p)) if i % 8 not in selected]
            f = permutation(len(p), [*faces, root])
            if expected:
                assert chi(f, p) == chi(f, l) == 2
            assert check_integral(p, l, f, root[0]) == expected**count


def main():
    check_cyclic_assignments()
    check_signed_stocks()
    for count in (1, 2, 3, 6):
        for chain in (False, True):
            p, l, f, root = packet_stock(count, chain)
            for matching in (p, l):
                assert orbit_labels(f, matching)[1] == 1 and chi(f, matching) == 2
            check_words(p, l)
            check_numerical(p, l, f)
            check_seam(p, l, f, root)
            # The binary compression also applies away from the Euler equalities.
            for alt in (p, l, tuple(range(len(f))), mul(f, p), mul(f, inverse(l))):
                check_numerical(p, l, alt)
    print(
        "Checked the packet words, binary and integral tests, planar packet stocks, and seam."
    )


if __name__ == "__main__":
    main()
