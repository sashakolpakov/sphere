"""Recover native signed face presentations from unmarked positive cyclic words.

With Regina's Python bindings installed, run
    python3 -B worklogs/verify_native_positive_presentations.py
"""

from collections import Counter
from itertools import product

from regina import engine as regina
from verify_positive_whitehead_rotation import Diagram, cycles, inverse, solve


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def triangulate_plane_sewing(plus, minus, sewing):
    """Build the native table from the two oriented edge rotations and their sewing.

    Entries are zero-based edge indices. The input map must be connected and
    spherical. The output can represent other topology if its words do not
    normally generate.
    """
    plus, minus, sewing = tuple(plus), tuple(minus), tuple(sewing)
    size = len(plus)
    domain = set(range(size))
    if not size:
        raise ValueError("expected a nonempty edge set")
    for permutation in (plus, minus, sewing):
        if (len(permutation) != size or any(type(i) is not int for i in permutation)
                or set(permutation) != domain):
            raise ValueError("expected permutations of the same zero-based edge set")

    reached = {0}
    queue = [0]
    while queue:
        edge = queue.pop()
        for neighbour in (plus[edge], minus[edge]):
            if neighbour not in reached:
                reached.add(neighbour)
                queue.append(neighbour)
    if len(reached) != size:
        raise ValueError("disconnected bipartite map")
    faces = cycles([plus[minus[i]] for i in range(size)])
    if len(cycles(plus)) + len(cycles(minus)) + len(faces) - size != 2:
        raise ValueError("the oriented map has positive genus")
    if any(plus[sewing[minus[i]]] != sewing[i] for i in range(size)):
        raise ValueError("the sewing does not conjugate minus to inverse plus")

    table = regina.Triangulation3()
    cells = [table.newTetrahedron() for _ in range(size)]
    horizontal, vertical = regina.Perm4(0, 2), regina.Perm4(1, 3)
    for i, cell in enumerate(cells):
        cell.join(0, cells[plus[i]], horizontal)
        cell.join(1, cells[sewing[i]], vertical)
    return table


def check_sewn_table(plus, minus, sewing, expected_vertices, expected_group, expected_sphere):
    table = triangulate_plane_sewing(plus, minus, sewing)
    require(table.size() == len(plus) and table.isConnected() and table.isValid()
            and table.isClosed() and table.isOrientable(), "expected a closed orientable manifold")
    require(table.countVertices() == expected_vertices, "wrong number of cut balls")
    red = table.tetrahedron(0).vertex(1).index()
    for cell in table.tetrahedra():
        require([cell.vertex(i).index() == red for i in range(4)] == [False, True, False, True],
                "the red vertex does not occupy the two expected corners")
        for face, opposite in enumerate((2, 3, 0, 1)):
            require(cell.adjacentGluing(face) == regina.Perm4(face, opposite),
                    "wrong physical slot or corner transport")
    # Read the two directed successors from the actual glued chambers, then
    # cut the red seams to recover the minus rotation on the original edge set.
    a = [cell.adjacentTetrahedron(0).index() for cell in table.tetrahedra()]
    s = [cell.adjacentTetrahedron(1).index() for cell in table.tetrahedra()]
    undo_a, undo_s = inverse(a), inverse(s)
    b = [undo_s[undo_a[s[i]]] for i in range(len(a))]
    require(tuple(a) == tuple(plus) and tuple(b) == tuple(minus) and tuple(s) == tuple(sewing),
            "the native table did not recover the input edge permutations")
    require(table.group().recogniseGroup() == expected_group and str(table.homology()) == expected_group,
            "group or homology differs from that of the control")
    require(table.isSphere() == expected_sphere, "unexpected Regina sphere recognition")


def star_permutation(stars):
    rotation = [None] * sum(map(len, stars))
    for star in stars:
        for edge, following in zip(star, star[1:] + star[:1]):
            rotation[edge] = following
    return rotation


def face_letters(table, reverse_tree):
    """Assign opposite signed letters to the two parameter facets of each cotree face."""
    banks = []
    for face in table.triangles():
        pair = sorted((emb.simplex().index(), emb.face()) for emb in face.embeddings())
        require(len(pair) == 2 and pair[0] != pair[1], "expected two distinct parameter facets")
        banks.append(pair)

    parents = list(range(table.size()))

    def component(vertex):
        while parents[vertex] != vertex:
            vertex = parents[vertex]
        return vertex

    tree = set()
    for face_id in sorted(range(len(banks)), reverse=reverse_tree):
        a, b = (component(bank[0]) for bank in banks[face_id])
        if a != b:
            parents[a] = b
            tree.add(face_id)
    require(len(tree) == table.size() - 1, "dual tree does not span the table")

    letters = {}
    for letter, face_id in enumerate((i for i in range(len(banks)) if i not in tree), 1):
        source, target = banks[face_id]
        letters[source] = letter
        letters[target] = -letter
    return letters


def native_words(table, reverse_tree, reverse_some_walks):
    letters = face_letters(table, reverse_tree)
    words = []
    for edge in table.edges():
        walk = list(edge.embeddings())
        word = []
        for i, wedge in enumerate(walk):
            following = walk[(i + 1) % len(walk)]
            p, q = wedge.vertices(), following.vertices()
            cell = wedge.simplex()
            exit_face = p[2]
            gluing = cell.adjacentGluing(exit_face)
            require(
                cell.adjacentTetrahedron(exit_face).index() == following.simplex().index()
                and gluing[exit_face] == q[3]
                and {gluing[p[0]], gluing[p[1]]} == {q[0], q[1]},
                "consecutive edge wedges disagree on their parameter face or edge",
            )
            letter = letters.get((cell.index(), exit_face))
            if letter is not None:
                word.append(letter)
        if reverse_some_walks and edge.index() % 2:
            word = [-x for x in reversed(word)]
        words.append(word)

    g = table.size() + 1
    require(table.countVertices() == 1 and len(words) == g and all(words), "expected a one-vertex table")
    degree = Counter(abs(x) for word in words for x in word)
    require(degree == {i: 3 for i in range(1, g + 1)}, "expected three occurrences per cotree face")
    return words


def sign_correction(words):
    g = len(words)
    counts = Counter(x for word in words for x in word)
    sign = {i: 1 if counts[i] > counts[-i] else -1 for i in range(1, g + 1)}
    oriented = [[x * sign[abs(x)] for x in word] for word in words]
    split = sorted({-x for word in oriented for x in word if x < 0})
    extra = {x: g + i + 1 for i, x in enumerate(split)}
    positive = [[x if x > 0 else extra[-x] for x in word] for word in oriented]
    positive.extend([x, extra[x]] for x in split)
    require(sum(map(len, positive)) == 3 * g + 2 * len(split), "incorrect positive presentation length")
    return oriented, positive


def signed_multiset(words):
    """Ignore each relator's start and direction, retaining letter signs and multiplicities."""
    def canonical(word):
        forward = tuple(word)
        backward = tuple(-x for x in reversed(word))
        return min(order[i:] + order[:i] for order in (forward, backward) for i in range(len(word)))

    return Counter(canonical(word) for word in words)


def inverse_readings(positive):
    """Decode using the bare list alone. Each cyclic bigon has just one other letter."""
    valence = Counter(x for word in positive for x in word)
    require(set(valence.values()) <= {2, 3}, "unexpected generator valence")
    options = {y: [] for y, degree in valence.items() if degree == 2}
    for index, word in enumerate(positive):
        if len(word) != 2:
            continue
        first, second = word
        for y, x in ((first, second), (second, first)):
            if y in options and valence[x] == 3:
                options[y].append((index, x))
    require(all(options.values()), "no eligible bigon for a bivalent generator")
    for selection in product(*options.values()):
        removed = {index for index, _ in selection}
        inverse = {y: -x for y, (_, x) in zip(options, selection)}
        yield [[inverse.get(x, x) for x in word]
               for index, word in enumerate(positive) if index not in removed]


def presentation_group(variables, words):
    group = regina.GroupPresentation(variables)
    for word in words:
        relation = regina.GroupExpression()
        for x in word:
            relation.addTermLast(abs(x) - 1, 1 if x > 0 else -1)
        group.addRelation(relation)
    group.simplify()
    return group


def check_case(label, table, expected_homology, expected_readings, reverse_tree=False, reverse_walks=False):
    signed = native_words(table, reverse_tree, reverse_walks)
    oriented, positive = sign_correction(signed)
    # The decoder receives no marker, no cubic-first naming and no privileged word index or starting point.
    rename = {x: len(positive) + 1 - x for x in range(1, len(positive) + 1)}
    bare = []
    for i, word in enumerate(reversed(positive)):
        start = (i + 1) % len(word)
        bare.append([rename[x] for x in word[start:] + word[:start]])
    expected = signed_multiset([[rename[abs(x)] * (1 if x > 0 else -1) for x in word] for word in oriented])
    readings = 0
    for recovered in inverse_readings(bare):
        require(signed_multiset(recovered) == expected, "a bigon choice changed the signed cyclic presentation")
        readings += 1
    require(readings == expected_readings, "unexpected number of distinct choices of bigons")

    diagram = Diagram([[x - 1 for x in word] for word in bare])
    solution = solve(diagram)
    require(solution is not None and solution.count == 2, "expected exactly two indexed planar rotations")
    actual = {bits for bits in range(1 << len(diagram.cubic)) if diagram.direct_face_genus(bits) == 0}
    require(actual == {solution.witness, solution.witness ^ solution.kernel_basis[0]},
            "direct face tracing gave a different set of rotations")
    require(all(diagram.commutator_genus(bits) == 0 for bits in actual), "commutator genus mismatch")

    raw_group = presentation_group(len(signed), signed)
    positive_group = presentation_group(len(bare), bare)
    require(str(raw_group.abelianisation()) == str(positive_group.abelianisation())
            == str(table.homology()) == expected_homology, "homology mismatch")
    sphere = table.isSphere()
    require((raw_group.countGenerators() == 0) == (positive_group.countGenerators() == 0) == sphere,
            "group simplification and sphere recognition disagree on a control")
    require(raw_group.recogniseGroup() == positive_group.recogniseGroup() == expected_homology,
            "expected a trivial or cyclic group for these native controls")
    for bits in actual:
        stars = diagram.stars(bits)
        check_sewn_table(star_permutation(stars[::2]), star_permutation(stars[1::2]), diagram.successor,
                         2, expected_homology, sphere)
    print(f"{label}: {table.isoSig()}, N={table.size()}, occurrences={diagram.size}, "
          f"rotations={solution.count}, inverse readings={readings}, H1={expected_homology}, sphere={sphere}")


def main():
    check_case("One-tetrahedron sphere", regina.Example3.threeSphere(), "0", 1)
    check_case("Bing sphere", regina.Example3.bingsHouse(), "0", 1)
    larger = regina.Triangulation3.fromIsoSig("jLAMzMPbcbdefghiiahkaaqxxaj")
    check_case("Nine-tetrahedron sphere", larger, "0", 2)
    check_case("Alternate tree and walks", larger, "0", 1, reverse_tree=True, reverse_walks=True)
    check_case("L(5,2)", regina.Example3.lens(5, 2), "Z_5", 1)
    check_case("L(9,2)", regina.Example3.lens(9, 2), "Z_9", 4)
    # Two parallel edges on the sphere, sewn at their own ports. There is
    # one generator and two copies of its unit relator, hence two blue cut balls.
    check_sewn_table((1, 0), (1, 0), (0, 1), 3, "0", True)
    print("Unbalanced dipole: 2 tetrahedra, 1 red vertex, 2 blue vertices, sphere=True")
    for plus, minus, sewing, reason in (
            ((1, 0), (1, 1), (0, 1), "permutations"),
            ((1, 0, 3, 2), (1, 0, 3, 2), (0, 1, 2, 3), "disconnected"),
            ((1, 2, 0), (1, 2, 0), (0, 2, 1), "positive genus"),
            ((1, 2, 0), (2, 0, 1), (1, 0, 2), "conjugate")):
        try:
            triangulate_plane_sewing(plus, minus, sewing)
        except ValueError as error:
            require(reason in str(error), "unexpected reason for rejecting a sewing")
        else:
            raise AssertionError("invalid plane sewing was accepted")


if __name__ == "__main__":
    main()
