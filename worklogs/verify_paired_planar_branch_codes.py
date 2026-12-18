"""Check reconstruction of two independently renamed branch rotation layers."""

from random import Random

from verify_positive_tree_branch_extension import cycles, dual, extend, inverse, product


def mutate(layer, t, u, split):
    h, rho, parents = layer
    e, f = len(h), len(h) + 1
    h.extend((f, e))
    rho.extend((e, f))
    rho[t], rho[e] = e, rho[t]
    if split:
        rho[u], rho[f] = f, rho[u]
    parents[e] = t


def rename(layer, labels):
    h, rho, parents = layer
    inv = inverse(labels)
    return (
        product(labels, product(h, inv)),
        product(labels, product(rho, inv)),
        {labels[e]: labels[t] for e, t in parents.items()},
    )


def decode(layer, roots):
    h, rho, parents = layer
    addresses = {i: (j,) for j, i in enumerate(roots)}
    cycles_by_site = {i: row for row in cycles(rho) for i in row}
    stack = list(roots)
    while stack:
        t = stack.pop()
        row = cycles_by_site[t]
        cut = row.index(t)
        row = row[cut:] + row[:cut]
        next_children = [e for e in row if parents.get(e) == t]
        for j, e in enumerate(next_children):
            f = h[e]
            assert e not in addresses and f not in addresses
            addresses[e] = addresses[t] + (j, 0)
            addresses[f] = addresses[t] + (j, 1)
            stack.extend((e, f))
    assert len(addresses) == len(h)
    return addresses


def verify_noncrossing(rho, parents):
    for row in cycles(rho):
        pos = {i: j for j, i in enumerate(row)}
        arcs = [sorted((pos[e], pos[parents[e]])) for e in row if e in parents]
        assert not any(a < c < b < d for a, b in arcs for c, d in arcs)


def check_history(rng, moves):
    p = (1, 2, 0)
    s = (1, 0, 2)
    chart = (p, s, (2, 1, 0))
    layers = [(list(q), list(range(3)), {}) for q in (p, product(s, p))]
    for _ in range(moves):
        use_dual = rng.choice((False, True))
        active = dual(*chart) if use_dual else chart
        rows = [row for row in cycles(product(active[1], active[0])) if len(row) > 1]
        t, u = rng.sample(rng.choice(rows), 2)
        active = extend(*active, t, u)
        chart = dual(*active) if use_dual else active
        for j, layer in enumerate(layers):
            mutate(layer, t, u, split=(j == int(not use_dual)))
        assert product(*layers[0][:2]) == chart[0]
        assert product(*layers[1][:2]) == product(chart[1], chart[0])

    n = len(chart[0])
    independent_maps = []
    for layer in layers:
        labels = list(range(n))
        rng.shuffle(labels)
        encoded = rename(layer, labels)
        verify_noncrossing(encoded[1], encoded[2])
        result = decode(encoded, labels[:3])
        independent_maps.append([result[i] for i in labels])
    assert independent_maps[0] == independent_maps[1]


if __name__ == "__main__":
    rng = Random(120526)
    for _ in range(32):
        check_history(rng, 60)
    print("Independent coset relabellings agree on 32 mixed 60-extension histories.")
