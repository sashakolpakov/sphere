"""Replay the three-position coefficient calculation and the partial-deletion decoder."""

from random import Random

from verify_adjacent_cubic_clock_cuts import (
    circular,
    coefficient_maps,
    cycles,
    inverse,
    mul,
)
from verify_rooted_shuffle_prefix_products import rank


def a(i):
    return 3 * i


def b(i):
    return 3 * i + 1


def c(i):
    return 3 * i + 2


def recover(q, indices, deleted, deleted_images, deleted_preimages):
    """Reconstruct rho using only the noncrossing return and the three marked sets."""
    pred = inverse(indices)
    clock_pred = inverse(q)
    cuts = {pred[j] for j in deleted}
    rho = list(range(len(q)))
    installed = set()

    for start in cuts:
        target = start
        terminal = a(indices[start])
        while True:
            site = clock_pred[terminal]
            v, kind = divmod(site, 3)
            if kind == 0:
                assert v in deleted
                if v in deleted_preimages:
                    break
                image = q[c(pred[v])]
                v, kind = divmod(image, 3)
                assert kind == 1 and v in deleted_images
            else:
                assert kind == 1 and v not in deleted_images
            source = pred[v]
            if source in cuts:
                break

            # The recovered p arrow gives a surviving A,B pair of rho.
            assert source not in installed
            installed.add(source)
            first, second = a(v), b(target)
            rho[first], rho[second] = second, first
            terminal = b(target)
            target = source

    assert len(installed) == len(indices) - len(cuts)
    inv_ab = inverse(rho)
    for j in range(len(indices)):
        site = inv_ab[a(indices[j])]
        image = rho[q[site]]
        v, kind = divmod(image, 3)
        assert kind == 0
        rho[c(j)] = c(pred[v])
    return tuple(rho)


def check_group_labels(indices, sigma, k, rho, p_cycles, cuts):
    """Test the reconstructed group words with noncommuting permutation labels."""
    unit = (0, 1, 2)
    flip = (0, 2, 1)
    turn = (1, 2, 0)
    g = [unit] * len(indices)
    for cycle in p_cycles:
        if cuts.isdisjoint(cycle):
            label = flip if len(cycle) % 2 else turn
            for site in cycle:
                g[site] = label
                label = inverse(label)

    pred, sigma_pred = inverse(indices), inverse(sigma)
    labels_b = [g[pred[j]] for j in range(len(indices))]
    labels_c = [inverse(labels_b[i]) for i in sigma_pred]
    labels = []
    for j, i in enumerate(pred):
        labels_a = mul(labels_c[i], inverse(labels_c[k[i]]))
        labels.extend((labels_a, labels_b[j], labels_c[j]))
    for i, j in enumerate(rho):
        assert labels[i] == mul(labels[(i + 1) % len(rho)], labels[j])


def check_case(sigma, deleted):
    n = len(sigma)
    indices = circular(tuple(range(n)))
    rotation = circular(tuple(range(3 * n)))
    pred, sigma_pred = inverse(indices), inverse(sigma)
    p = mul(sigma, indices)
    k = mul(sigma, p)
    d = mul(p, sigma)
    images = {sigma[j] for j in deleted}
    preimages = {sigma_pred[j] for j in deleted}

    # Form the native matching first. Compute Q directly from its two rotations.
    rho0 = []
    eta = list(range(3 * n))
    for j in range(n):
        rho0.extend((b(sigma[j]), a(sigma_pred[j]), c(k[j])))
        if j in deleted:
            first, second = a(j), b(sigma[j])
            eta[first], eta[second] = second, first
    rho = mul(rho0, eta)
    change = mul(inverse(rotation), rho)
    q = mul(inverse(change), mul(rho, change))

    # Independently build the short pairs left after the deletion.
    split = list(range(3 * n))
    for j in range(n):
        split[b(j)] = b(d[j])
        if j not in preimages:
            first, second = c(pred[j]), a(j)
            split[first], split[second] = second, first
    assert q == mul(eta, mul(split, eta))

    sites = len(rotation)
    matching = tuple(range(sites, 2 * sites)) + tuple(range(sites))
    bank_rotations = rotation + tuple(sites + i for i in rho)
    clock = mul(bank_rotations, matching)
    y, z, w = coefficient_maps(matching, clock)
    assert mul(clock, clock) == mul(y, mul(clock, z))
    assert len(cycles(z)) == 1 + len(cycles(rho))
    assert len(cycles(w)) == len(cycles(mul(rotation, q)))

    cuts = {pred[j] for j in deleted}
    p_cycles = cycles(p)
    free_or_torsion_factors = sum(cuts.isdisjoint(cycle) for cycle in p_cycles)
    rows = [(1 << i) ^ (1 << rotation[i]) ^ (1 << rho[i]) for i in range(sites)]
    assert sites - rank(rows) == free_or_torsion_factors
    check_group_labels(indices, sigma, k, rho, p_cycles, cuts)
    if free_or_torsion_factors:
        return False
    assert recover(q, indices, deleted, images, preimages) == rho
    return True


def main():
    rng = Random(5315)
    checked = 0
    decoded = 0
    for n in range(1, 18):
        indices = circular(tuple(range(n)))
        for _ in range(16):
            sigma = rng.sample(range(n), n)
            one_per_cycle = {
                indices[min(cycle)] for cycle in cycles(mul(sigma, indices))
            }
            random_subset = {i for i in range(n) if rng.randrange(2)}
            for deleted in (set(), set(range(n)), one_per_cycle, random_subset):
                decoded += check_case(sigma, deleted)
                checked += 1
    print(f"Checked {checked} partial-deletion tables and reconstructed {decoded}.")


if __name__ == "__main__":
    main()
