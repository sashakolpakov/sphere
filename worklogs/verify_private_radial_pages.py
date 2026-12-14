"""Check private radial pages, the common face, and both receipt rotations in Regina."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import pairwise, permutations
from random import Random

from verify_repeated_radial_splices import (
    R,
    cycle,
    finddisk,
    fix_duplicate,
    glue,
    images,
    link_data,
    recontract,
    splice,
)


def stock(sites, age=0):
    ring = ["a", "b", "lead", *sites, "tail"]
    cells = []
    for left, right in cycle(("u", "v", "m", "w", "t", "k")):
        if "w" in (left, right):
            continue
        for x, y in cycle(ring):
            cell = (left, right, x, y)
            if set(cell) == set("tkab"):
                cells.extend(cell[:j] + ("h",) + cell[j + 1 :] for j in range(4))
            else:
                cells.append(cell)

    path = ring[2:] + ["a"]
    disk = [("b", x, y) for x, y in pairwise(path)]
    for site in sites:
        refined = []
        for face in disk:
            if site in face and "b" in face:
                for endpoint in ("b", site):
                    refined.append(
                        tuple("w_" + site if x == endpoint else x for x in face)
                    )
            else:
                refined.append(face)
        disk = refined
    cells.extend((pole, *face) for pole in ("m", "t") for face in disk)

    tri = R.Triangulation3()
    facets = defaultdict(list)
    words = {}
    for word in cells:
        tet = tri.newTetrahedron()
        if set(word) == set("tkah"):
            tet.setDescription(f"receipt-{age}")
        key = tet.index()
        words[key] = (0, word)
        for j in range(4):
            facets[frozenset(word[:j] + word[j + 1 :])].append((key, j))
    for left, right in facets.values():
        glue(tri, words, left, right)
    vertices = {
        name: tri.tetrahedron(j).vertex(i).index()
        for j, (_, names) in words.items()
        for i, name in enumerate(names)
    }
    assert tri.size() == 10 * len(sites) + 23 and tri.isSphere()
    return tri, vertices


def use_page(state, site):
    tri, vertices = state
    return tri, {**vertices, "w": vertices["w_" + site]}


def flip_flag(state):
    tri, vertices = state
    target = {vertices[x] for x in "uva"}
    (face,) = (
        f for f in tri.triangles() if {f.vertex(j).index() for j in range(3)} == target
    )
    flag = face.embedding(0)
    return flag.simplex().index(), flag.face()


def write(state, site, age, host_flip, *, include_abh=True, bank_sign=-1):
    host = use_page(state, site)
    donor = use_page(stock(["D", "don", "E"], age), "don")
    tri, vertices, _, flip, _ = splice(
        host, donor, site, search_bypass=False, include_abh=include_abh, bank_sign=bank_sign
    )
    if host_flip:
        flip = flip_flag(host)
    donor_map = images(
        donor[0],
        tri,
        {i: [(host[0].size() + i, range(4))] for i in range(donor[0].size())},
    )
    (vertices["tail_" + site],) = donor_map[donor[1]["tail"]]

    original = R.Triangulation3(tri)
    for tet in tri.tetrahedra():
        tet.setDescription(str(tet.index()))
    assert tri.pachner(tri.tetrahedron(flip[0]).triangle(flip[1]))
    kept = {
        int(t.description()): [(t.index(), range(4))]
        for t in tri.tetrahedra()
        if t.description()
    }
    old_vertices = images(original, tri, kept)
    for tet in tri.tetrahedra():
        if tet.description():
            tet.setDescription(
                original.tetrahedron(int(tet.description())).description()
            )
    vertices = {name: next(iter(old_vertices[v])) for name, v in vertices.items()}

    result = fix_duplicate(tri, vertices["v"], prefer=vertices["donoradj"])
    assert result is not None
    tri, mapping, _ = result
    vertices = {name: mapping[v] for name, v in vertices.items()}
    tri, mapping, _ = recontract(
        tri, vertices["v"], vertices["u"], vertices["m0"], vertices["m1"]
    )
    vertices = {name: mapping[v] for name, v in vertices.items()}
    vertices["m"] = vertices["m0"]
    for temporary in ("m0", "m1", "w", "donoradj"):
        del vertices[temporary]
    if host_flip:
        (face,) = (
            f
            for f in tri.triangles()
            if {f.vertex(j).index() for j in range(3)} == {vertices[x] for x in "mva"}
        )
        opposite = {g.simplex().vertex(g.face()).index() for g in face.embeddings()}
        assert vertices["tail_" + site] in opposite
    return tri, vertices


def rooted_orders(state):
    tri, v = state
    receipts = {
        t.index(): int(t.description()[8:]) for t in tri.tetrahedra() if t.description()
    }
    assert set(receipts.values()) == set(range(len(receipts)))
    orders = []
    for poles in ("tk", "ah"):
        (edge,) = (
            e
            for e in tri.edges()
            if {e.vertex(j).index() for j in (0, 1)} == {v[p] for p in poles}
        )
        visits = [
            receipts[f.simplex().index()]
            for f in edge.embeddings()
            if f.simplex().index() in receipts
        ]
        assert len(visits) == len(receipts)
        zero = visits.index(0)
        orders.append(visits[zero + 1 :] + visits[:zero])
    return orders


def check_suspended_star(state, remaining):
    tri, vertices = state
    v = vertices["v"]
    poles = {vertices["u"], vertices["m"]}
    sites = {vertices[f"x{i}"] for i in remaining}
    private = {vertices[f"w_x{i}"] for i in remaining}
    link, inclusion, material = link_data(tri, v)
    assert len(material) == len(set(material.values()))
    rim = set(material.values()) - poles
    assert {vertices["a"], vertices["b"]} | sites <= rim
    assert private.isdisjoint(material.values())
    sectors = defaultdict(list)
    for face in link.triangles():
        points = {material[face.vertex(i).index()] for i in range(3)}
        assert len(points) == 3 and len(points & poles) == 1
        sectors[frozenset(points - poles)].extend(points & poles)
        i = face.index()
        tet = tri.tetrahedron(inclusion.simpImage(i))
        opposite = tet.adjacentTetrahedron(inclusion.facetPerm(i)[3])
        assert all(opposite.vertex(k).index() != v for k in range(4))
    degrees = Counter()
    for edge, sides in sectors.items():
        assert len(sides) == 2 and set(sides) == poles
        degrees.update(edge)
        if vertices["a"] in edge:
            assert sites.isdisjoint(edge)
    assert set(degrees) == rim and set(degrees.values()) == {2}
    # The vertex link is connected, and is the suspension of this rim. A
    # disjoint union of rim cycles would make either pole a singular point.
    assert link.isSphere()


def replay(order, host_flip):
    width = len(order)
    state = stock([f"x{i}" for i in range(width)])
    remaining = set(order)
    prices = []
    check_suspended_star(state, remaining)
    for age, i in enumerate(order, 1):
        # Every choice must have an actual disk through the same true mva face.
        first_faces = {
            finddisk(*use_page(state, f"x{j}"), f"x{j}")[0][-4] for j in remaining
        }
        assert len(first_faces) == 1
        before = state[0].size()
        state = write(state, f"x{i}", age, host_flip)
        prices.append(state[0].size() - before)
        assert prices[-1] <= 58
        remaining.remove(i)
        check_suspended_star(state, remaining)
        for reading in rooted_orders(state):
            sites = [order[birth - 1] for birth in reading]
            assert sites in (sorted(sites), sorted(sites, reverse=True)), sites
    return state[0], prices


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=12)
    parser.add_argument("--seed", type=int, default=23)
    parser.add_argument("--host-flip", action="store_true")
    parser.add_argument("--all-orders", action="store_true")
    args = parser.parse_args()
    assert args.width >= 1
    sample = list(range(args.width))
    Random(args.seed).shuffle(sample)
    schedules = permutations(range(args.width)) if args.all_orders else [sample]
    signatures = Counter()
    for order in schedules:
        tri, prices = replay(order, args.host_flip)
        if args.all_orders:
            signatures[tri.isoSig()] += 1
        else:
            print(
                f"{len(order)} writes, {tri.size()} tetrahedra, price histogram {dict(Counter(prices))}"
            )
    if args.all_orders:
        print(
            f"{len(signatures)} unmarked signatures, fibre-size histogram {dict(Counter(signatures.values()))}"
        )


if __name__ == "__main__":
    main()
