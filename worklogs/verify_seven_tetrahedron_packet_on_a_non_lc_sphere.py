"""Check the ordered flag restriction on the Benedetti-Lutz non-LC sphere.

Facets are ranks (zero-based lexicographic) of four-subsets of 1,...,18.
Sorting the decoded facets gives Table 11 of Benedetti and Lutz (2013).
"""
from itertools import combinations
from collections import Counter, defaultdict

from verify_deleted_tetrahedron_flag_groups import cells, dual_homology


ORDERED_FACETS = [
    3030, 1792, 1922, 2669, 1690, 2875, 2320, 1017, 1634, 1467, 644, 1153, 808, 377,
    543, 2634, 559, 2437, 1963, 649, 371, 1472, 2305, 549, 1655, 1636, 2715, 629,
    838, 2845, 2616, 1659, 1451, 2027, 992, 1138, 1001, 996, 1654, 1137, 2236, 806,
    2534, 1325, 1296, 603, 171, 2242, 2243, 1790, 2531, 526, 2386, 2351, 235, 1300,
    1982, 376, 19, 1742, 80, 25, 2230, 190, 173, 1279, 310, 2514, 1453, 1282,
    1543, 2578, 1096, 2740, 1434, 1493, 1109, 1021, 1046, 1086, 586, 275, 670, 1022,
    1118, 2889, 2127, 331, 1073, 487, 1488, 2181, 1960, 2064, 943, 1596, 1523, 770,
    2617, 2404, 1047, 1438, 702, 2114, 1988, 1057, 3015, 497, 2806, 1169, 701, 1348,
    2844, 2724, 506, 1349, 334, 233, 1740, 921, 925, 2232, 2059, 2088, 2070,
]


def main():
    all_facets = list(combinations(range(1, 19), 4))
    facets = [all_facets[rank] for rank in ORDERED_FACETS]
    ambient = set(facets)
    assert len(ambient) == 125
    triangles = cells(facets, 3)
    edges = cells(facets, 2)
    assert len(edges) == 143 and len(triangles) == 250
    assert all(len(incident) == 2 for incident in triangles.values())

    def passes(deleted):
        return dual_homology(ambient - deleted, triangles, edges) == (1, 0)

    for size in range(125):
        good = size <= 72 or size >= 79
        assert passes(set(facets[:size])) == good

    old = set(facets[:72])
    batch = facets[72:79]
    supports = Counter()
    for dimension in range(4):
        prior = set(cells(old, dimension + 1))
        by_simplex = defaultdict(list)
        for i, tetrahedron in enumerate(batch):
            for simplex in combinations(tetrahedron, dimension + 1):
                if simplex not in prior:
                    by_simplex[simplex].append(i)
        for support in by_simplex.values():
            supports[tuple(support)] += (-1) ** dimension
    recorded = {support: weight for support, weight in supports.items() if weight}
    discarded_edges = [(0, 4, 5), (0, 1), (1, 2), (2, 3), (3, 6), (4, 6), (5, 6)]
    assert recorded == {**{(i,): 1 for i in range(7)}, **{e: -1 for e in discarded_edges}}
    for size in range(1,7):
        for selection in combinations(range(7), size):
            assert sum(bool(set(selection).intersection(edge)) for edge in discarded_edges) > size
            assert not passes(old.union(batch[i] for i in selection))
    print("117 singleton deletions and one 7-tetrahedron deletion pass.")
    print("All 126 proper nonempty parts of the exceptional packet fail.")


if __name__ == "__main__":
    main()
