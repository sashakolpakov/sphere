"""One root slot, using adjacent sibling attachments on up to four pieces."""

from weighted_median_b_only_routing import MedianRouting


class SingleRootMedian(MedianRouting):
    def outside_flank(self, ray, rc, rf, addresses):
        from maintained_owner_routes import port, root_paths
        import regina
        tri = self.car.tri
        assert ray == port(self.car, self.stage + 1)[0]
        _, parents = root_paths(self.car, self.faces, ray)
        guarded = {e[2] for e in parents.values() if e is not None and e[0] == ray}
        guarded.difference_update((rc, rf))
        for source in range(self.stage + 1, self.count):
            page = port(self.car, source)
            assert page[0] == ray
            guarded.add(page[2])
        if self.car.target_rail() == ray:
            for cells, names in self.car.seeds.values():
                guarded.add(cells['S1'].triangle(names['S1'].index('w')).index())
        outside = []
        num = regina.Edge3.edgeNumber
        for start, boundary in addresses[rc]:
            tet = tri.tetrahedron(start)
            edge, = [(i, j) for i in range(4) for j in range(i + 1, 4)
                     if boundary not in (i, j) and tet.edge(num[i][j]).index() == ray]
            entry = boundary
            seen = set()
            for _ in range(tri.edge(ray).degree()):
                exit_face, = set(range(4)) - set(edge) - {entry}
                current = tet.triangle(exit_face).index()
                if current == rf:
                    break
                assert current != rc
                seen.add(current)
                glue = tet.adjacentGluing(exit_face)
                edge = tuple(glue[i] for i in edge)
                entry = glue[exit_face]
                tet = tet.adjacentTetrahedron(exit_face)
            else:
                raise AssertionError('The two root flanks must delimit two intervals')
            if seen & guarded:
                outside.append((start, boundary))
        assert len(outside) == 1, (ray, rc, rf, outside)
        return outside[0]

    def finish_root(self, newborn, stage, old_degree):
        if not stage:
            assert len(self.model.root.children) == int(bool(self.future))
            return
        assert old_degree == 1
        if newborn is not None:
            assert newborn.gap is None and len(newborn.children) == 1
            self.peel(newborn, newborn.children[0])
            self.pillows += 1
        items = sorted(self.model.root.children, key=lambda node: node.lo)
        assert len(items) <= 4
        self.degree_sum += len(items)

        def gather(pieces):
            if len(pieces) == 1:
                return pieces[0]
            half = (1 + sum(item.mass for item in pieces)) // 2
            pos = 0
            while pieces[pos].mass < half:
                half -= pieces[pos].mass
                pos += 1
            centre = pieces[pos]
            left = gather(pieces[:pos]) if pos else None
            right = gather(pieces[pos + 1:]) if pos + 1 < len(pieces) else None
            if left is not None and right is not None and centre.gap is not None:
                self.both_sides_payloads += 1
            for side in (left, right):
                if side is not None:
                    self.attach_side(centre, side)
                    self.pillows += 1
            return centre

        if items:
            selected = gather(items)
            assert self.model.root.children == [selected]


if __name__ == '__main__':
    order = [0, 8, 4, 2, 3, 6, 1, 7, 5]
    run = SingleRootMedian(len(order), material=True).run(order)
    assert run['two_sided_native_medians'] > 0
    print(run)
