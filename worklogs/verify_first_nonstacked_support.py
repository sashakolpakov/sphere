"""Check the coefficient and overlap counts for rooted, balanced C4*C6 supports."""

from itertools import combinations, permutations, product


ROOT = (0, 0, 0, 0)


def supports(n):
    """Generate labelled supports through ROOT as sets of tetrahedra."""
    labels = range(1, n)
    for i, j in combinations(range(4), 2):
        class_sizes = [3 if c in (i, j) else 2 for c in range(4)]
        for extras in product(*(combinations(labels, size - 1) for size in class_sizes)):
            classes = [(0, *extra) for extra in extras]
            for matching in permutations(classes[j]):
                if matching[0] == 0:
                    continue
                missing_edges = set(zip(classes[i], matching, strict=True))
                yield frozenset(
                    tet for tet in product(*classes) if (tet[i], tet[j]) not in missing_edges
                )


def verify():
    for n in (3, 4):
        seen = set()
        for support in supports(n):
            assert ROOT in support and len(support) == 24 and support not in seen
            seen.add(support)
        assert len(seen) == 6 * (n - 1) ** 4 * (n - 2) ** 2
        print(f"{n} labels per colour: {len(seen)} distinct rooted supports")

    support = next(supports(3))
    off_root = sorted({(c, val) for tet in support for c, val in enumerate(tet) if val})
    least = []
    for q in range(len(off_root) + 1):
        least.append(min(
            sum(any(tet[c] == value for c, value in new) for tet in support)
            for new in combinations(off_root, q)
        ))
    assert least == [0, 8, 12, 16, 20, 22, 23]
    print(f"Minimum new tetrahedra by number of new labels: {least}")


if __name__ == "__main__":
    verify()
