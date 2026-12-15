"""Write a station order in a sphere using two persistent incident edge directions."""

from argparse import ArgumentParser
from itertools import pairwise
from random import Random

from verify_matching_writes_along_two_face_bridges import (
    angular_faces, cap, edges, point, private_lens, stage, stock, switch,
)


class WheelWriter:
    """Keep simplex descriptions as stable handles across Regina's reindexing."""

    def __init__(self, width):
        self.tri, poles, passive, active, ports, stations = stock(width + 1)
        setup = [(poles[b], stations[b][0], ports[b][0]) for b in (0, 1)]
        self.tri, active, helper, _ = stage(self.tri, active, passive, setup, [])
        self.next_name = 0
        self.name_cells()
        self.points = {}
        for name, ref in [("u", active), ("v", passive), ("K", poles[0]), ("T", helper)]:
            self.points[name] = self.vertex_handle(*ref)
        self.ports = {}
        for i in range(1, width + 1):
            j, k, z = ports[0][i]
            self.ports[i] = self.cell(j).description(), k, z
            self.points[("station", i)] = self.vertex_handle(*stations[0][i])

        on_edge = {}
        for i in self.ports:
            on_edge.setdefault(self.station(i)[1], []).append(i)
        data, self.sites = max(on_edge.items(), key=lambda entry: len(entry[1]))
        assert 2*len(self.sites) >= width
        indices = self.material_ids()
        (root,) = [axis for axis in edges(self.tri, (indices["u"], indices["v"]))
                   if axis.index() != data]
        self.axes = {"r": self.edge_handle(root)}
        for facet, _ in angular_faces(root, indices["T"]):
            (hub,) = [facet.edge(j) for j in range(3)
                      if self.edge_materials(facet.edge(j)) == {indices["u"], indices["T"]}]
            if any(hub in [arm.edge(k) for k in range(3)]
                   for arm, _ in angular_faces(self.tri.edge(data), indices["T"])):
                self.axes["t"] = self.edge_handle(hub)
                self.front = self.face_handle(facet)
                break
        assert "t" in self.axes
        self.order = []
        self.cost = []

    def cell(self, j):
        return self.tri.tetrahedron(j)

    def name_cells(self):
        for cell in self.tri.tetrahedra():
            if not cell.description():
                self.next_name += 1
                cell.setDescription(str(self.next_name))

    def cells_by_name(self):
        return {cell.description(): cell for cell in self.tri.tetrahedra()}

    def vertex_handle(self, j, vertex):
        return self.cell(j).description(), vertex

    @staticmethod
    def edge_handle(edge, exclude=()):
        emb = next(e for e in edge.embeddings() if e.simplex().index() not in exclude)
        p = emb.vertices()
        return emb.simplex().description(), p[0], p[1]

    @staticmethod
    def face_handle(face, opposite=None, exclude=()):
        emb = next(e for e in face.embeddings() if e.simplex().index() not in exclude
                   and (opposite is None or e.simplex().vertex(e.vertices()[3]).index() == opposite))
        return emb.simplex().description(), emb.vertices()[3]

    @staticmethod
    def edge_materials(edge):
        return {edge.vertex(j).index() for j in range(2)}

    def axis(self, key, cells):
        name, a, b = self.axes[key]
        return cells[name].edge(a, b)

    def material_ids(self):
        cells = self.cells_by_name()
        return {key: cells[name].vertex(corner).index()
                for key, (name, corner) in self.points.items()}

    def station(self, i):
        cells = self.cells_by_name()

        def ref(key):
            name, corner = self.points[key]
            return cells[name].index(), corner

        name, a, b = self.ports[i]
        return private_lens(self.tri, ref("K"), ref("u"), ref("v"), ref(("station", i)),
                            (cells[name].index(), a, b))

    def flip(self, face):
        """Relocate marked corners before the affected tetrahedra disappear."""
        excluded = {e.simplex().index() for e in face.embeddings()}
        cells = self.cells_by_name()
        for key, (name, corner) in self.points.items():
            if cells[name].index() in excluded:
                vertex = cells[name].vertex(corner)
                e = next(e for e in vertex.embeddings() if e.simplex().index() not in excluded)
                self.points[key] = e.simplex().description(), e.vertex()
        for key, (name, _, _) in self.axes.items():
            if cells[name].index() in excluded:
                self.axes[key] = self.edge_handle(self.axis(key, cells), excluded)
        assert self.tri.pachner(face)
        self.name_cells()

    def lookup(self, station):
        flags, current = self.station(station)
        cells = self.cells_by_name()
        hubs = {self.axis(key, cells).index(): key for key in self.axes}
        assert current not in hubs
        u = self.material_ids()["u"]
        for emb in self.tri.edge(current).embeddings():
            cell = emb.simplex()
            a, b, c, f = [emb.vertices()[j] for j in range(4)]
            if cell.vertex(a).index() != u:
                a, b = b, a
            terminal = hubs.get(cell.edge(a, c).index())
            if terminal is not None:
                flags.append((cell.index(), f, (b, c, a)))
                break
        else:
            raise AssertionError("The source lost both one-edge ascents")
        shores = cap(self.tri, flags)
        assert len({point(self.tri, j, 2) for row in shores for j in row}) == 2
        switch(self.tri, shores[2])
        self.name_cells()
        self.points[("receipt", station)] = self.vertex_handle(shores[0][0], 3)
        return terminal

    def front_face(self, cells):
        name, facet = self.front
        return cells[name].triangle(facet)

    def print_across_front(self, previous, current):
        """The two positive moves restore both true hubs and keep the new receipt edge."""
        cells = self.cells_by_name()
        p = self.material_ids()
        face = self.front_face(cells)
        desired = {p[previous], p[current]}
        assert {e.simplex().vertex(e.vertices()[3]).index() for e in face.embeddings()} == desired
        self.flip(face)
        p = self.material_ids()
        span = {p["u"], p[previous], p[current]}
        face = next(f for f in self.tri.triangles()
                    if {f.vertex(k).index() for k in range(3)} == span
                    and {em.simplex().vertex(em.vertices()[3]).index() for em in f.embeddings()}
                    == {p["v"], p["T"]})
        self.flip(face)
        cells = self.cells_by_name()
        p = self.material_ids()
        desired = {p[previous], p[current]}
        face = next(f for f, _ in angular_faces(self.axis("r", cells), p["T"])
                    if self.axis("t", cells) in [f.edge(k) for k in range(3)]
                    and {e.simplex().vertex(e.vertices()[3]).index() for e in f.embeddings()}
                    == desired)
        self.front = self.face_handle(face, opposite=p[current])
        assert edges(self.tri, tuple(desired))

    def sweep(self, terminal, current, previous):
        total = 0
        while True:
            cells = self.cells_by_name()
            p = self.material_ids()
            cycle = list(self.axis(terminal, cells).embeddings())
            face = self.front_face(cells)
            start = next(i for i, e in enumerate(cycle) if e.simplex().triangle(e.vertices()[3]) == face)
            tips = [e.simplex().vertex(e.vertices()[2]).index() for e in cycle]
            size = len(cycle)
            if previous is None:
                _, sign = min((d, sign) for sign in (-1, 1) for d in range(1, size)
                              if tips[(start + d*sign) % size] == p[current])
            else:
                sign = -1 if cycle[start].simplex() == cells[self.front[0]] else 1
                assert tips[(start - sign) % size] == p[previous]
            after = (start + sign) % size
            if tips[after] == p[current]:
                if previous is None:
                    self.front = self.face_handle(face, opposite=p[current])
                else:
                    self.print_across_front(previous, current)
                    total += 2
                return total

            emb = cycle[after]
            erase = emb.simplex().triangle(emb.vertices()[3])
            lost = {e.simplex().index() for e in erase.embeddings()}
            self.front = self.face_handle(face, exclude=lost)
            self.flip(erase)
            total += 1

    def write(self, i):
        old_size = self.tri.size()
        previous = ("receipt", self.order[-1]) if self.order else None
        terminal = self.lookup(i)
        cost = self.sweep(terminal, ("receipt", i), previous)
        self.order.append(i)
        self.cost.append(cost)
        assert self.tri.size() == old_size + 8 + cost

    def check(self):
        ids = self.material_ids()
        for i in self.order:
            assert edges(self.tri, (ids["station", i], ids["receipt", i]))
        for i, j in pairwise(sorted(self.ports)):
            assert edges(self.tri, (ids["station", i], ids["station", j]))
        for i, j in pairwise(self.order):
            assert edges(self.tri, (ids["receipt", i], ids["receipt", j]))
        assert self.tri.isValid() and self.tri.isClosed() and self.tri.isSphere()


def verify(width, seed):
    writer = WheelWriter(width)
    order = list(writer.sites)
    Random(seed).shuffle(order)
    for i in order:
        writer.write(i)
    writer.check()
    print(f"Station order {order}, wheel moves {writer.cost}, {writer.tri.size()} tetrahedra.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("width", type=int, nargs="?", default=8)
    parser.add_argument("--seed", type=int, default=23)
    args = parser.parse_args()
    verify(args.width, args.seed)
