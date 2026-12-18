"""Compare the return-hyperplane test with signed chains of actual cyclic flag lifts."""

from itertools import product
from random import Random

from verify_projected_return_components import edge_rows, face_data, fixture_tables


def rank(vectors, prime):
    pivots = {}
    for row in vectors:
        z = list(row)
        for i in range(len(z)):
            a = z[i] % prime
            if not a:
                continue
            if i not in pivots:
                inv = pow(a, -1, prime)
                pivots[i] = [(x * inv) % prime for x in z]
                break
            z = [(x - a * y) % prime for x, y in zip(z, pivots[i])]
    return len(pivots)


def verify(words, rows, volt, p):
    r = len(volt)
    unbranched = [a for a in rows if sum(x * u for x, u in zip(a, volt)) % p == 0]
    if len(unbranched) == len(rows):
        return None

    def path(word, start):
        chain = [0] * (r * p)
        s = start
        for signed in word:
            i = abs(signed) - 1
            if signed < 0:
                s = (s - volt[i]) % p
            chain[i * p + s] += 1 if signed > 0 else -1
            if signed > 0:
                s = (s + volt[i]) % p
        return s, chain

    expanded = []
    for word in words:
        end, _ = path(word, 0)
        if end:
            tip, chain = path(word * p, 0)
            assert tip == 0
            expanded.append(chain)
        else:
            expanded.extend(path(word, s)[1] for s in range(p))

    t = next(i for i, v in enumerate(volt) if v)
    tree = {s * volt[t] % p: [t + 1] * s for s in range(p)}
    differences = []
    for i in range(r):
        for s in range(p):
            dest = (s + volt[i]) % p
            word = tree[s] + [i + 1] + [-n for n in reversed(tree[dest])]
            tip, c = path(word, 0)
            if not any(c):
                continue
            assert tip == 0
            differences.append([
                c[j * p + (k - 1) % p] - c[j * p + k]
                for j in range(r) for k in range(p)
            ])

    dim_cycles = p * (r - 1) + 1
    full = dim_cycles - rank(expanded, p)
    coinvariants = dim_cycles - rank(expanded + differences, p)
    assert coinvariants == r - 1 - rank(unbranched, p)
    assert (full == 0) == (coinvariants == 0)
    return full == 0


def run():
    random = Random(8115)
    trials = 0
    for name, table, expected, *extra in fixture_tables():
        mates, gens, labels = face_data(table, extra[0] if extra else ())
        r = len(gens)
        words = []
        for cycle in edge_rows(mates):
            row = []
            for flag in cycle:
                spot = flag[:2]
                if spot in labels:
                    j = labels[spot]
                    row.append((j + 1) * (1 if spot == gens[j][0] else -1))
            words.append(row)
        rows = [[w.count(i + 1) - w.count(-i - 1) for i in range(r)] for w in words]
        for p in (2, 3, 5):
            if p ** r <= 1000:
                chars = [v for v in product(range(p), repeat=r)
                         if next((a for a in v if a), 0) == 1]
            else:
                chars = [tuple(random.randrange(p) for _ in range(r)) for _ in range(18)]
            tests = [verify(words, rows, v, p) for v in chars if any(v)]
            trials += sum(x is not None for x in tests)
            if name.startswith("one-tetrahedron sphere"):
                assert tests.count(True) == 2
            if name.startswith("doubled tetrahedron"):
                assert tests.count(True) == 7  # K4 has four triangles and three four-cycles.
            if name.startswith("boundary of the 4-simplex") and p == 2:
                assert tests.count(True) == 37  # K5 has 10+15+12 simple cycles.
    print("Verified", trials, "branched characters against lifted homology and coinvariants.")


if __name__ == "__main__":
    run()
