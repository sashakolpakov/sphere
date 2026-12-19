"""Check the universal edge increments, the exact rank and the forest certificate."""

from itertools import combinations, permutations
from random import Random

from verify_complementary_matching_forests import number, orbit_labels
from verify_positive_tree_branch_extension import cycles, cyclic_word, inverse
from verify_seven_block_lifts import cancel, invword, mul
from verify_two_clock_cycle_flows import rank_mod


def incidence(first, second, *, signed):
    vertices = sorted(set(first) | set(second))
    rows = {v: [0] * len(first) for v in vertices}
    for j, (a, b) in enumerate(zip(first, second)):
        rows[a][j] += 1
        rows[b][j] += -1 if signed else 1
    return list(rows.values())


def coefficient_words(z, y, w, t):
    ti = inverse(t)
    increments = (
        (z, [(i + 1,) for i in range(len(z))]),
        (y, [(-1 - ti[j],) for j in range(len(z))]),
        (w, [(1 + ti[w[i]], 1 + i) for i in range(len(z))]),
    )
    for perm, step in increments:
        for cycle in cycles(perm):
            yield tuple(v for i in reversed(cycle) for v in step[i])


def select_columns(rows, cols):
    return [[row[j] for j in cols] for row in rows]


def forest_check(primal, face, other, p, *, exhaustive):
    n = len(face[0])
    dual_size = len(face) - 1
    primal_size = len(primal) - 1
    tested = 0
    for dual in combinations(range(n), dual_size):
        if rank_mod(select_columns(face, dual), p) != dual_size:
            continue
        others = tuple(i for i in range(n) if i not in dual)
        for tree in combinations(others, primal_size):
            if rank_mod(select_columns(primal, tree), p) == primal_size:
                rest = tuple(i for i in others if i not in tree)
                if rank_mod(select_columns(other, rest), p) == len(rest):
                    break
        else:
            raise AssertionError("No complementary primal tree and independent set")
        tested += 1
        if not exhaustive:
            break
    assert tested


def test(d, z, exhaustive):
    n = len(d)
    t = mul(d, z)
    y = mul(d, d, inverse(t))
    w = mul(inverse(y), z)
    if number(y, z) != 1 or sum(len(cycles(q)) for q in (y, z, w)) != n + 2:
        return False, False
    b = mul(inverse(z), d)
    assert mul(inverse(t), y, t) == b and mul(z, b) == d
    z_labels = orbit_labels(z)
    b_labels = [i + n for i in orbit_labels(b)]
    w_labels = orbit_labels(w)
    d_labels = orbit_labels(d)
    primal = incidence(z_labels, b_labels, signed=True)
    other = incidence(w_labels, [w_labels[j] for j in t], signed=False)
    dual = incidence(d_labels, [d_labels[j] for j in z], signed=True)
    periods = [
        [int(d_labels[i] == root) for i in range(n)] for root in sorted(set(d_labels))
    ]
    native = []
    for i in range(n):
        row = [0] * n
        row[i] += 1
        row[d[i]] += 1
        row[z[i]] -= 1
        native.append(row)
    # Arbitrary independent potential letters, followed by the face-constant specialization.
    x = [cancel((-1 - i, 1 + d[i])) for i in range(n)]
    e = [cancel((1 + z[i], -1 - i)) for i in range(n)]
    f = [cancel((1 + y[i], -1 - i)) for i in range(n)]
    for i in range(n):
        assert cyclic_word(x[i] + x[d[i]] + invword(x[z[i]])) == cyclic_word(
            e[i] + f[t[i]]
        )
    edges = [cancel((1 + d_labels[z[i]], -1 - d_labels[i])) for i in range(n)]
    for relation in coefficient_words(z, y, w, t):
        parts = [edges[v - 1] if v > 0 else invword(edges[-v - 1]) for v in relation]
        assert not cancel(tuple(letter for part in parts for letter in part))
    positive_genus = len(set(w_labels)) > len(set(d_labels))
    passed = False
    for p in (2, 3, 1009):
        assert (
            rank_mod(native + periods, p)
            == rank_mod(primal + other, p) + len(periods) - 1
        )
        if rank_mod(native, p) == n:
            if positive_genus or exhaustive:
                forest_check(primal, dual, other, p, exhaustive=exhaustive)
            passed = True
    return True, positive_genus and passed


def main():
    checked = positive = 0
    rng = Random(2026)
    for n in range(1, 9):
        if n <= 5:
            perms = list(permutations(range(n)))
            samples = ((d, z) for d in perms for z in perms)
        else:
            names = list(range(n))
            samples = (
                (tuple(rng.sample(names, n)), tuple(rng.sample(names, n)))
                for _ in range(400)
            )
        for d, z in samples:
            valid, high = test(d, z, exhaustive=n <= 4)
            checked += valid
            positive += high
    assert positive
    print(
        f"Checked {checked} admissible square actions, including {positive} positive-genus full-rank actions."
    )


if __name__ == "__main__":
    main()
