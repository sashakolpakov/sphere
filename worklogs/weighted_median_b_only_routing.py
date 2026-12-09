"""Weighted-median consolidation, with an optional occurrence-level sphere replay."""

from copy import copy

from b_only_header_normalization import BOnlyModel
from verify_external_cap_wrapper import promote, refresh


class MedianRouting:
    def __init__(self, count, material=False):
        self.count = count
        self.model = BOnlyModel(count)
        self.faces = set()
        self.car = None
        if material:
            from spent_owner_far_merge import RayCarrier
            self.car = RayCarrier.initial(2 * count)
        self.fan = self.degree_sum = self.pillows = self.both_sides_payloads = 0

    def physical(self):
        from spent_owner_far_merge import tree_ids
        return tree_ids(self.car, self.faces, self.model, self.stage + 1,
                        self.future, self.count)

    def peel(self, wrapper, child):
        if self.car is not None:
            from radial_branch_transfer import peel
            edges = self.physical()
            self.faces, _, _ = peel(self.car, self.faces, self.stage + 1,
                                    self.targets, edges[wrapper], self.count,
                                    raw_aliases=True, child_radial=edges[child])
        promote(wrapper.parent, wrapper, child)

    def split(self, wrapper, chosen, lower, upper):
        if self.car is not None:
            from verify_interior_radial_owner_split import interior_split
            self.faces, high = interior_split(self.car, self.faces, self.model,
                                              self.stage + 1, self.future,
                                              self.count, wrapper, chosen)
            assert set(wrapper.children) == set(lower)
            assert set(high.children) == set(upper)
            return high
        parent = wrapper.parent
        high = copy(wrapper)
        wrapper.children = []
        high.children = []
        for item in lower:
            wrapper.attach(item)
        for item in upper:
            high.attach(item)
        wrapper.refresh()
        high.refresh()
        parent.attach(high)
        parent.attach(chosen)
        refresh(parent)
        return high

    def outside_flank(self, ray, rc, rf, addresses):
        common = {i for i, _ in addresses[rc]} & {i for i, _ in addresses[rf]}
        inner, = common
        return next((i, face) for i, face in addresses[rc] if i != inner)

    def attach_side(self, chosen, side):
        """Cut the one-tet angle adjacent to the freshly made incoming RC."""
        if self.car is not None:
            from iterated_owner_resets import vertex
            from maintained_owner_routes import face_addresses, port, root_paths
            tri = self.car.tri
            ids = self.physical()
            root = port(self.car, self.stage + 1)[0]
            _, parents = root_paths(self.car, self.faces, root)
            ray = ids[chosen.parent]
            rc, rf = parents[ids[chosen]][2], parents[ids[side]][2]
            addresses = face_addresses(tri, self.faces)
            t, f = self.outside_flank(ray, rc, rf, addresses)
            keep_rc = tri.tetrahedron(t), f
            unchanged = [(tri.tetrahedron(flanks[0][0]), flanks[0][1])
                         for i, flanks in addresses.items() if i not in (rc, rf)]
            first, second = tri.triangle(rc), tri.triangle(rf)
            def at_ray(face):
                result, = [j for j in range(3) if face.edge(j).index() == ray]
                return result
            size = tri.size()
            assert tri.move02(first, at_ray(first), second, at_ray(second))
            cell, other = tri.tetrahedron(size), tri.tetrahedron(size + 1)
            pole = vertex(self.car.v)
            shortcut, = [cell.triangle(j) for j in range(4)
                         if cell.adjacentTetrahedron(j) == other and
                         any(cell.vertex(i).index() == pole for i in range(4) if i != j)]
            self.faces = {t.triangle(j).index() for t, j in [keep_rc, *unchanged]}
            self.faces.add(shortcut.index())
        parent = chosen.parent
        assert parent is side.parent
        parent.children.remove(side)
        chosen.attach(side)
        refresh(chosen)
        if self.car is not None:
            from maintained_owner_routes import gap_audit
            self.physical()
            gap_audit(self.car, self.faces)

    def consolidate(self, wrapper):
        assert wrapper.gap is None
        items = sorted(wrapper.children, key=lambda node: node.lo)
        half = (sum(item.mass for item in items) + 1) // 2
        pos = 0
        while items[pos].mass < half:
            half -= items[pos].mass
            pos += 1
        chosen = items[pos]
        sides = []
        if 0 < pos < len(items) - 1:
            self.both_sides_payloads += int(chosen.gap is not None)
            high = self.split(wrapper, chosen, items[:pos], items[pos + 1:])
            sides = [wrapper, high]
        else:
            self.peel(wrapper, chosen)
            if len(items) > 1:
                sides = [wrapper]
        self.pillows += 1 + len(sides)
        for side in sides:
            self.attach_side(chosen, side)
        for side in sides:
            self.consolidate(side)

    def finish_root(self, newborn, stage, old_degree):
        if newborn is None or not stage:
            return
        degree = len(newborn.children)
        assert newborn.parent is self.model.root and degree
        self.degree_sum += degree
        self.consolidate(newborn)
        assert len(self.model.root.children) <= old_degree - degree + 4

    def run(self, permutation):
        from maintained_owner_routes import forward_write
        assert permutation[0] == 0
        for stage, target in enumerate(permutation):
            self.stage = stage
            self.future = permutation[stage + 1:]
            self.targets = [self.count + x for x in self.future]
            root = self.model.root
            old_degree = len(root.children)
            token = root.token = object()
            if self.car is not None:
                self.car, self.faces, length, _, _ = forward_write(
                    self.car, self.faces, stage, self.count + target,
                    list(range(stage + 1, self.count)), self.targets, stage,
                    depths=[], raw_aliases=True)
            raw, chords = self.model.write(target, depths=[])
            assert not chords
            if self.car is not None:
                assert raw == length
            self.fan += raw
            near, centre, far = self.model.last_births
            newborn = next((c for c in far.children if c.token is token), None)
            for header in (far, centre, near):
                if header.mass:
                    for child in sorted(header.children, key=lambda node: node.lo):
                        self.peel(header, child)
            self.finish_root(newborn, stage, old_degree)
            if self.future:
                self.model.audit()
                if self.car is not None:
                    self.physical()
                    self.car.audit()
        result = dict(writes=len(permutation), ordinary_sectors=self.fan,
                      far_degree_sum=self.degree_sum, median_pillows=self.pillows,
                      two_sided_native_medians=self.both_sides_payloads)
        if self.car is not None:
            assert self.car.read_pairs() == {frozenset((i, self.count + x))
                                             for i, x in enumerate(permutation)}
            assert all(t.isSphere() for t in self.car.tri.triangulateComponents())
            result['sphere_cells'] = self.car.tri.size()
        return result


if __name__ == '__main__':
    order = [0, 4, 8, 12, 16, 2, 11, 5, 15, 6, 1, 10, 14, 7, 3, 17, 9, 13]
    run = MedianRouting(len(order), material=True).run(order)
    assert run['two_sided_native_medians'] > 0
    print(run)
