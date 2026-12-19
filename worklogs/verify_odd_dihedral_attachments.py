"""Compare the odd dihedral attachment with its core-only multigraph."""

from random import Random

from verify_masked_successor_inverse import count, cycles, inverse, mul, orbit_count


def tree(u, v):
    return orbit_count(u, v) == 1 and count(u) + count(v) == len(u) + 1


def conj(p, q):
    return mul(p, q, inverse(p))


def run(length, phase, rng):
    n = length
    pendant_j = tuple((-i) % n for i in range(n))
    pendant_u = tuple((1 - i) % n for i in range(n))
    rot2 = mul(pendant_u, pendant_j, pendant_u, pendant_j)
    assert mul(pendant_j, conj(rot2, pendant_j)) == tuple((i - 4) % n for i in range(n))
    assert tree(pendant_u, pendant_j)
    # Offsets 0,n,2n are A,B,D respectively; B_i=J A_(4-i).
    j = tuple(n + (4 - i) % n for i in range(n))
    j += tuple((4 - i) % n for i in range(n)) + tuple(2 * n + x for x in pendant_j)
    c = list(range(3 * n))
    for i in range(n):
        d = 2 * n + i
        a = (i + phase) % n
        b = n + (i - phase) % n
        c[d] = a
        c[a] = b
        c[b] = 2 * n + (i - 4) % n
    v = mul(j, c)
    assert mul(c, c, c) == tuple(
        bank + (i - 4) % n for bank in (0, n, 2 * n) for i in range(n)
    )
    assert conj(j, c) == tuple(inverse(c)) and count(c) == 1
    assert sum(x == i for i, x in enumerate(v)) == 1
    refa = tuple((4 + 2 * phase - i) % n for i in range(n))
    refb = tuple((1 + 2 * phase - i) % n for i in range(n))
    assert orbit_count(refa, refb) == (2 if n % 3 == 0 else 1)
    short = list(range(2 * n))
    for i in range(n):
        assert v[i] == refa[i]
        d = v[j[i]]
        assert d >= 2 * n
        assert v[2 * n + pendant_u[d - 2 * n]] == j[refb[i]]
        short[i] = refa[i]
        short[j[i]] = j[refb[i]]
    # Vary the host U cycles independently to test loops, leaves and parallel edges.
    root = [min(row) for row in cycles(short) if len(row) == 2]
    root += [row[0] for row in cycles(short) if len(row) == 1]
    host = list(range(2 * n))
    for i, k in zip(root, root[1:] + root[:1], strict=True):
        host[i] = k
    hosts = [host, list(range(2 * n)), rng.sample(range(2 * n), 2 * n)]
    assert tree(host, short)
    for u in hosts:
        all_u = tuple(u) + tuple(2 * n + x for x in pendant_u)
        assert tree(all_u, v) == tree(u, short)
        assert orbit_count(all_u, v) == orbit_count(u, short)
        assert count(all_u) + count(v) - 3 * n == count(u) + count(short) - 2 * n


def main():
    rng = Random(471094)
    for n in range(1, 36, 2):
        for phase in range(n):
            run(n, phase, rng)
    print("Checked 324 odd attachments with all phase choices at each tested length.")


if __name__ == "__main__":
    main()
