"""Literal face-voltage examples with the same ordered peripheral cycle types."""

from collections import Counter

from regina import engine as regina


def edge_profile(t):
    return Counter(edge.degree() for edge in t.edges())


def template(signature):
    t = regina.Triangulation3.fromIsoSig(signature)
    t.subdivide()
    f = next(f for f in t.triangles()
             if len({f.vertex(i).index() for i in range(3)}) == 3
             and sorted(f.edge(i).degree() for i in range(3)) == [4, 4, 6]
             and f.embedding(0).simplex() != f.embedding(1).simplex())
    return t, f.index()


def unbranched_voltage(t, gate):
    """Gauge the dual tree to zero and solve modulo two around each primal edge."""
    faces = list(t.triangles())
    parent = list(range(t.size()))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    variables = {}
    for j in [gate] + [f.index() for f in faces if f.index() != gate]:
        ends = [root(emb.simplex().index()) for emb in faces[j].embeddings()]
        if ends[0] != ends[1]:
            parent[ends[1]] = ends[0]
        else:
            variables[j] = len(variables)
    assert gate not in variables
    equations = [0] * t.countEdges()
    for j, k in variables.items():
        for i in range(3):
            equations[faces[j].edge(i).index()] ^= 1 << k
    pivots = {}
    for value in equations:
        while value:
            k = value.bit_length() - 1
            if k not in pivots:
                pivots[k] = value
                break
            value ^= pivots[k]
    free = sorted(set(range(len(variables))) - set(pivots))
    assert len(free) <= 1
    if not free:
        return set()
    solution = 1 << free[0]
    for k in sorted(pivots):
        if (pivots[k] & solution).bit_count() % 2:
            solution |= 1 << k
    assert all((row & solution).bit_count() % 2 == 0 for row in equations)
    return {j for j, k in variables.items() if solution & (1 << k)}


def lift(t, gate, voltage, matching):
    d = len(matching)
    output = regina.Triangulation3()
    lifted = output.newTetrahedra(d*t.size())
    for face in t.triangles():
        emb = face.embedding(0)
        src = emb.simplex()
        port = emb.vertices()[3]
        dst = src.adjacentTetrahedron(port)
        gluing = src.adjacentGluing(port)
        for i in range(d):
            j = matching[i] if face.index() in voltage else i
            if face.index() == gate:
                j = (j+1) % d
            lifted[i*t.size()+src.index()].join(port, lifted[j*t.size()+dst.index()], gluing)
    return output


def main():
    inputs = [template(sig) for sig in ("dLQbcbchxcb", "dLQabccbcsw")]
    assert edge_profile(inputs[0][0]) == edge_profile(inputs[1][0])
    voltages = [unbranched_voltage(t, gate) for t, gate in inputs]
    assert not voltages[0] and voltages[1]
    for matching in ((1, 0), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0),
                     (2, 4, 0, 5, 1, 3)):
        d = len(matching)
        data = []
        for i, ((t, gate), voltage) in enumerate(zip(inputs, voltages)):
            result = lift(t, gate, voltage, matching)
            assert result.isConnected() and result.isValid() and result.isClosed()
            group = result.group()
            group.simplify()
            assert group.countRelations() == 0 and group.countGenerators() == i*d//2
            assert result.size() == 72*d
            data.append(edge_profile(result))
        assert data[0] == data[1]
        print("Matching", matching, "gives equal edge degrees and group ranks 0,", d//2)


if __name__ == "__main__":
    main()
