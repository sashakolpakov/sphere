"""Check the signed substitution on free terminal generators and one port switch."""

from random import Random

from verify_quartet_return_trees import noncrossing
from verify_schreier_fibre_forests import ct, reduce_word, reverse


def matching(k, rng, fixed_last):
    unused = rng.sample(range(k - fixed_last), k - fixed_last)
    m = list(range(k))
    for a, b in zip(unused[::2], unused[1::2]):
        m[a], m[b] = b, a
    return m


def shifted(m):
    size = len(m)
    return [(m[(i - 1) % size] + 1) % size for i in range(size)]


def verify_packets(k, rng):
    rho = matching(k, rng, False)
    kappa = matching(k, rng, True)
    p0 = (5, 2, 1, 4, 3, 0)
    half = (3, 4, 5, 0, 1, 2)
    delta = (1, 0, 3, 2, 5, 4)
    terminal = [(j + 1,) for j in range(k)]
    z = [reduce_word(terminal[j], terminal[rho[j]]) for j in range(k)]
    starts = [
        reduce_word(reverse(z[j]), reverse(z[j]), terminal[j]) for j in range(k)
    ]
    values = []
    for j in range(k):
        w = z[rho[j]]
        u = [starts[j], reduce_word(starts[j], w), reduce_word(z[j], starts[j], w)]
        u.extend(reduce_word(z[j], old) for old in u[:3])
        u.append(terminal[j])
        values.extend(u)
    m = 7 * k
    pi = list(range(m))
    for j in range(k):
        for a in range(6):
            pi[7 * j + a] = 7 * rho[j] + p0[a]
            assert values[7 * rho[j] + p0[a]] == reverse(values[7 * j + a])
            if a < 3:
                left = reduce_word(reverse(values[7 * j + a]), values[7 * j + a + 1])
                mate = 7 * j + half[a]
                right = reduce_word(reverse(values[mate]), values[mate + 1])
                assert left == right
        pi[7 * j + 6] = 7 * kappa[j] + 6
    assert ct(pi, shifted(pi)) == ct(kappa, shifted(kappa))
    # Use consecutive terminal pairs as the NC input. The asserted port
    # equations hold before imposing the NC condition on the output.
    alpha = [j ^ 1 for j in range(k - 1)] + [k - 1]
    pstar = [kappa[alpha[j]] for j in kappa]
    d = [7 * j + (delta[a] if a < 6 else 6) for j in range(k) for a in range(7)]
    for j in range(k):
        d[7 * j + 6] = 7 * alpha[j] + 6
    p = [pi[d[i]] for i in pi]
    full_shift = shifted(p)
    phi = [pi[full_shift[i]] for i in pi]
    sigma = shifted(pstar)
    beta = [rho[sigma[i]] for i in rho]
    for j in range(k):
        assert phi[7 * j + 6] == 7 * rho[kappa[j]] + 4
        assert phi[7 * j + 5] == 7 * beta[j] + 5
        assert p[7 * j + 6] == 7 * pstar[j] + 6
    if noncrossing(phi, range(m)):
        gamma = [rho[i] for i in kappa]
        for j in range(k):
            orbit = {j}
            i = gamma[j]
            while i != j:
                orbit.add(i)
                i = gamma[i]
            assert beta[j] in orbit


def verify_mixed_ports():
    h = [1, 3, 0, 2]
    p = [2, 3, 0, 1]
    # The two starts have parity pairs (0,1),(0,0), hence f(a,b)=a.
    x = [i % 2 for i in range(4)] + [0]
    y = [x[h.index(i)] for i in range(4)] + [0]
    assert x[0] == x[-1] == y[0] == y[-1] == 0 and any(x)
    for bank in (x, y):
        for i, j in enumerate(p):
            assert bank[i] ^ bank[i + 1] == bank[j] ^ bank[j + 1]


if __name__ == "__main__":
    rng = Random(57113)
    for size in (1, 3, 5, 9, 17):
        for _ in range(12):
            verify_packets(size, rng)
    verify_mixed_ports()
    print("Free substitutions, terminal transports, path components and port parity agree.")
