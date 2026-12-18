"""Compare the native endpoint words of the alternating leaf construction."""

from itertools import permutations

from periodic_full_clock_permutations import inverse
from verify_cycle_restriction_returns import cycles
from verify_pairing_triples_in_the_modular_count import word_class
from verify_phase_port_cyclic_repair import cyclic_reduce


def after(left, right):
    return tuple(left[i] for i in right)


def cycle_words(perm, labels):
    result = []
    for orbit in cycles(perm):
        letters = [labels[i] for i in orbit if labels[i]]
        word = word_class(tuple(cyclic_reduce(letters)))
        if word:
            result.append(word)
    return sorted(result)


def leaf_template(lam, partner):
    k = len(lam)
    blocks = cycles(lam)
    group = {i: j for j, block in enumerate(blocks) for i in block}
    sites = [[] for _ in blocks]
    left, right = [None] * k, [None] * k
    b = 1  # Fixed anchor at zero. Its leaf is fixed too.
    for i in reversed(range(k)):
        owner = group[i]
        right[i] = b
        sites[owner].extend([b, b+1])  # Active R dart and its shift.
        b += 2
        if i == max(blocks[owner]):
            # Insert one semicircle of padding in this gap.
            count = 4 * len(blocks[owner]) + 1
            sites[owner].extend(range(b, b+count))
            b += count
        left[i] = b
        sites[owner].append(b)
        sites[group[(i-1) % k]].append(b+1)
        b += 2
    q = list(range(b))
    for orbit in sites:
        step = (len(orbit)-1)//2  # q^2 is the reverse cycle.
        for j, v in enumerate(orbit):
            q[v] = orbit[(j+step) % len(orbit)]
    p = list(range(b))
    label = [0] * b
    for i, target in enumerate(partner):
        a, z = left[i], right[target]
        p[a], p[z] = z, a
        label[a], label[z] = i+1, -i-1
    return q, p, label


def check(lam, partner):
    q, p, name = leaf_template(lam, partner)
    b, k = len(q), len(lam)
    assert b == 8*k+len(cycles(lam))+1
    s = tuple((i+1) % b for i in range(b))
    square = after(q, q)
    assert len(cycles(square))+len(cycles(after(s, square))) == b+1
    alpha = inverse(q)
    beta = after(inverse(s), after(alpha, s))
    leaf_words = sorted(cycle_words(after(alpha, p), name)
                        + cycle_words(after(beta, p), name))

    # Read the old even-site T*pi rows on the reflected table directly.
    g = [0] * (2*b)
    for i in range(b):
        g[2*i], g[2*i+1] = 2*q[i], 2*p[i]+1
    h = len(g)-1
    m = 2*h+1
    f, y = [0] * m, [0] * m
    for i in range(1, h+1):
        other = m-g[i]
        f[i], f[other] = other, i
        y[i] = name[i//2] if i % 2 else 0
        y[other] = -y[i]
    native_words = cycle_words([(v+1) % m for v in f], y)
    assert native_words == leaf_words

    t = tuple((i+1) % k for i in range(k))
    names = list(range(1, k+1))
    factors = (tuple(range(k)), t, inverse(lam), after(t, lam))
    wanted = sorted(word for factor in factors
                    for word in cycle_words(after(factor, partner), names))
    assert native_words == wanted


if __name__ == '__main__':
    counts = []
    for k in range(1, 5):
        perms = list(permutations(range(k)))
        t = tuple((i+1) % k for i in range(k))
        templates = [v for v in perms if len(cycles(v))+len(cycles(after(t,v))) == k+1]
        for lam in templates:
            for p in perms:
                check(lam, p)
        counts.append(len(templates)*len(perms))
    check((6, 4, 3, 2, 1, 5, 0), (5, 2, 0, 6, 1, 4, 3))
    check((7, 1, 6, 3, 4, 5, 2, 0), (4, 7, 5, 6, 1, 0, 2, 3))
    check((5, 0, 1, 2, 3, 4), (2, 4, 1, 5, 3, 0))
    print('Native signed rows agree with the four cycle systems:', counts, 'and three larger inputs.')
