"""Check the five-tetrahedron selected-seed block, not a global iteration."""
import json
import regina


def make_block():
    tri = regina.Triangulation3()
    names = {
        "A": ("a", "w", "1", "2"),
        "W": ("X", "w", "1", "2"),
        "R": ("Z", "X", "1", "2"),
        "S1": ("b", "1", "X", "w"),
        "S2": ("b", "2", "X", "w"),
    }
    tets = {name: tri.newTetrahedron() for name in names}

    def join(left, omit_left, right, omit_right, mapping=None):
        mapping = mapping or {}
        lhs, rhs = names[left], names[right]
        p = [rhs.index(mapping.get(x, x)) if x != omit_left
             else rhs.index(omit_right) for x in lhs]
        tets[left].join(lhs.index(omit_left), tets[right], regina.Perm4(*p))

    join("W", "X", "A", "a")
    join("W", "w", "R", "Z")
    join("W", "2", "S1", "b")
    join("W", "1", "S2", "b")
    join("S1", "1", "S2", "2")
    join("R", "2", "R", "1", {"1": "2"})
    return tri, names, tets


def run():
    tri, names, tets = make_block()
    rank = tets["R"].edge(0)
    seed = tets["W"].edge(0)
    assert tri.isValid() and tri.isOrientable() and tri.isBall()
    assert tri.countVertices() == 6 and tri.countBoundaryTriangles() == 8
    assert rank.degree() == 1 and not rank.isBoundary()
    assert seed.degree() == 3 and not seed.isBoundary()
    assert tets["R"].vertex(2) == tets["R"].vertex(3)
    assert tets["R"].vertex(0) != tets["R"].vertex(1)
    boundary = []
    for name, tet in tets.items():
        for facet in range(4):
            if tet.adjacentTetrahedron(facet) is None:
                boundary.append([name, [x for i, x in enumerate(names[name]) if i != facet]])
    result = {
        "scope": "Local block only; no global seam or iteration asserted",
        "regina": regina.versionString(),
        "initial": {"tetrahedra": tri.size(), "iso_sig": tri.isoSig(),
                    "ball": True, "rank_edge_degree": rank.degree(),
                    "seed_target_edge_degree": seed.degree(), "boundary": boundary},
    }
    # Consume Xw by an internal 3-2 move; R and ZX are untouched.
    assert tri.pachner(seed)
    assert tri.size() == 4 and tri.isValid() and tri.isBall()
    rank_after = tets["R"].edge(0)
    assert rank_after.degree() == 1 and not rank_after.isBoundary()
    assert tri.countBoundaryTriangles() == 8 and tri.countVertices() == 6
    result["after_consuming_seed_target"] = {
        "tetrahedra": tri.size(), "iso_sig": tri.isoSig(), "ball": True,
        "rank_edge_degree": rank_after.degree(),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
