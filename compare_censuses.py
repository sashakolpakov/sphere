"""Compare each oriented face-pairing fibre to a direct cusp completion count."""
import sys

from dessin_census import completion_counts
from face_pairing_census import enumerate_size


def compare(n):
    fibres = enumerate_size(n)
    for code, expected in fibres.items():
        # Decode BFS labels and reindex each triangle as a consecutive triple.
        b, t = code[::2], code[1::2]
        order = [x for x in range(len(b)) if min(x, b[x], b[b[x]]) == x]
        order = [y for x in order for y in (x, b[x], b[b[x]])]
        label = {x: i for i, x in enumerate(order)}
        gluing = tuple(label[t[x]] for x in order)
        _, actual = completion_counts(gluing)
        if actual != expected:
            raise AssertionError((n, code, expected, actual))
    print(f"Compared all {len(fibres)} nonempty oriented fibres, N={n}.")


if __name__ == "__main__":
    for size in map(int, sys.argv[1:] or ["1", "2", "3"]):
        compare(size)
