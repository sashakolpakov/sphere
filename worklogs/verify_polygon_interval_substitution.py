"""Small certificates for interval substitution in the three-involution mother."""

from fractions import Fraction
from itertools import product

from verify_two_block_cubic_six_words import filled_group
from verify_two_cyclic_return_splittings import after, components, inverse, regina

PROBES = {
    "B": (0,),
    "R": (1, 0),
    "E": (2, 4, 0, 1, 3),
    "X": (3, 2, 0, 1),
    "D": (2, 0, 1),
}
TABLE = {
    "B": "11010",
    "R": "11100",
    "E": "01000",
    "X": "10000",
    "D": "00000",
}
EXTRA = (
    (1, 4, 5, 0, 3, 2),
    (3, 0, 5, 4, 1, 2),
    (3, 2, 5, 0, 1, 4),
    (3, 4, 1, 0, 5, 2),
    (3, 4, 5, 0, 1, 2),
    (3, 4, 5, 2, 1, 0),
    (4, 5, 0, 1, 2, 3),
    (5, 4, 3, 0, 1, 2),
)


def concat(left, right):
    return tuple(left) + tuple(len(left) + i for i in right)


def inflate(atom, gaps):
    assert len(atom) == len(gaps)
    result = ()
    sites = []
    for child in gaps:
        sites.append(len(result))
        result = concat(result + (-1,), child)
    result = list(result)
    for i, j in enumerate(atom):
        result[sites[i]] = sites[j]
    return tuple(result)


def atomic(row):
    n = len(row)
    for start in range(n):
        for size in range(1, n):
            if all((row[(start + i) % n] - start) % n < size for i in range(size)):
                return False
    return True


def passes(row):
    n = len(row)
    clock = list(range(1, n)) + [0]
    m = after(inverse(row), clock)
    # Chronological M,L^-1,M^-1,L has permutation L M^-1 L^-1 M.
    group = filled_group({"l": row, "m": m}, ("l", "m", "mLMl"))
    group.simplify()
    if not group.countGenerators():
        return True
    # A failed simplification alone never certifies a negative answer.
    assert not group.abelianisation().isTrivial(), (row, group)
    return False


def kind(row):
    signs = "".join(str(int(passes(concat(row, probe)))) for probe in PROBES.values())
    return next(key for key, val in TABLE.items() if signs == val)


def rotation_test(row, removed):
    """Test the rank-balanced subgraph without inserting any fixed sites."""
    n = len(row)
    m = after(inverse(row), list(range(1, n)) + [0])
    q = after(inverse(m), after(inverse(row), m))
    kept = sorted(set(range(n)) - removed)
    x, y, a = len(components(row)), len(components(m)), len(components(row, q))
    if len(removed) != y - x + a - 1:
        return False

    def skip(p):
        table = {}
        for i in kept:
            j = p[i]
            while j in removed:
                j = p[j]
            table[i] = kept.index(j)
        return [table[i] for i in kept]

    l0, q0 = skip(row), skip(q)
    isolated = sum(part <= removed for p in (row, q) for part in components(p))
    if len(components(l0, q0)) + isolated != a:
        return False
    if len(components(after(l0, q0))) + isolated != len(kept) - 2 * x + 2 * a:
        return False

    # Tree gauge on the incidence graph.
    left = {i: min(c) for c in components(row) for i in c}
    right = {i: n + min(c) for c in components(m) for i in c}
    partition = list(range(2 * n))
    f, rank = [], 0
    for i in range(n):
        u, v = partition[left[i]], partition[right[i]]
        if u == v:
            rank += 1
            f.append(rank)
        else:
            f.append(0)
            partition = [u if j == v else j for j in partition]
    assert rank == n - x - y + 1

    # Path labels from a root to each vertex of the retained bipartite graph.
    paths = {}
    edges = [(left[i], n + left[m[i]], [f[i], -f[m[i]]]) for i in kept]
    for start, _, _ in edges:
        if start in paths:
            continue
        paths[start] = []
        while True:
            size = len(paths)
            for u, v, w in edges:
                if u in paths and v not in paths:
                    paths[v] = paths[u] + w
                if v in paths and u not in paths:
                    paths[u] = paths[v] + [-j for j in reversed(w)]
            if len(paths) == size:
                break
    group = regina.GroupPresentation(rank)
    for u, v, w in edges:
        word = regina.GroupExpression()
        for j in paths[u] + w + [-j for j in reversed(paths[v])]:
            if j:
                word.addTermLast(abs(j) - 1, 1 if j > 0 else -1)
        group.addRelation(word)
    group.simplify()
    if group.countGenerators():
        assert not group.abelianisation().isTrivial()
        return False
    assert all(len(part & removed) <= 1 for part in components(m))
    return True


def verify_deletions(row):
    direct = witness = False
    for bits in product((0, 1), repeat=len(row)):
        augmented = inflate(row, [(0,) if bit else () for bit in bits])
        accepted = passes(augmented)
        certified = rotation_test(row, {i for i, bit in enumerate(bits) if bit})
        assert not certified or accepted
        direct |= accepted
        witness |= certified
    assert direct == witness


def certify():
    z = Fraction(100, 403)
    grid = 10**10

    def down(x):
        return Fraction((x * grid).__floor__(), grid)

    r, b = Fraction(1), Fraction(0)
    for step in range(1, 1001):
        assert z * (r + b) < 1
        h = z / (1 - z * b)
        s = z / (1 - z * (r + b)) + 8 * z**6 * r**5
        r, b = down(1 + (s - h) * r), down(h * r + (s + z**4 * r**3) * b)
        if z * (r + b) > 1:
            print("Strict divergence at", z, "after", step, "lower iterations.")
            return
    raise AssertionError("No certificate")


if __name__ == "__main__":
    for name, probe in PROBES.items():
        assert kind(probe) == name
    assert kind(()) == "R"
    assert kind(concat(PROBES["B"], PROBES["X"])) == "B"
    assert kind(concat(PROBES["X"], PROBES["B"])) == "B"
    assert atomic(PROBES["X"])
    assert len(set(EXTRA)) == 8
    for row in EXTRA:
        assert sorted(row) == list(range(6)) and row != (1, 2, 3, 4, 5, 0)
        assert atomic(row) and kind(row) == "R"
    for tag in "BRE":
        assert kind(inflate((1, 2, 0), (PROBES[tag], (), ()))) == "R"
    for length in range(1, 5):
        cycle = tuple(range(1, length)) + (0,)
        for tags in product("RB", repeat=length - 1):
            record = inflate(cycle, tuple(PROBES[t] for t in tags) + ((),))
            assert kind(record) == ("R" if "R" in tags else "B")
    print("Verified the join table, the wrapper, and the eight extra atoms.")
    for sample in (*PROBES.values(), *EXTRA, (1, 3, 0, 2)):
        verify_deletions(sample)
    print("Verified the deletion criterion against the full Schreier words.")
    certify()
