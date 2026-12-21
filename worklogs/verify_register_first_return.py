"""Compare first returns with the original stabilizer presentation."""

from itertools import permutations
from random import Random

from verify_all_commuting_registers import HORIZONTAL, H, K, R, based, invariants
from verify_cross_cycle_label_exchanges import smith
from verify_fixed_coset_joins import first
from verify_residue_complements import clock, cycles, inv, mul
from verify_simultaneous_forest import orbits

WORDS = [(2, 3, -2, -3), HORIZONTAL, R, H, K]
S3 = tuple(permutations(range(3)))


def evaluation(row, x):
    out = S3[0]
    for i in row:
        out = mul(out, x[i] if i > 0 else inv(x[-i]))
    return out


def hom(n, rows, x):
    todo = []
    for row in rows:
        left = [i for i, j in enumerate(row) if abs(j) not in x]
        if not left:
            if evaluation(row, x) != S3[0]:
                return 0
        elif len(left) == 1:
            i = left[0]
            prod = evaluation(row[i + 1 :] + row[:i], x)
            x[abs(row[i])] = prod if row[i] < 0 else inv(prod)
        else:
            todo.append(row)
    if not todo:
        return 6 ** (n - len(x))
    if len(todo) < len(rows):
        return hom(n, todo, x)
    name = abs(next(i for i in min(todo, key=len) if abs(i) not in x))
    return sum(hom(n, todo, {**x, name: g}) for g in S3)


def group(r, s, v, nonabelian):
    n = len(r)
    rows = based((r, s, v), WORDS)
    return invariants(3 * n, rows), hom(3 * n, rows, {}) if nonabelian else 1


def check(h, w, s, seen):
    m = len(h)
    assert mul(h, s) == mul(s, h)
    r = mul(inv(s), w)
    v = mul(h, s)
    hword = mul(v, r, s)
    k = mul(hword, r)
    comp = orbits(h, w)
    bad = {comp[i] for i in range(m) if k[i] != i}
    a = tuple(i for i in range(m) if comp[i] in bad)
    if len(a) == m:
        return
    nonab = m <= 8
    if nonab:
        seen.add("S3")
    full, num = group(r, s, v, nonab)
    hs = cycles(h)
    vertex = {i: j for j, row in enumerate(hs) for i in row}
    marks = {vertex[i] for i in a}
    ss = tuple(vertex[s[row[0]]] for row in hs)
    j = tuple(i if i in marks else vertex[w[row[0]]] for i, row in enumerate(hs))
    rr = mul(inv(ss), j)
    pairs = sum(i < b for i, b in enumerate(j))
    terms = [2 for i, b in enumerate(j) if i == b and i not in marks]
    c0 = 0
    for row in cycles(rr):
        if marks.intersection(row):
            continue
        c0 += 1
        steps = [len(c) // len(row) for c in cycles(r) if vertex[c[0]] in row]
        assert len(set(steps)) == 1
        terms.append(steps[0])

    def shorten(i):
        i = inv(s)[i]
        while i not in a:
            i = r[i]
        return a.index(i)

    short = inv(tuple(map(shorten, a)))
    hh, ww = first(h, a), first(w, a)
    assert mul(hh, short) == mul(short, hh)
    rstar = mul(inv(short), ww)
    assert first(r, a) == rstar
    assert first(hword, a) == mul(hh, short, rstar, short)
    idx = orbits(hh, short, ww) if a else ()
    gap = pairs + 1 - len(set(idx)) - c0
    assert gap >= 0
    if gap:
        seen.add("free")
    if len(set(idx)) > 1:
        seen.add("several")
    if a:
        seen.add("mixed")
    if any(i > 2 for i in terms):
        seen.add("torsion")
    size = gap
    expected = 6**gap if nonab else 1
    if nonab:
        for d in terms:
            expected *= sum(evaluation([1] * d, {1: g}) == S3[0] for g in S3)
    for name in set(idx):
        sites = tuple(i for i, t in enumerate(idx) if t == name)
        (free, diag), count = group(
            first(rstar, sites),
            first(short, sites),
            first(mul(hh, short), sites),
            nonab,
        )
        size += free
        terms.extend(diag)
        expected *= count
    diag = (
        smith(
            [[x * int(i == j) for i, x in enumerate(terms)] for j in range(len(terms))]
        )
        if terms
        else []
    )
    assert (size, [i for i in diag if i > 1]) == full
    assert expected == num


def main():
    rng = Random(9146)
    seen = set()
    check(tuple(range(8)), (1, 2, 0, 7, 5, 6, 4, 3), clock(8), seen)
    check(mul(inv(clock(5)), inv(clock(5))), clock(5), tuple(range(5)), seen)
    for n in range(1, 11):
        one = tuple(range(n))
        for _ in range(22):
            w = tuple(rng.sample(one, n))
            h = rng.choice((one, inv(mul(w, w)), mul(w, w)))
            s = clock(n) if h == one else rng.choice((h, inv(h), one))
            if len(set(orbits(h, w, s))) == 1:
                check(h, w, s, seen)
    assert seen == {"S3", "free", "torsion", "mixed", "several"}, seen
    print(
        "Verified first returns, integral abelianizations and homomorphism counts into S3."
    )


if __name__ == "__main__":
    main()
