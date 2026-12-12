"""Recover contacts at internal tree modules from renamed meridian actions."""

from random import Random

from verify_burst_marks_in_sheet_actions import rename
from verify_fixed_knot_contact_inventory import sheet_involutions
from verify_positive_genus_hyperbolic_plat import check_monodromy, check_plat, orbits
from verify_symmetric_plat_sphere_covers import compose


def children_of(parents):
    children = [[] for _ in parents]
    for v in range(1, len(parents)):
        children[parents[v]].append(v)
    return children


def build(parents, matching):
    j = len(parents)
    n = 2 * j - 1
    children = children_of(parents)
    contacts = [(0, 0, 0, 0)]
    for u, child_list in enumerate(children):
        for slot, v in enumerate(child_list, 1):
            mid = j + v - 1
            contacts.extend([
                (u, slot, mid, 0), (v, 0, mid, 1),
                (mid, 0, u, slot), (mid, 1, v, 0),
            ])
    contacts.extend((u, 8, v, 8) for u, v in enumerate(matching))
    return sheet_involutions(n, n, contacts)


def read(action):
    a, b, c = action
    rotation = compose(b, a)
    owner = {}
    for module, orbit in enumerate(orbits((a, b))):
        if len(orbit) == 18:
            owner.update((point, module) for point in orbit)
    tripod, = (site for site in range(len(a)) if site not in owner
               and all(row[site] != site for row in action))
    sink = b[c[b[tripod]]]

    def exits(incoming):
        point = incoming
        ports = {}
        for slot in range(9):
            other = c[point]
            if slot > 0 and other in owner and owner[other] != owner[point]:
                ports[slot] = other
            point = rotation[point]
        return ports

    def bank(root):
        parents, modules, partners = [], [], []

        def visit(incoming, parent):
            i = len(modules)
            parents.append(parent)
            modules.append(owner[incoming])
            ports = exits(incoming)
            partners.append(owner[ports.pop(8)])
            for slot, middle in sorted(ports.items()):
                assert 1 <= slot <= 3
                only_exit = exits(middle)
                assert set(only_exit) == {1}
                visit(only_exit[1], i)

        visit(root, -1)
        return parents, modules, partners

    source_parents, sources, targets = bank(c[sink])
    target_parents, sinks, reverse = bank(sink)
    assert source_parents == target_parents
    sink_index = {v: i for i, v in enumerate(sinks)}
    matching = tuple(sink_index[v] for v in targets)
    assert [reverse[v] for v in matching] == sources
    return source_parents, matching


def check(parents, rng):
    children = children_of(parents)
    preorder = []

    def visit(v):
        preorder.append(v)
        for child in children[v]:
            visit(child)

    visit(0)
    index = {v: i for i, v in enumerate(preorder)}
    j = len(parents)
    expected_parents = [-1] + [index[parents[v]] for v in preorder[1:]]
    orbit = rng.sample(range(j), j)
    matching = [0] * j
    for i, v in enumerate(orbit):
        matching[v] = orbit[(i + 1) % j]
    action = rename(build(parents, matching), rng)
    check_monodromy(action, 4 * j - 2, j)
    check_plat(action)
    decoded = read(action)
    assert decoded == (expected_parents, tuple(index[matching[v]] for v in preorder))

    # On cutting the numerical tests and final chronological edge only the path remains.
    path = list(zip(orbit, orbit[1:]))
    assert len(path) == j - 1 and {v for e in path for v in e} == set(orbit)
    assert len(set(orbit)) == j


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    rng = Random(996)
    for parents in ([-1, 0], [-1, 0, 0, 0], [-1, 0, 0, 1, 1, 2, 2],
                    [-1, 0, 1, 1, 2, 4, 4, 3, 7]):
        for _ in range(3):
            check(parents, rng)
    print("Checked 12 independent renamed native actions, including internal matching sites.")
