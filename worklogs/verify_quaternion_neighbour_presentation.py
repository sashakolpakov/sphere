"""Check the two free-factor bases and the four-letter common block over the packet tree."""

from itertools import permutations, product

from verify_cubic_seed_packet_equations import multiply
from verify_four_comparisons_for_paired_doublets import components, cycles, inverse


def free(*words):
    stack = []
    for word in words:
        for letter in word:
            if stack and letter == -stack[-1]:
                stack.pop()
            else:
                stack.append(letter)
    return tuple(stack)


def rev(word):
    return tuple(-letter for letter in reversed(word))


def check_free_words():
    a, b = (1,), (2,)
    e = free(b, rev(a))
    u = free(a, rev(b), rev(a), rev(b))
    v = free(b, rev(a), rev(b), rev(a))
    c, d = free(a, a), free(a, b)
    assert u == free(rev(e), rev(c), rev(e))
    assert v == free(e, rev(d))
    r, s = free(u, e), free(rev(v), e)
    k = free(s, e, r)
    assert k == free(a, e, rev(a))
    assert free(s, k) == free(a, rev(u), rev(a))
    assert free(k, r) == free(a, v, rev(a))
    assert free(e, r) == free(rev(a), rev(a))
    assert r == free(a, rev(b), rev(a), rev(a))


def expand_cycle_permutation(perm, indices):
    return [sum((list(indices(i)) for i in cyc), []) for cyc in cycles(perm)]


def cyclic_key(sequence):
    return min(tuple(sequence[i:] + sequence[:i]) for i in range(len(sequence)))


def check_packet(a, b):
    degree = len(a)
    ai, bi = inverse(a), inverse(b)
    e = multiply(b, ai)
    u = multiply(a, bi, ai, bi)
    v = multiply(b, ai, bi, ai)
    if len(cycles(multiply(v, u))) != 1 or len(cycles(u)) + len(cycles(v)) != degree + 1:
        return False
    r, s = multiply(u, e), multiply(inverse(v), e)
    er = multiply(e, r)
    k = multiply(s, er)
    left, right = multiply(s, k), multiply(k, r)
    shifted = multiply(r, k)
    assert left == multiply(a, inverse(u), ai) and right == multiply(a, v, ai)
    assert len(cycles(left)) + len(cycles(shifted)) == degree + 1
    assert len(set(components(left, shifted))) == 1

    # Paths here list chronologically traversed e-edges, before multiplication.
    def block(i):
        return [i, r[i], er[i], k[i]]

    def right_block(i):
        return [i, r[i], r[r[i]], er[r[i]]]

    initial = expand_cycle_permutation(right, right_block)
    moved = expand_cycle_permutation(shifted, block)
    assert sorted(map(cyclic_key, initial)) == sorted(map(cyclic_key, moved))

    # Reversing chronological order gives the multiplication order stated in the note.
    for j in range(degree):
        faces = [ai[index] for index in reversed(block(a[a[j]]))]
        assert faces == [b[j], ai[j], bi[j], a[j]]
    return True


if __name__ == '__main__':
    check_free_words()
    for degree in range(1, 6):
        inventory = [list(item) for item in permutations(range(degree))]
        passing = sum(check_packet(a, b) for a, b in product(inventory, repeat=2))
        print(f'degree {degree}, {len(inventory) ** 2} assignments, {passing} planar full trees')
