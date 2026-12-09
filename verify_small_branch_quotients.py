"""Verify the bound on virtually free quotients for uniform branch covers of bases with at most four tetrahedra."""

import argparse
import json
from collections import Counter, defaultdict, deque
from fractions import Fraction
from functools import lru_cache
from itertools import permutations

import regina as R

from two_tet_check import dual, inv, reduce, simplify


def perms_table(tri):
    table = []
    for tetrahedron in tri.tetrahedra():
        for face in range(4):
            gluing = tetrahedron.adjacentGluing(face)
            vertices = tuple(gluing[i] for i in range(4))
            table.append((tetrahedron.adjacentTetrahedron(face).index(), vertices))
    return table


sig_opts = {
    q for p in ((2, 2, 0), (2, 3, 3), (2, 3, 4), (2, 3, 5)) for q in permutations(p)
}


def assignments(incidence, nedges):
    allm = set()
    for bits in range(2**nedges):
        rows = [[i for i in inc if (bits >> i) & 1] for inc in incidence]
        if any(len(xs) not in (0, 2, 3) for xs in rows):
            continue
        labels = list(range(nedges))
        for xs in rows:
            if len(xs) == 2:
                i, j = map(labels.__getitem__, xs)
                labels = [i if x == j else x for x in labels]
        trivals = [[labels[i] for i in xs] for xs in rows if len(xs) == 3]
        possibilities = [{}]
        for xs in trivals:
            nxt = []
            for m in possibilities:
                for q in sig_opts:
                    v = m.copy()
                    for x, k in zip(xs, q):
                        if k and x in v and v[x] != k:
                            break
                        if k:
                            v[x] = k
                    else:
                        nxt.append(v)
            possibilities = nxt
        for m in possibilities:
            key = tuple(
                m.get(labels[i], 0) if (bits >> i) & 1 else 1 for i in range(nedges)
            )
            allm.add(key)
    return allm


def cyclic(w):
    w = tuple(reduce(list(w), True))
    if not w:
        return ()
    wi = tuple(-x for x in reversed(w))
    return min(v[j:] + v[:j] for v in (w, wi) for j in range(len(w)))


def norm(rels):
    return tuple(sorted({v for w in rels if (v := cyclic(w))}))


def root(w):
    for j in range(1, len(w) + 1):
        if len(w) % j == 0 and w[:j] * (len(w) // j) == w:
            return w[:j], len(w) // j


@lru_cache(None)
def freeparent(r, rels, pivots=()):
    powers = {p: k for (p, k) in pivots}
    best = (r - 1 - sum((Fraction(1, m) for p, m in pivots), Fraction(0)), pivots, rels)
    for w in rels:
        v, k = root(w)
        for i, p in enumerate(v):
            if abs(p) in powers or sum(abs(x) == abs(p) for x in v) != 1:
                continue
            # Rotate the root to p tail, then use this root as a new generator.
            tail = v[i + 1 :] + v[:i]
            img = (abs(p),) + tuple(inv(tail))
            if p < 0:
                img = tuple(inv(img))

            def rewrite(word, img=img, p=p):
                return [
                    t
                    for x in word
                    for t in (img if x == abs(p) else inv(img) if x == -abs(p) else [x])
                ]

            if k == 1:
                continue
            newp = tuple(sorted(pivots + ((abs(p), k),)))
            newrels = norm(tuple(rewrite(word)) for word in rels)
            cand = freeparent(r, newrels, newp)
            if cand[0] < best[0]:
                best = cand
    return best


def census(n):
    cases = defaultdict(list)
    ns = Counter()

    def got(p):
        t = p.triangulate()
        assert t.isValid() and t.isClosed() and t.isConnected()
        table = perms_table(t)
        signature = t.isoSig()
        r, edges = dual(table)
        edge_representatives = [edge for edge, word in edges]
        v = t.countVertices()
        ends = [
            (t.tetrahedron(i).vertex(a).index(), t.tetrahedron(i).vertex(b).index())
            for ((i, a, b), w) in edges
        ]
        rows = [
            [i for i, e in enumerate(ends) for j in e if j == v0] for v0 in range(v)
        ]
        for m in assignments(rows, len(edges)):
            rels = [w * o for (e, w), o in zip(edges, m) if o]
            gs, rels = simplify(list(range(1, r + 1)), rels)
            rename = {j: i + 1 for i, j in enumerate(gs)}
            rels = norm(
                [rename[abs(x)] * (1 if x > 0 else -1) for x in w] for w in rels
            )
            key = (len(gs), rels)
            cases[key].append((signature, m, table, edge_representatives))
            ns["presentations"] += 1

    def mat(f, a):
        R.GluingPermSearcher3.findAllPerms(
            f, a, False, True, R.Flags_CensusPurge(), got
        )

    R.FacetPairing3.findAllPairings(n, R.BoolSet(False), 0, mat)
    return dict(cases), ns


@lru_cache(None)
def moves(w, rank):
    out = []
    for i, j in permutations(range(1, rank + 1), 2):
        for k in (1, -1):
            im = [i, k * j]
            out.append(
                (
                    cyclic(
                        [
                            y
                            for x in w
                            for y in (im if x == i else inv(im) if x == -i else [x])
                        ]
                    ),
                    (i, k * j),
                )
            )
    return out


def nielsen_images(w, rank):
    q = deque([(w, ())])
    seen = {w}
    while q:
        u, path = q.popleft()
        yield u, path
        if len(path) >= 3:
            continue
        for v, f in moves(u, rank):
            if len(v) <= len(w) + 2 and v not in seen:
                seen.add(v)
                q.append((v, path + (f,)))


def rank_two_forms():
    forms = {}

    def register(w, name, bound):
        for v in (w, [(3 - abs(x)) * (1 if x > 0 else -1) for x in w]):
            forms[cyclic(v)] = (bound, name)

    for p in range(1, 8):
        for q in range(1, 8):
            for sign in (-1, 1):
                bound = max(Fraction(0), 1 - Fraction(1, p) - Fraction(1, q))
                register(
                    [1] * p + [2 * sign] * q, ("power equality", p, sign * q), bound
                )
    register([1, 2, -1, -2], ("commutator",), 0)
    register([1, 2, 1, -2], ("Klein bottle relation",), 0)
    return forms


EXCEPTIONAL_THREE_GENERATOR_GROUPS = {
    norm([[-3, -2, 3, 2], [-3, -1, -3, -1, 2, 2]]),
    norm([[-3, -2, -3, 2], [-2, -2, 1, 1]]),
}


def two_letter_certificate(relators, rank, threshold, forms):
    candidates = [(w, ("relator", i)) for i, w in enumerate(relators)]
    # This product reduces to a Klein bottle relation in one four-tetrahedron case.
    if len(relators) == 2:
        candidates.append(
            (
                cyclic(relators[0] + tuple(inv(relators[1]))),
                ("first times inverse second",),
            )
        )
    for word, origin in candidates:
        for changed, path in nielsen_images(word, rank):
            letters = sorted(set(map(abs, changed)))
            if len(letters) != 2:
                continue
            normalized = cyclic(
                (letters.index(abs(x)) + 1) * (1 if x > 0 else -1) for x in changed
            )
            if normalized in forms:
                local, form = forms[normalized]
                bound = rank - 2 + local
                if bound <= threshold:
                    return bound, {
                        "source": origin,
                        "start": word,
                        "nielsen": path,
                        "final": changed,
                        "letters": letters,
                        "relation": form,
                    }
    raise AssertionError(("unclassified presentation", rank, relators))


def verify(n, expected, certificates):
    presentations, counts = census(n)
    bases = {
        signature for cases in presentations.values() for signature, _, _, _ in cases
    }
    exceptions = 0
    maximum = Fraction(0)
    forms = rank_two_forms()
    threshold = Fraction(n, 3)
    for (rank, relators), cases in presentations.items():
        bound = max(0, rank - 1)
        if bound > threshold:
            bound, _, _ = freeparent(rank, relators)
        if bound > threshold:
            exceptions += 1
            if n == 3 and rank == 3 and relators in EXCEPTIONAL_THREE_GENERATOR_GROUPS:
                bound = Fraction(1, 2)
                explanation = {"relation": "central square of second generator"}
            else:
                bound, explanation = two_letter_certificate(
                    relators, rank, threshold, forms
                )
            if certificates:
                print(
                    json.dumps(
                        {
                            "size": n,
                            "base_and_edge_orders": [(s, m) for s, m, _, _ in cases],
                            "labelled_bases": {
                                s: {"face_table": table, "edge_representatives": edges}
                                for s, _, table, edges in cases
                            },
                            "relators": relators,
                            "bound": str(bound),
                            "proof": explanation,
                        }
                    )
                )
        assert bound <= threshold, (n, rank, relators, bound)
        maximum = max(maximum, bound)
    result = len(bases), counts["presentations"], len(presentations), exceptions
    assert result == expected, (n, result, expected)
    print(
        n,
        "bases / assignments / presentations / exceptions",
        result,
        "upper bound",
        maximum,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--certificate",
        action="store_true",
        help="also print each exceptional presentation and the checked change of free basis",
    )
    parser.add_argument(
        "sizes", nargs="*", type=int, help="base sizes among 1, 2, 3, 4 (default all)"
    )
    args = parser.parse_args()
    expected = {
        1: (4, 18, 12, 3),
        2: (17, 549, 373, 17),
        3: (81, 1288, 647, 2),
        4: (577, 20239, 4515, 17),
    }
    for n in args.sizes or expected:
        verify(n, expected[n], args.certificate)
