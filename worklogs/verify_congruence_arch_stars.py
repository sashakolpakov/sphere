"""Check the modular maximal-shore inverse on nonclean, previously assembled centres."""

from itertools import combinations
from random import Random

from verify_mixed_size_arch_stars import (
    ORDERS,
    Example3,
    Triangulation3,
    components_after,
    dual,
    make_star,
    strip_arch,
)


def fold_cuts(tri):
    graph = dual(tri)
    folds = [i for i, row in graph.items() if i in row]
    cuts = {}
    for i, j in combinations(folds, 2):
        components = components_after(graph, i, j)
        if len(components) == 2:
            cuts[frozenset((i, j))] = [frozenset(part) for part in components]
    return cuts


def has_fold_to_fold_bond(tri):
    graph = dual(tri)
    return any(
        i in row and any(j != i and j in graph[j] for j in row)
        for i, row in graph.items()
    )


def maximal(cuts):
    return {
        pair: shore
        for pair, shore in cuts.items()
        if not any(shore < other for other in cuts.values())
    }


def check(centre, leaves, rng, twist, *, mode="any", first_face=None):
    modulus = centre.size() + 10
    assert all((leaf.size() + 10) % modulus == 0 for leaf in leaves)
    assert fold_cuts(centre)
    tri, before, truth = make_star(centre, leaves, rng, twist, mode, first_face)
    rename = tri.randomiseLabelling(False)
    truth = {
        frozenset(rename.simpImage(i) for i in pair): frozenset(
            rename.simpImage(i) for i in shore
        )
        for pair, shore in truth.items()
    }
    cuts = fold_cuts(tri)
    unfiltered_failures = discarded = nested = 0
    for root_id in range(centre.size()):
        root = rename.simpImage(root_id)
        away = {
            pair: next(part for part in parts if root not in part)
            for pair, parts in cuts.items()
            if root not in pair
        }
        filtered = {
            pair: part for pair, part in away.items() if (len(part) + 6) % modulus == 0
        }
        assert maximal(filtered) == truth
        discarded += len(away) - len(filtered)
        nested += len(filtered) - len(truth)
        unfiltered_failures += maximal(away) != truth
    for i in sorted(set().union(*truth), reverse=True):
        strip_arch(tri, i)
    assert tri.isoSig() == before
    return centre.size(), discarded, nested, unfiltered_failures


def main():
    rng = Random(1309)
    tiny, two = Example3.threeSphere(), Example3.bingsHouse()
    four = Triangulation3.fromIsoSig("eLAkabcddbcgaf")
    small, _, _ = make_star(tiny, [tiny], rng, ORDERS[0])
    assert small.size() == 12
    large_small_leaf, _, _ = make_star(small, [small], rng, ORDERS[0], "any")
    assert large_small_leaf.size() == 34

    for _ in range(30):
        mixed, _, _ = make_star(two, [tiny, four], rng, ORDERS[1])
        if has_fold_to_fold_bond(mixed):
            break
    assert mixed.size() == 27 and has_fold_to_fold_bond(mixed)
    large_mixed_leaf, _, _ = make_star(mixed, [mixed], rng, ORDERS[0], "exposed")
    assert large_mixed_leaf.size() == 64
    totals = [0] * 4
    cases = 0
    for f in range(small.countTriangles()):
        result = check(
            small, [large_small_leaf, small], rng, ORDERS[f % len(ORDERS)], first_face=f
        )
        totals = [a + b for a, b in zip(totals, result, strict=True)]
        cases += 1
    for twist in ORDERS:
        result = check(
            mixed, [large_mixed_leaf, mixed, mixed], rng, twist, mode="exposed"
        )
        totals = [a + b for a, b in zip(totals, result, strict=True)]
        cases += 1
    roots, discarded, nested, failures = totals
    assert discarded and failures
    print(
        f"{cases} native stars, {roots} original root chambers; "
        f"{discarded} noncongruent shores discarded, {nested} congruent nested "
        f"candidates, {failures} wrong unfiltered maxima. All modular maximal "
        "seam pairs, complete shores and stripped signatures agree."
    )


if __name__ == "__main__":
    main()
