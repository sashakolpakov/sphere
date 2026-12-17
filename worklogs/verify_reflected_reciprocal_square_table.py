"""A shore-exchanging native involution for an arbitrary reciprocal packet stock."""

from collections import defaultdict

from verify_reciprocal_private_centre_table import pairings
from verify_pooled_square_wheel import link_genera


def reflected_table(partner):
    n = len(partner)
    if n == 0 or any(s == r or not 0 <= s < n or partner[s] != r
                     for r, s in enumerate(partner)):
        raise ValueError("expected a nonempty fixed-point-free involution")
    width = 2 * n
    a, b, labels, image_sites = [], [], [], []
    addresses, occurrences = {}, defaultdict(list)

    def row(key, vertices, image_key, image_slots):
        size, start = len(vertices), len(a)
        for j, label in enumerate(vertices):
            a.append(start + (j ^ 1))
            b.append(start + (j + (1 if j % 2 else -1)) % size)
            labels.append(label)
            image_sites.append((image_key, image_slots[j]))
            addresses[key, j] = start + j
            occurrences[label].append(start + j)

    for i in range(width):
        k, odd = divmod(i, 2)
        j = 2 * partner[k] + 1 if odd else i
        for end in (0, 1):
            ref = ("O", k) if odd else ("P", i + end)
            row(("square", i, end), (("L", (i + end) % width), ("U", i),
                                     ("V", (j + end) % width), ref),
                ("square", j, end), (2, 1, 0, 3))
    for k, s in enumerate(partner):
        i = 2 * k + 1
        row(("internal", k), (("P", i), ("P", (i + 1) % width)),
            ("internal", k), (0, 1))
        row(("return", k), (("U", i), ("O", k)), ("return", s), (0, 1))
        row(("odd", k), (("L", i), ("V", 2 * s + 1)), ("odd", s), (1, 0))
    f = [addresses[item] for item in image_sites]
    c = [None] * len(a)
    for (role, index), darts in occurrences.items():
        image_role, image_index = labels[f[darts[0]]]
        if role == "V" or (role in ("U", "O") and image_index < index):
            continue
        if role == "L" and index % 2 and partner[index // 2] < index // 2:
            darts = darts[::-1]
        for d, e in zip(darts, darts[1:] + darts[:1]):
            c[d] = e
            c[f[e]] = f[d]
        assert all(labels[f[d]] == (image_role, image_index) for d in darts)
    for d in range(len(a)):
        assert f[f[d]] == d and f[a[d]] == b[f[d]] and c[f[c[d]]] == f[d]
    return a, b, c


if __name__ == "__main__":
    count = 0
    for n in (2, 4, 6, 8):
        for mapping in pairings(list(range(n))):
            a, b, c = reflected_table(tuple(mapping[k] for k in range(n)))
            for x, y in ((a, b), (a, c), (b, c)):
                assert all(g == 0 for g in link_genera(x, y))
            count += 1
    print(f"Verified both shore identities and all three ordinary links on {count} involutions.")
