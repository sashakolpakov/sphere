"""Check the size-preserving connector and its inverse partitions."""

from itertools import permutations, product

from verify_fixed_paired_prefix_transfer import fixed_prefixes, from_cycles
from verify_fixed_quartet_factorization import interleave, native_passes, quartet_parts
from verify_permutation_cycle_splits import planar
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def t_split(parts):
    n = sum(map(len, parts))
    long = [[j for i in block for j in (4*i, 4*i+3)] for block in parts]
    private = [[4*i+1, 4*i+2] for i in range(n)]
    return from_cycles(long + private, 4*n)


def join(parts, rows):
    n = sum(map(len, parts))
    _, t = fixed_prefixes(n)
    u = compose(t_split(parts), interleave(parts, rows))
    result = compose(inverse(t), u)
    assert len(quartet_parts(result)) == 1
    return result


def partitions(n):
    parts = []
    def grow(i):
        if i == n:
            yield tuple(tuple(block) for block in parts)
            return
        for block in parts:
            block.append(i)
            yield from grow(i+1)
            block.pop()
        parts.append([i])
        yield from grow(i+1)
        parts.pop()
    return grow(0)


def noncrossing(parts):
    for block in parts:
        for other in parts:
            if block == other:
                continue
            if any(a < b < c < d for a in block for c in block for b in other for d in other):
                return False
    return True


def deinterleave(parts, q):
    rows = []
    for block in parts:
        sites = [4*b+i for b in block for i in range(4)]
        index = {s: i for i, s in enumerate(sites)}
        rows.append(tuple(index[q[s]] for s in sites))
    return rows


def eligible_atoms(n):
    r, t = fixed_prefixes(n)
    count = 0
    for q in permutations(range(4*n)):
        if len(quartet_parts(q)) != 1:
            continue
        u = compose(q, t)
        if len(quartet_parts(u)) != 1:
            continue
        owner = {i: j for j, orbit in enumerate(cycles(u)) for i in orbit}
        if not all(any(owner[4*i+3] == owner[4*i+k] for k in range(3)) for i in range(n)):
            continue
        if planar(r, q) and planar(t, q) and native_passes(q):
            count += 1
    return count


def write_one(q):
    n = len(q)//4
    _, t = fixed_prefixes(n)
    g = compose(t, q)
    y = inverse(q)[4*n-1]
    face = next(c for c in cycles(g) if y in c)
    counts = []
    for x in face:
        out = list(q) + list(range(4*n, 4*n+4))
        out[x], out[4*n] = out[4*n], out[x]
        assert native_passes(tuple(out)) == native_passes(q)
        longer = compose(fixed_prefixes(n+1)[1], out)
        counts.append(len(next(c for c in cycles(longer) if 4*n+3 in c)))
    assert sorted(counts) == list(range(2, len(face)+2))


def check_many_ports(atoms):
    n = 5
    _, small_t = fixed_prefixes(1)
    rows, ports = [], []
    for q in atoms:
        through_cut = next(b for b in cycles(compose(small_t, q)) if small_t[3] in b)
        choices = [i for i in range(3) if small_t[i] in through_cut]
        if choices:
            rows.append(q)
            ports.append(4*(len(rows)-1)+choices[0])
        if len(rows) == n:
            break
    assert len(rows) == n
    locals_row = interleave(tuple((i,) for i in range(n)), rows)
    gamma = tuple(range(1, n)) + (0,)
    count = 0
    for sigma in permutations(range(n)):
        switch = list(range(4*n))
        for i, j in enumerate(sigma):
            switch[ports[i]] = ports[j]
        should_pass = len(cycles(sigma)) + len(cycles(compose(gamma, sigma))) == n+1
        assert native_passes(compose(switch, locals_row)) == should_pass
        count += should_pass
    assert count == 42


def main():
    atoms = [q for q in permutations(range(4)) if native_passes(q)]
    assert len(atoms) == 17
    check_many_ports(atoms)
    assert (eligible_atoms(1), eligible_atoms(2)) == (12, 634)
    for q in permutations(range(4)):
        write_one(q)
    parts = ((0,), (1,))
    pairs = set()
    for a, b in product(atoms, repeat=2):
        result = join(parts, (a, b))
        assert native_passes(result)
        pairs.add(result)
    assert len(pairs) == 289
    t_pair = fixed_prefixes(2)[1]
    right_multiplier = compose(t_split(parts), inverse(t_pair))
    right = {compose(interleave(parts, inp), right_multiplier) for inp in product(atoms, repeat=2)}
    assert len(right) == 289 and len(right & pairs) == 25
    assert all(native_passes(q) for q in right)
    for rows in ((next(iter(pairs)), atoms[0]), (next(iter(pairs)), atoms[-1])):
        for pi in (((0, 1), (2,)), ((0, 2), (1,))):
            t_three = fixed_prefixes(3)[1]
            q_three = compose(interleave(pi, rows), compose(t_split(pi), inverse(t_three)))
            assert native_passes(q_three) and len(quartet_parts(compose(t_three, q_three))) > 1
    identity = tuple(range(4))
    singletons = tuple((i,) for i in range(4))
    joined = join(singletons, [identity]*4)
    _, t = fixed_prefixes(4)
    u = compose(t, joined)
    count = 0
    for pi in partitions(4):
        if not noncrossing(pi):
            continue
        old = compose(inverse(t_split(pi)), u)
        rows = deinterleave(pi, old)
        assert set(pi) == quartet_parts(old)
        assert all(native_passes(q) for q in rows)
        assert join(pi, rows) == joined
        count += 1
    assert count == 14
    r2 = next(q for q in permutations(range(8))
              if len(quartet_parts(q)) == 1
              and len(quartet_parts(compose(fixed_prefixes(2)[1], q))) == 1
              and native_passes(q))
    for pi in (((0, 1), (2, 3)), ((0, 3), (1, 2))):
        output = join(pi, [r2, r2])
        assert native_passes(output)
        dual = compose(t, output)
        assert quartet_parts(dual) == set(pi)
        assert deinterleave(pi, compose(inverse(t_split(pi)), dual)) == [r2, r2]
    print("289 distinct two-quartet outputs, 14 inverses of one four-quartet row, two uniquely decoded joins.")


if __name__ == "__main__":
    main()
