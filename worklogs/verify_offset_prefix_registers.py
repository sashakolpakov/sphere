"""Compare four native prefix transitions with the reduced boundary words."""

from verify_neutral_schreier_rows import cyclically_reduce, inverse as inverse_word, reduce_word
from verify_shortened_schreier_cycles import make_table, return_dimension
from verify_two_stem_rotation_transfers import circuits, compose, inverse, rank


def matching(n, pairs):
    p = list(range(n))
    for a, b in pairs:
        assert p[a] == a and p[b] == b and a != b
        p[a], p[b] = b, a
    return tuple(p)


def macro_rows(p, k):
    n = len(p)
    s = tuple((i+1) % n for i in range(n))
    shift_back = inverse(s)
    f = list(s) + [n + k[shift_back[j]] for j in range(n)]
    f[n-1], f[n] = f[n], f[n-1]
    g = matching(2*n, ((n+p[j], p[j+1]) for j in range(n-1)))
    rows = [[i+1, p[i]+1] for i in range(n)]
    for cycle in circuits(compose(p, k)):
        rows.append([k[j]+1 for j in cycle])
    back = inverse(f)
    for cycle in circuits(compose(g, back)):
        word = []
        for i in cycle:
            j = back[i]
            word.extend((j % n + 1, -(g[j] % n + 1)))
        rows.append(word)
    return rows


def canonical(word):
    word = cyclically_reduce(reduce_word(word))
    if not word:
        return ()
    return min(travel[i:] + travel[:i]
               for travel in (word, inverse_word(word)) for i in range(len(word)))


def native_words(left, right, labels):
    back = inverse(left)
    rows = []
    for cycle in circuits(compose(right, back)):
        word = []
        for i in cycle:
            j = back[i]
            word.extend((labels[j], -labels[right[j]]))
        rows.append(canonical(tuple(letter for letter in word if letter)))
    return set(rows) - {()}


def oriented_packet_letters(p):
    return [i+1 if i < j else -(j+1) for i, j in enumerate(p)]


def read_macro(row, labels):
    return canonical(tuple(labels[abs(a)-1] * (1 if a > 0 else -1) for a in row))


def check_simultaneous_reversal(p, k):
    back_k = inverse(k)
    if compose(p, compose(k, p)) != back_k:
        return
    shift = tuple((j+1) % len(p) for j in range(len(p)))
    ps = compose(p, shift)
    h = compose(ps, ps)
    d = compose(back_k, shift)
    white = compose(h, compose(d, inverse(h)))
    t = compose(shift, inverse(white))
    assert compose(p, compose(t, p)) == inverse(t)
    raised = compose(shift, p)
    assert compose(t, h) == compose(raised, compose(raised, k))


def binary_rank(rows):
    masks = []
    for row in rows:
        mask = 0
        for letter in row:
            mask ^= 1 << (abs(letter)-1)
        masks.append(mask)
    return rank(masks)


def check_native(p, k, width):
    n = len(p)
    m = width*n
    assert width % 2 == 0 and all(p[p[i]] == i != p[i] for i in range(n))
    check_simultaneous_reversal(p, k)
    jr = tuple(width*p[j//width] + width-1-j%width for j in range(m))
    h = matching(2*m, ((m+j, j+1) for j in range(m-1)))
    tau = matching(2*m, ((j, m+j) for j in range(m)))
    nu = jr + tuple(m+j for j in jr)
    second_pairs = [(j, j+1) for j in range(0, m, 2)]
    for b in range(n):
        base = m+width*b
        second_pairs.extend((base+o, base+o+1) for o in range(1, width-1, 2))
        second_pairs.append((base+width-1, m+width*k[b]))
    second = matching(2*m, second_pairs)
    left = (tau, h, second, compose(second, compose(h, tau)))
    right = (nu, h, nu, compose(nu, compose(h, nu)))
    if width == 2:
        rotation = compose(nu, second)
        edge = compose(h, compose(nu, compose(tau, h)))
        shift = tuple((j+1) % n for j in range(n))
        u = compose(shift, compose(p, shift))
        e = list(compose(inverse(u), compose(p, u)))
        c = inverse(u)[0]
        if c != n-1:
            a, b = e[n-1], e[c]
            assert a != c
            e[n-1], e[c], e[a], e[b] = c, n-1, b, a
        for offset, perm, pair in ((0, compose(p, inverse(k)), p),
                                   (1, compose(p, k), e)):
            for j in range(n):
                root = m+2*j+offset
                assert rotation[root] == m+2*perm[j]+offset
                site = edge[root]
                while site < m:
                    assert rotation[rotation[site]] == site
                    site = edge[rotation[site]]
                assert site == m+2*pair[j]+offset
    names = oriented_packet_letters(p)
    labels = [names[j//width] if j % 2 else 0 for j in range(m)]
    labels += [0 if j % 2 else names[j//width] for j in range(m)]
    actual = [native_words(a, b, labels) for a, b in zip(left, right)]
    comparison = macro_rows(p, k)
    short_count = sum(1 for _ in circuits(compose(p, k)))
    first = {read_macro(row, names) for row in comparison[n:n+short_count]} - {()}
    last = {read_macro(row, names) for row in comparison[n+short_count:]} - {()}
    assert actual == [set(), set(), first, last]
    if width == 2:
        back = inverse(compose(h, tau))
        wrap = right[-1]
        actual_words = set()
        for cycle in circuits(compose(inverse(rotation), edge)):
            letters = [letter for z in cycle for letter in
                       (labels[back[z]], -labels[wrap[back[z]]]) if letter]
            if any(z >= m and (z-m) % 2 == 0 for z in cycle):
                assert not letters
            else:
                actual_words.add(canonical(letters))
        assert actual_words - {()} == last
    pi = sigma = tuple(range(2*m))
    rows = []
    for a, b in zip(left, right):
        row = list(range(6*m))
        for j in range(2*m):
            mid = 2*m + pi[j]
            last = 4*m + sigma[j]
            row[j], row[mid], row[last] = mid, last, j
        rows.append(row)
        pi = compose(pi, a)
        sigma = compose(sigma, b)
    assert pi == sigma == tuple(range(2*m))
    pred = n-binary_rank(macro_rows(p, k))
    for compressed in (False, True):
        assert return_dimension(*make_table(rows, compressed)) == pred
    return pred


def check_halfturn(h):
    n = 2*h
    p = tuple((j+h) % n for j in range(n))
    k = tuple(j if j < h-1 else (j+1 if j < n-1 else h-1) for j in range(n))
    rows = macro_rows(p, k)[n:]
    names = oriented_packet_letters(p)
    short_count = sum(1 for _ in circuits(compose(p, k)))
    assert {read_macro(row, names) for row in rows[:short_count]} == {canonical((h,))}
    factors = [(1, -2), (h, -(h-1))]
    factors.extend((i, -(i-1), i, -(i+1)) for i in range(2, h))
    assert {read_macro(row, names) for row in rows[short_count:]} - {()} == {
        canonical(row) for row in factors}
    if h <= 10:
        check_native(p, k, 2)


if __name__ == "__main__":
    for n in (4, 6, 10):
        p = matching(n, ((i, i+n//2) for i in range(n//2)))
        for k in [tuple(range(n)), tuple((j+1) % n for j in range(n)),
                  matching(n, ((j, j+1) for j in range(0, n, 2)))]:
            for width in (2, 4):
                check_native(p, k, width)
    for h in range(2, 80):
        check_halfturn(h)
    print("Native signed words, dense/shortened ranks, and the halfturn elimination agree.")
