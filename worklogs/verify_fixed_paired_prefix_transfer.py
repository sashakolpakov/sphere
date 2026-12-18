"""Flatten a plane shore and read two fixed numerical prefixes."""

from random import Random

from verify_permutation_cycle_splits import barbell_wedge, native_table, planar
from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import compose, cycles, inverse
from verify_two_packet_transversal_matchings import doubled


def from_cycles(parts, n):
    row = list(range(n))
    for part in parts:
        for i, j in zip(part, part[1:] + part[:1]):
            row[i] = j
    return tuple(row)


def flatten(u, v, eta):
    n = len(eta)
    face = classes(cycles(compose(eta, u)), n)
    merged = list(face)
    links = [False]*n
    for i, j in enumerate(u):
        a, b = merged[i], merged[j]
        if a != b:
            merged = [a if h == b else h for h in merged]
            links[i] = True
    assert len(set(merged)) == 1
    pieces = []
    for vertex in cycles(u):
        cut = next(i for i in vertex if not links[i])
        start = u[cut]
        part = []
        i = start
        while True:
            part.extend((2*i+1, 2*u[i]))
            if not links[i]:
                pieces.append(part)
                part = []
            i = u[i]
            if i == start:
                break
    a = from_cycles(pieces, 2*n)
    b = from_cycles([[j for i in vertex for j in (2*i, 2*i+1)]
                     for vertex in cycles(v)], 2*n)
    pairing = tuple(2*eta[i//2]+1-i%2 for i in range(2*n))
    assert planar(a, inverse(b)) and planar(a, pairing) and planar(b, pairing)
    outer = [c for c in cycles(compose(a, pairing)) if c[0] % 2]
    assert len(outer) == 1 and all(i % 2 == 1 for i in outer[0]) and len(outer[0]) == n
    word = [site for i in outer[0] for site in (i, pairing[i])]
    clock = from_cycles([word], 2*n)
    for site in range(n):
        assert (a[2*site+1]//2, b[2*site+1]//2, pairing[2*site]//2) == (u[site], v[site], eta[site])
    return a, b, pairing, clock


def native_positive(r, t, q):
    from regina import engine as regina
    m = len(q)
    tbl = regina.Triangulation3()
    cells = tbl.newTetrahedra(2*m)
    for colour, row in enumerate((range(m), inverse(r), inverse(t), q)):
        for i, j in enumerate(row):
            cells[i].join(colour, cells[m+j], regina.Perm4())
    return tbl


def fixed_prefixes(n):
    r = from_cycles([[4*i, 4*i+1] for i in range(n)]
                    + [[4*i+2, 4*i+3] for i in range(n)], 4*n)
    t = from_cycles([[j for i in range(n) for j in (4*i, 4*i+3)]]
                    + [[4*i+1, 4*i+2] for i in range(n)], 4*n)
    return r, t


def check(u, v, eta, verbose=False):
    n = len(u)
    a, b, pairing, forward = flatten(u, v, eta)
    root = inverse(forward)
    def below(r, z):
        return len(cycles(r)) + len(cycles(compose(inverse(r), z))) == len(z)+1
    assert below(inverse(a), root) and below(pairing, root)
    flat = native_table(a, b, pairing)
    old = native_table(u, v, eta)
    assert old.homology() == flat.homology()
    assert old.isSphere() == flat.isSphere()
    r, t = fixed_prefixes(n)
    with_names = []
    i = 0
    if root[i] != pairing[i]:
        i = pairing[i]
    for _ in range(n):
        j = pairing[i]
        assert root[i] == j
        with_names.extend((i, 2*n+i, 2*n+j, j))
        i = root[j]
    assert len(set(with_names)) == 4*n
    naming = inverse(with_names)
    original_q = tuple(a) + tuple(2*n+i for i in inverse(b))
    q = compose(naming, compose(original_q, with_names))
    period = tuple(range(1, 4*n)) + (0,)
    assert below(r, period) and below(t, period)
    assert compose(with_names, compose(t, naming)) == root + tuple(2*n+i for i in pairing)
    # Decode from the numerically named moving row and the fixed prefix only.
    v_read = compose(r, compose(inverse(q), r))
    e_read = from_cycles([[4*i, 4*i+3] for i in range(n)], 4*n)
    read = (compose(q, v_read), compose(v_read, v_read), compose(inverse(v_read), e_read))
    old_names = [with_names[4*i]//2 for i in range(n)]
    assert len(set(old_names)) == n and all(with_names[4*i] % 2 == 0 for i in range(n))
    for table_read, expected in zip(read, (u, v, eta)):
        for i in range(n):
            result = table_read[4*i]
            assert result % 4 == 0 and old_names[result//4] == expected[old_names[i]]
    output = native_positive(r, t, q)
    assert output.homology() == old.homology() and output.isSphere() == old.isSphere()
    if verbose:
        if n <= 6:
            for k in (3, 4):
                packed = [k*(i//2) + i%2 for i in range(4*n)]
                triples = from_cycles([list(range(k*i, k*(i+1))) for i in range(2*n)], 2*k*n)
                t_long = from_cycles([[packed[i] for i in orbit] for orbit in cycles(t)], 2*k*n)
                q_long = from_cycles([[packed[i] for i in orbit] for orbit in cycles(q)], 2*k*n)
                padded = native_positive(triples, t_long, q_long)
                assert padded.homology() == old.homology() and padded.isSphere() == old.isSphere()
        print(n, old.homology(), output.isSphere(), len(q))
    return old.isSphere()


if __name__ == "__main__":
    check(*barbell_wedge(1), verbose=True)
    check(*barbell_wedge(3), verbose=True)
    check(*doubled((0, 2, 1), (1, 0, 2), (2, 1, 0)), verbose=True)
    rng = Random(840175)
    counts = [0, 0]
    for n in (2, 4, 6, 8, 10):
        done = 0
        for _ in range(10000):
            u, v, order = (tuple(rng.sample(range(n), n)) for _ in range(3))
            eta = from_cycles([list(order[i:i+2]) for i in range(0, n, 2)], n)
            if len(set(classes(cycles(u) + cycles(eta), n))) > 1:
                continue
            if len(set(classes(cycles(u) + cycles(v), n))) > 1:
                continue
            if planar(u, inverse(v)) and planar(u, eta) and planar(v, eta):
                counts[check(u, v, eta)] += 1
                done += 1
            if done == 12:
                break
    print("Additional connected inputs (other, sphere):", counts)
