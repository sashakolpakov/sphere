"""Check the three-layer inverse construction against its native first returns."""
from itertools import permutations

from verify_reversing_cycle_registrations import group_from_words
from verify_two_block_cubic_six_words import filled_group


def involutions(size):
    for permutation in permutations(range(size)):
        if all(permutation[permutation[i]] == i for i in range(size)):
            yield permutation


def comparison(pi, mu):
    m = len(pi)
    step = tuple((i + 1) % (3*m) for i in range(3*m))
    match = list(range(3*m))
    for i in range(m):
        match[3*i] = 3*mu[i]
        match[3*i+1] = 3*pi[i]+2
        match[3*pi[i]+2] = 3*i+1

    direct = list(range(3*m))
    for i, mate in enumerate(match):
        direct[match[step[i]]] = match[step[mate]]
    k = tuple(mu[(pi[pi[i]] + 1) % m] for i in range(m))
    rho = tuple(pi[mu[pi.index(i)]] for i in range(m))
    for i in range(m):
        assert direct[3*i+1] == 3*k[i] and direct[3*i+2] == 3*rho[i]+2
    stack = []
    for i, mate in enumerate(direct):
        if i < mate:
            stack.append(mate)
        elif mate < i and stack.pop() != i:
            return k, rho, None
    return k, rho, (step, tuple(match))


def reduced(pi, k):
    m = len(pi)
    rows = [[(pi[i]+1) % m + 1, i+1, pi.index(i)+1, -k[pi.index(i)]-1]
            for i in range(m)]
    return group_from_words(m, rows)


def group_signature(group):
    group.simplify()
    return (group.abelianisation(), group.countGenerators(), group.countRelations())


def check_native(pi, mu):
    k, rho, pair = comparison(pi, mu)
    if pair is None:
        return False
    x, y = pair
    native = filled_group({'x': x, 'y': y}, ('x', 'y', 'xyxYXY'))
    small = reduced(pi, k)
    assert small.abelianisation() == native.abelianisation()
    if len(pi) <= 3 or len(pi) == 11:
        assert group_signature(small) == group_signature(native)
    return True


def check_variable_matching(label_map):
    t = len(label_map)
    m = 6*t + 1
    k, mu, phi = [list(range(m)) for _ in range(3)]
    for i, j in enumerate(label_map):
        k[3*i], k[3*i+1] = 3*i+1, 3*i
        mu[3*i+1], mu[3*j] = 3*j, 3*i+1
        phi[3*i+1] = 3*j+1
    pi = tuple((phi[(phi[(i+1) % m] + 3*t) % m] - 1) % m for i in range(m))
    inferred, rho, pair = comparison(pi, mu)
    assert pair is not None and tuple(k) == inferred
    assert all(rho[(i+3*t) % m] == (k[i]+3*t) % m for i in range(m))
    transpositions = sum(i < j for i, j in enumerate(label_map))
    fixed = t - 2*transpositions
    group = reduced(pi, k)
    assert group.countGenerators() == 1 + fixed + transpositions
    assert group.countRelations() == 1 + fixed
    assert group.abelianisation().rank() == transpositions
    assert group.abelianisation().torsionRank(2) == 1 + fixed


def main():
    checked = planar = variable = 0
    for m in range(1, 6):
        for pi in permutations(range(m)):
            for mu in involutions(m):
                planar += check_native(pi, mu)
                checked += 1
    pi = (1, 0, 6, 7, 8, 9, 10, 2, 3, 4, 5)
    mu = (2, 1, 0, 3, 4, 5, 6, 7, 8, 9, 10)
    k, rho, pair = comparison(pi, mu)
    assert pair is not None and rho[1] == 6 and rho[6] == 1
    assert check_native(pi, mu)
    group = reduced(pi, k)
    assert group.countGenerators() == 1 and str(group.abelianisation()) == 'Z_2'
    for t in range(1, 7):
        for label_map in involutions(t):
            check_variable_matching(label_map)
            variable += 1
    print(f'Checked {planar} planar native groups among {checked} three-layer inputs.')
    print(f'Certified the 33-site order-two group and {variable} inverse-family registrations.')


if __name__ == '__main__':
    main()
