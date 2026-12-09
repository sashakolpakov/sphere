"""Replay one-sided left-funnel anchors on physical Regina lookup faces."""
from forward_tree_model import Model
from dyadic_owner_routing import audit_unspent_target_blocks
from iterated_owner_resets import Carrier, vertex
from maintained_owner_routes import forward_write, path_to, port, root_paths, target_words


def groups(history, query):
    largest_lower, least_upper = -1, float('inf')
    runs = []
    for index in reversed(range(len(history))):
        value = history[index]
        if value > query:
            least_upper = min(least_upper, value)
        elif value > largest_lower:
            if runs and runs[-1][0] == least_upper:
                runs[-1] = least_upper, index
            else:
                runs.append((least_upper, index))
            largest_lower = value
    return runs


def stack(history, ceiling):
    frames = []
    for index, value in enumerate(history):
        if value < ceiling:
            while frames and history[frames[-1]] < value:
                frames.pop()
            frames.append(index)
    return frames


def frame_depth(model, target, stage):
    hits = [j for j, node in enumerate(model.path(target))
            if node.token == ('owner-', stage)]
    assert len(hits) == 1, (target, stage, hits)
    return hits[0]


def gaps(model, history, target):
    frames = [None, *stack(history, target)]
    depths = [len(model.path(target)) - 1]
    depths.extend(frame_depth(model, target, stage) for stage in frames[1:])
    assert all(a >= b for a, b in zip(depths, depths[1:]))
    if frames[-1] is not None:
        assert depths[-1] == 3
        assert depths[0] - depths[1] == 1
    else:
        assert depths == [0]
    return {frame: a-b for frame, a, b in zip(frames, depths, depths[1:])}


def compare_paths(carrier, faces, model, source, remaining, n):
    material_root = port(carrier, source)[0]
    _, parents = root_paths(carrier, faces, material_root)
    owners = [n+y for y in remaining]
    words = target_words(carrier, parents, material_root, owners, carrier.records, True)
    ids, reverse_ids = {}, {}
    for y in remaining:
        nodes = model.path(y)
        steps = path_to(parents, port(carrier, n+y)[0])
        edges = [material_root, *(e[1] for e in steps)]
        assert [node.name for node in nodes] == words[n+y]
        assert len(nodes) == len(edges)
        for node, edge in zip(nodes, edges):
            assert ids.setdefault(node, edge) == edge
            assert reverse_ids.setdefault(edge, node) is node
    assert set(reverse_ids) == set(parents) and len(ids) == model.audit()
    return ids


def check(order, material=True):
    n = len(order)
    assert sorted(order) == list(range(n))
    model = Model(n)
    if material:
        carrier, faces = Carrier.initial(2*n), set()
    history = []
    rows = []
    for step, query in enumerate(order):
        future = order[step+1:]
        path = model.path(query)
        runs = groups(history, query)
        all_depths = {i: frame_depth(model, query, i) for _, i in runs}
        internal = sorted(d for d in all_depths.values() if 0 < d < len(path)-1)
        near = {y: [node.token for node in model.path(y)] for y in future if y < query}
        prior_gaps = {y: gaps(model, history, y) for y in future}
        for y in future:
            if y < query:
                continue
            popped = [p for p in stack(history, y) if history[p] < query]
            if popped:
                old = popped[0]
                assert old == min(i for blocker, i in runs if blocker > y)
                depth = all_depths[old]
                assert path[depth] is model.path(y)[depth]
        if material:
            genuine = compare_paths(carrier, faces, model, step, order[step:], n)
            real_path = [genuine[node] for node in path]
            for _, i in runs:
                radial = carrier.tri.edge(real_path[all_depths[i]])
                assert {radial.vertex(j).index() for j in range(2)} == {
                    vertex(carrier.v), vertex(carrier.owners[i])}
        cost, chords = model.write(query, depths=internal, far_only=True)
        if material:
            carrier, faces, observed, num, degree = forward_write(
                carrier, faces, step, n+query, list(range(step+1, n)),
                [n+y for y in future], step, depths=internal, far_only=True)
            assert (observed, num) == (cost, chords) and degree <= 4
            audit_unspent_target_blocks(carrier, n)
        history.append(query)
        for y in future:
            if y in near:
                assert [node.token for node in model.path(y)] == near[y]
            after = gaps(model, history, y)
            before = prior_gaps[y]
            for frame in before.keys() & after.keys():
                assert after[frame] <= before[frame] + 4
            for frame in after.keys() - before.keys():
                assert after[frame] <= 4
        rows.append((cost, chords, len(runs)))
    if material:
        # The maintained carrier includes the separately discarded sphere bubbles.
        carrier.audit(False)
    return rows


if __name__ == '__main__':
    fixture = (10, 0, 7, 2, 9, 5, 1, 8, 3, 11, 4, 6)
    rows = check(fixture)
    assert max(runs for _, _, runs in rows) >= 2
    print(dict(queries=len(rows), traffic=sum(row[0] for row in rows),
               chords=sum(row[1] for row in rows), max_runs=max(row[2] for row in rows)))
