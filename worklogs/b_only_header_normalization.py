"""Rooted interval model with all three fresh non-b directions suppressed."""

from forward_tree_model import Model
from verify_external_cap_wrapper import promote


class BOnlyModel(Model):
    def audit(self):
        return super().audit(allow_equal_blue=True)

    def write_normalized(self, target, *, depths=(), far_only=False, join_far=False):
        path = self.path(target)
        source_token = path[0].token
        terminal_token = path[-1].token
        # The model tokens distinguish radial-copy provenance in this write.
        for i, node in enumerate(path):
            node.token = ('old-path', self.stage, i)
        length, chords = self.write(target, depths=list(depths), far_only=far_only)
        near, centre, far = self.last_births
        operations = 0
        if join_far and len(path) > 1:
            assert not depths
            old_root = next((v for v in far.children if v.token == path[0].token), None)
            old_end = next((v for v in far.children if v.token == path[-1].token), None)
            if old_root is not None and old_end is not None:
                far.children.remove(old_root)
                old_end.attach(old_root)
                old_end.refresh()
                far.refresh()
                operations += 1
        for wrapper in (far, centre, near):
            if not wrapper.mass:
                continue
            parent = wrapper.parent
            for child in list(wrapper.children):
                promote(parent, wrapper, child)
                operations += 1
        assert self.root.token == path[0].token
        self.root.token = source_token
        for node in self.root.children:
            if node.token == path[-1].token and len(path) > 1:
                node.token = terminal_token
        self.audit()
        return length, chords, operations


def run(order, *, far_only=False, join_far=False):
    model = BOnlyModel(len(order))
    total = [0, 0, 0]
    for q in order:
        before = model.path(q)
        for node in before:
            assert node.name[0] == 'b'
            if node.gap is not None:
                assert all(node.gap.hi < c.lo for c in node.children)
        row = model.write_normalized(q, far_only=far_only, join_far=join_far)
        total = [a+b for a,b in zip(total,row)]
    return dict(fan=total[0], chords=total[1], transfers=total[2])


def material(order, *, far_only=False):
    from iterated_owner_resets import vertex
    from maintained_owner_routes import forward_write
    from radial_branch_transfer import peel
    from spent_owner_far_merge import RayCarrier, tree_ids

    n = len(order)
    car, faces, model = RayCarrier.initial(2*n), set(), BOnlyModel(n)
    total = [0, 0, 0]
    for stage, q in enumerate(order):
        remaining = order[stage+1:]
        targets = [n+y for y in remaining]
        car, faces, length, chords, _ = forward_write(
            car, faces, stage, n+q, list(range(stage+1,n)), targets, stage,
            depths=[], far_only=far_only, raw_aliases=True)
        assert model.write(q, depths=[], far_only=far_only) == (length,chords)
        operations = 0
        for group in reversed(model.last_births):
            if not group.mass:
                continue
            parent = group.parent
            for child in sorted(group.children, key=lambda x: x.lo):
                ids = tree_ids(car, faces, model, stage+1, remaining, n)
                faces, _, _ = peel(car, faces, stage+1, targets, ids[group], n,
                                   raw_aliases=True, child_radial=ids[child])
                promote(parent, group, child)
                operations += 1
        if remaining:
            ids = tree_ids(car, faces, model, stage+1, remaining, n)
            assert all(vertex(car.b) in {car.tri.edge(e).vertex(i).index() for i in range(2)}
                       for e in ids.values())
        total = [a+b for a,b in zip(total,(length, chords, operations))]
    assert total == list(run(order, far_only=far_only).values())
    car.audit()
    return dict(fan=total[0], chords=total[1], transfers=total[2], tetrahedra=car.tri.size())


if __name__ == '__main__':
    order = (2, 4, 0, 3, 1, 5, 7, 6)
    print(material(order))
