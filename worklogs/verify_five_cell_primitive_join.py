"""Regina checks of the five-cell join, all four reversals and repeated openings."""

from itertools import combinations, permutations, product

from verify_one_vertex_four_tetrahedron_join import attach_stack
from verify_pillow_slit_words import IDENTITY, ORDERS, Example3, Triangulation3, from_key, key


def adjacency(tri):
    return [[cell.adjacentTetrahedron(f).index() for f in IDENTITY] for cell in tri.tetrahedra()]


def components(adj, omitted):
    remaining = set(range(len(adj))) - omitted
    result = []
    while remaining:
        queue = [remaining.pop()]
        for cell in queue:
            for neighbour in adj[cell]:
                if neighbour in remaining:
                    queue.append(neighbour)
                    remaining.remove(neighbour)
        result.append(set(queue))
    return result


def wheels(tri):
    adj = adjacency(tri)
    result = {}
    for centre, neighbours in enumerate(adj):
        rim = set(neighbours)
        if len(rim) != 4 or centre in rim:
            continue
        support = rim | {centre}
        if any(len(set(adj[r])) != 4 or len(rim & set(adj[r])) != 2 for r in rim):
            continue
        sides = components(adj, support)
        if len(sides) != 2:
            continue
        exits = {r: next(iter(set(adj[r]) - support)) for r in rim}
        if all(any(exits[r] in side and exits[s] in side for side in sides) == (s not in adj[r])
               for r, s in combinations(rim, 2)):
            result[centre] = support
    return result


def possible_four_cell_collars(tri):
    """A graph upper test; no candidate implies absence of a genuine four-cell collar."""
    adj = adjacency(tri)
    pairs = [(i, j) for i, j in combinations(range(len(adj)), 2) if adj[i].count(j) == 2]
    count = 0
    for first, second in combinations(pairs, 2):
        cells = set(first + second)
        if len(cells) != 4:
            continue
        if any(sum(j in second for j in adj[i]) != 1 for i in first):
            continue
        if any(sum(j in first for j in adj[i]) != 1 for i in second):
            continue
        sides = components(adj, cells)
        if len(sides) == 2 and all(any(all(set(adj[i]) & side for i in pair) for side in sides)
                                   for pair in (first, second)):
            count += 1
    return count


def join(parent, site, guest, chart):
    tri = Triangulation3(parent)
    offset = tri.size() + len(guest) // 4
    attach_stack(tri, site, [(guest, chart)])
    return tri, offset


def flip(joined, offset, bank=0):
    tri = Triangulation3(joined)
    assert tri.pachner(tri.tetrahedron(offset + bank).triangle(2))
    assert tri.isValid() and tri.isClosed() and tri.countVertices() == 1 and tri.isSphere()
    return tri


def read_inverses(tri, centre, support, acceptable):
    corner_edges = set(tri.tetrahedron(centre).edge(i).index() for i in range(6))
    count = 0
    for e in corner_edges:
        edge = tri.edge(e)
        tets = {emb.simplex().index() for emb in edge.embeddings()}
        if edge.degree() != 3 or len(tets) != 3 or not tets <= support:
            continue
        back = Triangulation3(tri)
        assert back.pachner(back.edge(e))
        assert back.isoSig() in acceptable
        count += 1
    assert count == 4


def main():
    examples = [Example3.threeSphere(), Example3.bingsHouse()]
    checked = 0
    for parent, donor in product(examples, repeat=2):
        guest_flags = {key(donor, i, frame)
                       for i in range(donor.size()) for frame in permutations(IDENTITY)}
        representatives = {}
        for i, f, raw, chart in product(range(parent.size()), IDENTITY, guest_flags, ORDERS):
            joined, offset = join(parent, (i, f), raw, chart)
            representatives.setdefault(joined.isoSig(), (joined, offset))
        for joined, offset in representatives.values():
            for bank in (0, 1):
                tri = flip(joined, offset, bank)
                tri.randomiseLabelling(False)
                found = wheels(tri)
                assert len(found) == 1 and not possible_four_cell_collars(tri)
                centre, support = next(iter(found.items()))
                read_inverses(tri, centre, support, representatives)
                checked += 1

    parent = examples[0]
    raw = key(parent, 0, IDENTITY)
    first, index = join(parent, (0, 0), raw, ORDERS[0])
    # This donor already has a collar. Opening one of its internal pairings
    # destroys that one, so repairing the newly made collar must leave none.
    hidden, added = join(first, (index, 2), raw, ORDERS[0])
    after = flip(hidden, added)
    assert len(wheels(after)) == 1 and not possible_four_cell_collars(after)

    primitive = flip(first, index)
    old_hub, old_wheel = next(iter(wheels(primitive).items()))
    untouched = next(i for i in range(primitive.size()) if i not in old_wheel)
    for site, expected in [((untouched, 0), 2), ((old_hub, 0), 1)]:
        nested, added = join(primitive, site, raw, ORDERS[0])
        after = flip(nested, added)
        disjoint = list(wheels(after).values())
        assert len(disjoint) == expected and len(set.union(*disjoint)) == 5 * expected
        assert not possible_four_cell_collars(after)
    print(f"Verified {checked} repaired joins, four reverse moves per wheel, and three reuse cases.")


if __name__ == "__main__":
    main()
