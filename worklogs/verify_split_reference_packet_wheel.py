"""Build the two split-reference charts and trace their signed ordinary bands."""

from collections import defaultdict, deque
from dataclasses import dataclass
from itertools import permutations

from verify_pooled_square_wheel import link_genera


@dataclass
class PacketTable:
    a: list
    b: list
    c: list
    labels: list
    tags: list
    rows: list


def packet_table(order, rotations=None, flips=()):
    """The flips exchange the upper ends of selected odd squares."""
    n = len(order)
    if n < 2 or sorted(order) != list(range(n)):
        raise ValueError("expected a permutation of at least two packet indices")
    flips = set(flips)
    if not flips <= set(range(n)):
        raise ValueError("invalid upper end flip")

    a, b, labels, tags, rows = [], [], [], [], []
    occurrences = defaultdict(list)

    def polygon(vertices):
        start = len(labels)
        size = len(vertices)
        rows.append(tuple(x[0] for x in vertices))
        for j, (label, tag) in enumerate(vertices):
            occurrences[label].append(start + j)
            labels.append(label)
            tags.append(tag)
            a.append(start + (j ^ 1))
            b.append(start + ((j - 1) % size if j % 2 == 0 else (j + 1) % size))

    for i in range(2 * n):
        packet, odd = divmod(i, 2)
        j = 2 * order[packet] + 1 if odd else i
        for end in (0, 1):
            upper_end = 1 - end if odd and packet in flips else end
            reference = ("O", i) if odd else ("P", i + end)
            polygon([(("L", i + end), ""), (("U", i), "B" if end else "A"),
                     (("V", j + upper_end), "X" if odd else "E"), (reference, "")])
    for e in range(0, 2 * n - 2, 2):
        polygon([(("U", e), "D"), (("U", e + 2), "C")])
    for e in range(0, 2 * n - 2, 2):
        polygon([(("P", e + 1), ""), (("P", e + 2), "")])
    for e in range(0, 2 * n, 2):
        for end in (0, 1):
            polygon([(("V", e + end), "K"), (("U", e), "J" if end else "K")])

    overrides = rotations or {}
    c = list(range(len(a)))
    for (kind, i), darts in occurrences.items():
        if len(darts) > 2:
            if kind == "U":
                pattern = "AKCDJB"
            else:
                assert kind == "V"
                pattern = "EKX" if i % 2 else "EXK"
            pattern = overrides.get((kind, i), pattern)
            by_tag = {tags[d]: d for d in darts}
            assert len(by_tag) == len(darts)
            darts = [by_tag[tag] for tag in pattern if tag in by_tag]
            assert set(darts) == set(by_tag.values())
        for dart, successor in zip(darts, darts[1:] + darts[:1]):
            c[dart] = successor
    return PacketTable(a, b, c, labels, tags, rows)


def check_planes(table):
    assert all(g == 0 for g in link_genera(table.a, table.b))
    assert all(g == 0 for g in link_genera(table.a, table.c))
    assert all(g == 0 for g in link_genera(table.b, table.c))


def one_band_corridors(table):
    """Distances count single original corner turns and zero-band crossings."""
    a, b, c = table.a, table.b, table.c
    size = len(a)
    ci = [0] * size
    for source, target in enumerate(c):
        ci[target] = source
    turn = [a[ci[d]] for d in range(size)] + [size + c[b[d]] for d in range(size)]
    reverse = [0] * (2 * size)
    for source, target in enumerate(turn):
        reverse[target] = source
    letters = [i // 2 + 1 if i % 2 and kind in ("U", "O") else 0
               for kind, i in table.labels]

    def distance(source, target):
        queue = deque([(source, 0)])
        seen = {source}
        while queue:
            site, length = queue.popleft()
            if site == target:
                return length
            choices = [turn[site], reverse[site]]
            if letters[site % size] == 0:
                choices.append((site + size) % (2 * size))
            for other in choices:
                if other not in seen:
                    queue.append((other, length + 1))
                    seen.add(other)
        return None

    best = {}
    for dart, letter in enumerate(letters):
        if letter:
            length = distance(dart, dart + size)
            packet = letter - 1
            if length is not None and (packet not in best or length < best[packet]):
                best[packet] = length
    return best


FAR_ORDER = (3, 4, 5, 0, 1, 2)
FAR_ROTATIONS = {
    ("U", 0): "KAJBD", ("U", 2): "DJBAKC", ("U", 4): "CBJDAK",
    ("U", 6): "JCKADB", ("U", 8): "CDJBKA", ("U", 10): "AKCJB",
    ("V", 1): "KXE", ("V", 2): "EXK", ("V", 3): "EKX",
    ("V", 4): "XKE", ("V", 5): "XKE", ("V", 6): "EKX",
    ("V", 7): "KEX", ("V", 8): "KXE", ("V", 9): "EKX",
    ("V", 10): "KEX", ("V", 11): "KXE",
}


if __name__ == "__main__":
    count = 0
    for n in range(2, 7):
        for p in permutations(range(n)):
            check_planes(packet_table(p))
            count += 1
    far = packet_table(FAR_ORDER, FAR_ROTATIONS)
    check_planes(far)
    result = one_band_corridors(far)
    assert result == {0: 10, 1: 10, 2: 7, 4: 10, 5: 15}, result
    print(f"Checked {count} two-chart permutations. Six-packet distances {result}.")
