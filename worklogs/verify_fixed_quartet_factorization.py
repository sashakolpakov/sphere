"""Check the quartet-component factorization, allowing arbitrary bank changes."""

from itertools import permutations

from verify_fixed_paired_prefix_transfer import fixed_prefixes, native_positive
from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import compose, cycles


def parts_from_cycles(parts, n):
    labels = classes(parts, n)
    return {tuple(i for i in range(n) if labels[i] == label) for label in set(labels)}


def quartet_parts(q):
    return parts_from_cycles([[i // 4 for i in orbit] for orbit in cycles(q)], len(q) // 4)


def read_first_return(q):
    n = len(q) // 4
    t0 = tuple(4 * (i // 4) + (0, 2, 1, 3)[i % 4] for i in range(len(q)))
    exposed = [i for i in range(len(q)) if i % 4 in (0, 3)]
    index = {x: i for i, x in enumerate(exposed)}
    blocks = []
    g = list(range(2 * n))
    for orbit in cycles(compose(t0, q)):
        visits = [index[i] for i in orbit if i in index]
        for i, j in zip(visits, visits[1:] + visits[:1]):
            g[i] = j
        if visits:
            blocks.append([i // 2 for i in visits])
    p = tuple((i + 1) % (2 * n) for i in range(2 * n))
    assert len(cycles(g)) + len(cycles(compose(p, g))) == 2 * n + 1
    assert parts_from_cycles(blocks, n) == quartet_parts(q)


def native_passes(q):
    r, t = fixed_prefixes(len(q) // 4)
    return native_positive(r, t, q).isSphere()


def interleave(parts, rows):
    n = sum(map(len, parts))
    q = list(range(4 * n))
    for part, row in zip(parts, rows):
        sites = [4 * b + i for b in part for i in range(4)]
        for i, j in enumerate(row):
            q[sites[i]] = sites[j]
    return tuple(q)


def verify():
    observed = []
    samples = []
    for n in (1, 2):
        total = connected = 0
        for q in permutations(range(4 * n)):
            if not native_passes(q):
                continue
            total += 1
            read_first_return(q)
            if len(quartet_parts(q)) == 1:
                connected += 1
                if n == 2 and len(samples) < 3 and any(
                    (i % 4 in (0, 3)) != (j % 4 in (0, 3)) for i, j in enumerate(q)
                ):
                    samples.append(q)
        observed.append((total, connected))
    assert observed[1][0] == observed[1][1] + observed[0][1] ** 2
    assert len(samples) == 3
    for left in samples:
        for right in samples:
            for parts, expected in (
                (((0, 1), (2, 3)), True),
                (((0, 3), (1, 2)), True),
                (((0, 2), (1, 3)), False),
            ):
                q = interleave(parts, (left, right))
                assert native_passes(q) == expected
                if expected:
                    read_first_return(q)
    print(f"Fixed-anchor (total, connected) counts: {observed}")
    print("Verified 27 separated, nested, and crossing registrations on four quartets.")


if __name__ == "__main__":
    verify()
