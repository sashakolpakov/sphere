"""Check the one-hub packet bounds and reconstruct the arbitrary split inverse."""

from random import Random

from verify_masked_successor_inverse import (
    binary_rank,
    count,
    cycles,
    first_return,
    inverse,
    mul,
    nullity,
    orbit_count,
    record,
    recover,
)


def test(lam, hub, psi, v, mask):
    n = len(lam)
    sites = set(range(n))
    leaves = sites - set(hub)
    unmasked = sites - mask
    f = list(range(n))
    for i, j in zip(hub, hub[1:] + hub[:1], strict=True):
        f[i] = j
    k = mul(lam, inverse(f))
    packets = sum(len(row) > 1 for row in cycles(k))
    defect = nullity(f, k, v, psi, mask)
    crossings = sum(psi[i] in hub for i in leaves)
    assert crossings <= packets + defect
    sigma, _ = first_return(psi, set(hub))
    tau, _ = first_return(psi, leaves)
    omega = mul(inverse(sigma), psi, inverse(tau))
    changes = n - count(omega)
    joined = count(k) - orbit_count(k, tau)
    assert changes <= 2 * crossings and joined <= packets

    x = mul(inverse(v), psi)
    y = mul(inverse(psi), inverse(f), v, v)
    q, _ = first_return(x, unmasked)
    r, _ = first_return(y, mask)
    a = mul(v, x, inverse(q), inverse(v))
    w = mul(v, v, inverse(mul(q, r)), inverse(v))
    e = mul(sigma, omega)
    p = mul(v, inverse(tau))
    tau_prime = mul(v, tau, inverse(v))
    marked = {v[i] for i in mask}
    seed = record(p, marked)
    assert len(seed) <= changes + joined + defect
    one = mul(inverse(e), a)
    two = mul(one, inverse(w), tau_prime)
    assert recover(marked, one, seed, two) == p
    assert mul(tau_prime, p) == v

    d = {psi[i] for i in unmasked} - set(hub)
    transport = mul(v, inverse(psi))
    hidden = sum(set(row) <= d for row in cycles(transport))
    rows = [1 << i for i in sites - d]
    rows.extend((1 << psi[i]) ^ (1 << v[i]) for i in unmasked)
    assert n - binary_rank(rows) == hidden <= defect


if __name__ == "__main__":
    rng = Random(940077)
    for n in (2, 3, 5, 9, 18, 47):
        lam = tuple(range(1, n)) + (0,)
        for _ in range(70):
            hub = sorted(rng.sample(range(n), rng.randrange(1, n + 1)))
            mask = (set(range(n)) - set(hub)) | {i for i in hub if rng.randrange(2)}
            prefix = list(lam)
            for _ in range(rng.randrange(n)):
                options = [row for row in cycles(prefix) if len(row) > 1]
                i, j = rng.sample(rng.choice(options), 2)
                prefix[i], prefix[j] = prefix[j], prefix[i]
            v = tuple(rng.sample(range(n), n))
            test(lam, hub, inverse(prefix), v, mask)
    print("Checked the rank and two inverses on 420 one-hub systems.")
