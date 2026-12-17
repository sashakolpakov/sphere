"""Native square/digon table, rooted rosters and fourth links for reciprocal pairs."""

from collections import defaultdict
from math import gcd

from verify_pooled_square_wheel import link_genera
from verify_split_reference_packet_wheel import PacketTable, check_planes


def reciprocal_table(partner):
    n = len(partner)
    width = 2 * n
    if n < 2 or any(s == r or not 0 <= s < n or partner[s] != r
                    for r, s in enumerate(partner)):
        raise ValueError("expected a nonempty fixed-point-free involution")
    a, b, labels, tags, rows = [], [], [], [], []
    occurrences = defaultdict(list)

    def polygon(row, row_tags):
        start = len(a)
        rows.append(row)
        for j, (label, tag) in enumerate(zip(row, row_tags, strict=True)):
            labels.append(label)
            tags.append(tag)
            occurrences[label].append(start + j)
            a.append(start + (j ^ 1))
            b.append(start + (j + (1 if j % 2 else -1)) % len(row))

    for i in range(width):
        k, odd = divmod(i, 2)
        j = 2 * partner[k] + 1 if odd else i
        for end in (0, 1):
            ref = ("O", k) if odd else ("P", i + end)
            polygon((("L", (i + end) % width), ("U", i),
                     ("V", (j + end) % width), ref), (f"{odd}{end}",) * 4)
    for e in range(0, width, 2):
        polygon((("U", e), ("U", (e + 2) % width)), ("N", "P"))
        polygon((("P", e + 1), ("P", (e + 2) % width)), ("C", "C"))
        polygon((("L", e + 1), ("U", e), ("V", (e + 2) % width),
                 ("T", e // 2)), ("X",) * 4)
    for k, s in enumerate(partner):
        if k < s:
            polygon((("P", 2*k + 1), ("P", 2*s + 1)), ("D", "D"))
            polygon((("T", k), ("T", s)), ("D", "D"))

    c = list(range(len(a)))
    rotations = {("U", 0): ("00", "01", "X", "N", "P"),
                 ("L", 1): ("01", "10", "X"),
                 ("V", 0): ("00", "X", "11"),
                 ("P", 1): ("01", "D", "C")}
    for (role, index), darts in occurrences.items():
        if len(darts) > 2:
            by_tag = {tags[d]: d for d in darts}
            darts = [by_tag[t] for t in rotations[role, index % 2]]
            assert len(darts) == len(by_tag)
        for d, e in zip(darts, darts[1:] + darts[:1]):
            c[d] = e
    return PacketTable(a, b, c, labels, tags, rows)


def fourth_bands(table):
    a, b, c = table.a, table.b, table.c
    size = len(a)
    inverse = [0] * size
    for d, target in enumerate(c):
        inverse[target] = d
    turn = [a[inverse[d]] for d in range(size)] + [size + c[b[d]] for d in range(size)]
    chamber = {}
    circuits = []
    for root in range(2*size):
        if root in chamber:
            continue
        circuit, d = [], root
        while d not in chamber:
            chamber[d] = len(circuits)
            circuit.append(d)
            d = turn[d]
        circuits.append(circuit)
    components = []
    seen = set()
    for i in range(len(circuits)):
        if i in seen:
            continue
        queue = [i]
        seen.add(i)
        for j in queue:
            for d in circuits[j]:
                k = chamber[(d + size) % (2 * size)]
                if k not in seen:
                    queue.append(k)
                    seen.add(k)
        components.append([circuits[k] for k in queue])
    return components


def peripheral_lattice(table, chambers, packet):
    """The two integer coordinates are O_packet and the common private T."""
    owner = {d: j for j, circuit in enumerate(chambers) for d in circuit}
    size = len(table.a)
    potential = {0: (0, 0)}
    queue, cycles = [0], []
    for i in queue:
        for d in chambers[i]:
            j = owner[(d + size) % (2 * size)]
            role, index = table.labels[d % size]
            o = int(role == "O" and index == packet)
            o -= int(role == "U" and index == 2 * packet + 1)
            t = int(role == "T")
            if role in ("V", "L") and not index % 2:
                t = 1 if role == "V" else -1
            sign = 1 if d >= size else -1
            x, y = potential[i]
            new = (x + sign * o, y + sign * t)
            if j not in potential:
                potential[j] = new
                queue.append(j)
            else:
                cycles.append((new[0] - potential[j][0], new[1] - potential[j][1]))
    index = 0
    for x, y in cycles:
        for u, v in cycles:
            index = gcd(index, x * v - y * u)
    return index


def pairings(sites):
    if not sites:
        yield {}
        return
    r, *rest = sites
    for s in rest:
        for partial in pairings([i for i in rest if i != s]):
            yield {**partial, r: s, s: r}


def verify(partner):
    n = len(partner)
    table = reciprocal_table(partner)
    check_planes(table)
    a, b, c = table.a, table.b, table.c
    genera = link_genera([a[t] for t in b], [a[t] for t in c])
    assert sorted(genera) == [0] + [1] * n + [n], genera
    systems = fourth_bands(table)
    torus_bands = [s for s in systems if len(s) == 6 and sum(map(len, s)) == 32]
    assert len(torus_bands) == n
    seen = []
    for chambers in torus_bands:
        occurrences = [table.labels[d % len(a)] for ch in chambers for d in ch]
        (packet,) = {i for role, i in occurrences if role == "O"}
        seen.append(packet)
        assert peripheral_lattice(table, chambers, packet) == 1
    assert sorted(seen) == list(range(n)), seen


if __name__ == "__main__":
    count = 0
    for n in (2, 4, 6, 8):
        for mapping in pairings(list(range(n))):
            verify(tuple(mapping[i] for i in range(n)))
            count += 1
    print(f"Verified both plane cut charts and the private torus sizes on {count} involutions.")
