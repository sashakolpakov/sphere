"""Verify the free relative rows and test the involutive cube classification."""

from verify_five_block_triad_lifts import TREE, evaluate, invert, local
from verify_mixed_face_port_maps import inverse
from verify_sparse_five_phase_triads import cyclic
from verify_two_block_cubic_six_words import filled_group
from verify_two_cyclic_return_splittings import after, components


def conjugacy(word):
    word = cyclic(word)
    return min(tuple(w[j:] + w[:j])
               for w in (word, invert(word)) for j in range(len(w)))


def native_rows():
    p = [(i + 6) % 30 for i in range(30)]
    r, t = local((1, 0, 2)), local((2, 1, 0))
    rows = {}
    for turn in (list(range(30)), r, t, after(r, t)):
        step = after(turn, p)
        for start in range(6):
            i = start
            row = []
            for _ in range(5):
                if i + 1 not in TREE:
                    row.append(i + 1)
                i = step[i]
            assert i == start
            rows[len(rows)] = row
    retained = set(rows) - {2, 3, 4, 6, 7}
    basis = set(range(1, 31)) - TREE
    while True:
        choices = [(len(row), j, k, letter) for j in retained for row in [rows[j]]
                   for k, letter in enumerate(row)
                   if row.count(letter) + row.count(-letter) == 1]
        if not choices:
            break
        _, j, k, letter = min(choices)
        row = rows.pop(j)
        retained.remove(j)
        tail = row[k + 1:] + row[:k]
        substitution = {i: [i] for i in basis}
        substitution[abs(letter)] = invert(tail) if letter > 0 else tail
        basis.remove(abs(letter))
        rows = {j: cyclic(evaluate(w, substitution)) for j, w in rows.items()}
    assert basis == {23, 24, 27}
    assert all(not rows[j] for j in retained)
    names = {23: [1], 24: [2, -3, -1], 27: [3]}
    expected = {2: [1, 2, -1, 2, -3, -2, 3], 3: [2, -1, 3, 1],
                4: [3], 6: [1, 3], 7: [1, 3]}
    assert all(conjugacy(evaluate(rows[j], names)) == conjugacy(w)
               for j, w in expected.items())


def involutive_reduce(word):
    result = []
    for ch in word:
        if result and result[-1] == ch:
            result.pop()
        else:
            result.append(ch)
    return ''.join(result)


def words():
    a = 'yc'
    h = 'h'
    b = h + a[::-1] + 'c' + a
    u = a + h + a[::-1] + 'y'
    mixed = a + b + a[::-1] + b + 'c' + b[::-1] + 'c'
    assert involutive_reduce(mixed) == involutive_reduce(2*u + 3*a + u)


def compose(*perms):
    result = list(range(len(perms[0])))
    for perm in reversed(perms):
        result = [perm[i] for i in result]
    return result



def check_power_profile(perms, exponents):
    n = len(perms[0])
    assert len(components(*perms)) == 1
    names = 'abcd'[:len(perms)]
    words = [ch * e if e > 0 else ch.upper() * -e
             for ch, e in zip(names, exponents)]
    rows = [compose(*([p if e > 0 else inverse(p)] * abs(e)))
            for p, e in zip(perms, exponents)]
    rank = ((len(perms)-1)*n + len(components(*rows)) + 1
            - sum(len(components(p)) for p in perms) - len(components(compose(*rows))))
    group = filled_group(dict(zip(names, perms)), (*names, ''.join(reversed(words))))
    assert group.abelianisation().rank() == rank
    if rank == 0:
        group.simplify()
        assert group.countGenerators() == 0


def native_example(upper_h, expected):
    n = len(upper_h)
    c, y = list(range(n)), list(range(n))
    for first, p in enumerate((c, y)):
        for i in range(first, n-1, 2):
            p[i], p[i+1] = p[i+1], p[i]
    a = compose(y, c)
    h = compose(inverse(a), upper_h, a)
    b = compose(h, inverse(a), c, a)
    u = compose(upper_h, y)
    R, S = compose(a, a, a, y), compose(y, u, u, u)
    assert all(j == i or j == R[i] for i, j in enumerate(S))
    # The generic stabilizer builder takes generator steps in traversal order.
    group = filled_group(dict(a=a, b=b, c=c), ('c', 'ca', 'acAb', 'cBCbAba'))
    assert str(group.abelianisation()) == expected
    group.simplify()
    if expected == '0':
        assert group.countGenerators() == 0


if __name__ == '__main__':
    check_power_profile(((1, 2, 3, 0), (1, 0, 3, 2)), (2, 3))
    check_power_profile(((1, 2, 3, 0), (1, 0, 2, 3)), (-2, 1))
    check_power_profile(((1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2)), (3, 4, -3))
    native_rows()
    words()
    native_example((0, 1, 2, 3, 4), '0')
    native_example((4, 5, 3, 2, 0, 1), 'Z')
    native_example((0, 3, 4, 1, 2, 5), 'Z_3')
    print('Verified the power-profile formula, 24 phase rows, the cube word and three stabilizers.')
