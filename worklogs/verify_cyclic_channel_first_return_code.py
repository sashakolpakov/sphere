"""Decode restrictions of cyclic-channel rows without packet names or gap lengths."""

from random import Random

from verify_active_wheel_sites import restricted
from verify_cyclic_channel_repair import on_cycle
from verify_tree_shore_positive_cycles import compose, inverse


def packet_coordinates(k, depth, rng):
    # Generate a random full packet order, then assign physical packet names
    # by the required order of the phase-zero returns.
    n = k*depth
    zero = sorted(i + k*rng.randrange(depth) for i in range(k))
    names = {z % k: -i % k for i, z in enumerate(zero)}
    phases = {z % k: z//k for z in zero}
    tape = tuple(names[j % k]*depth + (j//k - phases[j % k]) % depth
                 for j in range(n))
    diagonal = tuple((i+n) % (2*n) for i in range(2*n))
    g = on_cycle(2*n, [i*depth for i in [0] + list(reversed(range(1, k)))])
    a = compose(diagonal, g)
    f = on_cycle(2*n, range(n))
    for i in range(k):
        base = n+i*depth
        f = compose(f, on_cycle(2*n, reversed(range(base, base+depth))))
    s = list(range(2*n))
    for j, root in enumerate(tape):
        private = n + tape[(j+1) % n]
        s[root], s[private] = private, root
    s = tuple(s)
    u = rng.randrange(k)*depth
    repair = (u, f[s[u]], s[u])
    return tape, (compose(inverse(a), s), s, compose(f, s)), repair, set(zero)


def encode(k, tape, zero, keep, switch):
    n = len(tape)
    back = inverse(tape)
    marked = set(keep).union(switch)
    coords = sorted({back[site % n] for site in marked})
    shifts = (0, 1, 1-k, k-1)
    copies = [sorted((x+s) % n for x in coords) for s in shifts]
    order = sorted(set().union(*copies))
    code = []
    reading = []
    for x in order:
        roles = []
        if x in coords:
            for bank in range(2):
                site = tape[x] + bank*n
                if site in marked:
                    roles.append((bank, site in keep,
                                  switch.index(site) if site in switch else None))
                    reading.append(site)
        code.append((tuple(x in copy for copy in copies), x in zero, roles))
    offsets = [copy.index((coords[0]+shift) % n) for copy, shift in zip(copies, shifts)]
    roots = [x for x in coords if tape[x] in marked]
    breaks = []
    for i, x in enumerate(roots):
        y = roots[(i+1) % len(roots)]
        distance = (y-x) % n or n
        breaks.append(any(0 < ((z-x) % n or n) <= distance for z in zero))
    return (code, offsets, breaks), [site for site in reading if site in keep]


def decode(word):
    code, offsets, breaks = word
    copies = [[i for i, (flags, _, _) in enumerate(code) if flags[j]] for j in range(4)]
    translation = [dict(zip(copies[0], copy[start:] + copy[:start]))
                   for copy, start in zip(copies, offsets)]
    zero = {i for i, (_, yes, _) in enumerate(code) if yes}
    root, private = {}, {}
    retain = []
    repair = {}
    m = 0
    for i, (_, _, roles) in enumerate(code):
        for bank, keep, label in roles:
            (root if bank == 0 else private)[i] = m
            if keep:
                retain.append(m)
            if label is not None:
                repair[label] = m
            m += 1
    b = list(range(m))
    roots = list(root)
    for j, x in enumerate(roots):
        i = j
        if breaks[j]:
            while not breaks[(i-1) % len(roots)]:
                i = (i-1) % len(roots)
        else:
            i = (i+1) % len(roots)
        b[root[x]] = root[roots[i]]
    privates = list(private.values())
    for j, y in enumerate(privates):
        b[y] = privates[j-1]
    s = list(range(m))
    f_s = list(range(m))
    for x, i in root.items():
        y = translation[1][x]
        if y in private:
            j = private[y]
            s[i], s[j] = j, i
        y = translation[2][x]
        if x not in zero and y in private:
            j = private[y]
            f_s[i], f_s[j] = j, i
    long = [(x, 0, i) for x, i in root.items() if x in zero]
    for y, j in private.items():
        key = translation[3][y]
        if key in zero:
            long.append((key, 1, j))
    seq = [j for _, _, j in sorted(long, key=lambda u: (-u[0], u[1]))]
    for j, to in zip(seq, seq[1:]+seq[:1]):
        f_s[j] = to
    tau = on_cycle(m, [repair[j] for j in sorted(repair)])
    return tuple(restricted(compose(row, tau), retain) for row in (b, s, f_s))


def verify():
    rng = Random(7145)
    count = repaired = 0
    for k in range(2, 14):
        for depth in range(2, k+1):
            tape, rows, repair, zero = packet_coordinates(k, depth, rng)
            size = len(rows[0])
            for length in {1, 2, k, 2*k, rng.randint(1, size), size}:
                for switch in ((), repair):
                    keep = set(rng.sample(range(size), length))
                    code, names = encode(k, tape, zero, keep, switch)
                    tau = on_cycle(size, switch)
                    actual = tuple(restricted(compose(row, tau), names) for row in rows)
                    assert actual == decode(code)
                    count += 1
                    repaired += bool(switch)
    print(f"{count} full or partial triples decoded; {repaired} after the three-site repair.")


if __name__ == "__main__":
    verify()
