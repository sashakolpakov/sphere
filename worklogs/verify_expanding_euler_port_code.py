"""Round-trip the registered Euler ports through their two Schreier generators."""
from collections import defaultdict

from verify_free_tangle_sphere_code import TRIANGLE_MAPS, regina, native_triangulation, cyclic_lift
from verify_alternating_two_cycle_tag import tagged_pair, recover


def euler_darts(mesh):
    n = mesh.size()
    seen, circuit = set(), []
    cursor = [0] * n
    stack = [(0, None)]
    while stack:
        v, incoming = stack[-1]
        while cursor[v] < 4 and (v, cursor[v]) in seen:
            cursor[v] += 1
        if cursor[v] == 4:
            stack.pop()
            if incoming is not None:
                circuit.append(incoming)
            continue
        slot = cursor[v]
        source = (v, slot)
        tet = mesh.tetrahedron(v)
        target = (tet.adjacentTetrahedron(slot).index(), tet.adjacentFacet(slot))
        seen.update((source, target))
        stack.append((target[0], (source, target)))
    return list(reversed(circuit))


def encode(mesh):
    mesh = regina.Triangulation3.fromIsoSig(mesh.isoSig())
    circuit = euler_darts(mesh)
    visits = defaultdict(list)
    frames = defaultdict(list)
    for i, ((v, outgoing), _) in enumerate(circuit):
        u, incoming = circuit[i-1][1]
        assert u == v
        visits[v].append(i)
        frames[v].extend((incoming, outgoing))

    # The first three strands stay local and carry the actual face permutation.
    # The fourth strand runs to the other visit of this tetrahedron.
    transport = list(range(4 * len(circuit) + 1))
    for i, ((v, outgoing), (w, incoming)) in enumerate(circuit):
        gluing = mesh.tetrahedron(v).adjacentGluing(outgoing)
        source = [f for f in frames[v] if f != outgoing]
        target = [f for f in frames[w] if f != incoming]
        transport[4*i:4*i+3] = [4*i + target.index(gluing[f]) for f in source]
    for i, j in visits.values():
        transport[4*i+3], transport[4*j+3] = 4*j+3, 4*i+3
    return transport


def decode(transport):
    m, remainder = divmod(len(transport)-1, 4)
    assert remainder == 0 and m % 2 == 0 and transport[-1] == 4*m
    mesh = regina.Triangulation3()
    visits = {}
    incoming_facet = []
    for i in range(m):
        j, slot = divmod(transport[4*i+3], 4)
        assert slot == 3 and i != j and transport[4*j+3] == 4*i+3
        if i < j:
            visits[i] = visits[j] = mesh.newTetrahedron()
        incoming_facet.append(0 if i < j else 2)
    for i in range(m):
        j = (i+1) % m
        b, a = incoming_facet[i]+1, incoming_facet[j]
        small = [v-4*i for v in transport[4*i:4*i+3]]
        assert tuple(small) in TRIANGLE_MAPS
        target = [v for v in range(4) if v != a]
        chart = [a] * 4
        for v, t in zip((v for v in range(4) if v != b), small, strict=True):
            chart[v] = target[t]
        visits[i].join(b, visits[j], regina.Perm4(*chart))
    return mesh


if __name__ == '__main__':
    meshes = [regina.Example3.threeSphere(), regina.Example3.simplicialSphere()]
    meshes.extend(native_triangulation(cyclic_lift(i)) for i in (1,2,3))
    for mesh in meshes:
        pi = encode(mesh)
        q, r = tagged_pair(pi)
        port = recover(q, r)
        assert port == pi and decode(port).isoSig() == mesh.isoSig()
        assert len(q) == 24*mesh.size()+9
        print(f'{mesh.size()} tetrahedra: exact inverse from degree {len(q)}')
