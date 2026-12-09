"""Check the binary realization algorithm on previously classified individual links."""
import argparse

from binary_link_completion import solve
from dessin_census import bipyramid, cusp_cycles, rotate
from sphere_chain_rigidity import LONG_A, LONG_B, SHORT
from verify_link_census import WITNESSES


def chain_link(k):
    cycles = [tuple(48 * block + x for x in face)
              for block in range(k) for face in SHORT]
    for entries, step in ((LONG_A, -1), (LONG_B, 1)):
        cycles.append(tuple(48 * ((shift + step * h) % k) + x
                            for h in range(k) for x, shift in entries))
    t = [-1] * (48 * k)
    for cycle in cycles:
        for i, x in enumerate(cycle):
            t[x] = rotate(cycle[(i + 1) % len(cycle)], 1)
    assert sorted(t) == list(range(len(t)))
    return tuple(t)


def verify_witness(t, u):
    cusps = cusp_cycles(t)
    cusp = {x: i for i, cycle in enumerate(cusps) for x in cycle}
    p = [rotate(y, -1) for y in t]
    a = [u[rotate(x, -1)] for x in range(len(t))]
    assert sorted(u) == list(range(len(t)))
    for x in range(len(t)):
        assert u[u[x]] == x and cusp[x] != cusp[u[x]]
        assert p[u[p[x]]] == u[x]
        assert a[x] != x and a[a[a[x]]] == x


def check(sat=False):
    one_tet = (2, 3, 0, 1, 6, 7, 4, 5, 9, 8, 11, 10)
    width_three = (3, 6, 9, 0, 11, 7, 1, 5, 10, 2, 8, 4)
    cases = [
        ("one tetrahedron", one_tet, "realizable", (2, 2)),
        ("one binary block", chain_link(1), "realizable", (2, 2)),
        ("two binary blocks", chain_link(2), "realizable", (4, 3)),
        ("width-three link", width_three, "outside_binary_class", (6, 1)),
        ("12-gon bipyramid", bipyramid(12), "outside_binary_class", (24, 8)),
    ]
    cases.extend((f"four-tetrahedron obstruction {i}", t, "unsatisfiable", (0, 0))
                 for i, t in enumerate(WITNESSES, 1))
    if sat:
        from link_completion_sat import count
    for name, t, status, expected in cases:
        output = solve(t)
        assert output["status"] == status, (name, output)
        if status == "outside_binary_class":
            assert "fixed_darts" not in output and "oriented_classes" not in output
        else:
            assert (output["fixed_darts"], output["oriented_classes"]) == expected
        if status == "realizable":
            verify_witness(t, output["involution"])
        if sat:
            assert count(t) == expected, name
        print(f"{name}: {status}, exact reference counts {expected}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sat", action="store_true", help="Cross-check each fixture with the independent Z3 model.")
    check(parser.parse_args().sat)
