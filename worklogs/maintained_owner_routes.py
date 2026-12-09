"""Replay the forward-chunk routing tree on physical one-red lookup faces."""
from collections import Counter, defaultdict, deque
from random import Random

import regina as R

from dyadic_owner_routing import audit_unspent_target_blocks, fresh_fan_chords, paired_interleaving
from edge_cycle_filling import fill_edge_cycle
from iterated_owner_resets import Carrier, arc, live_gaps, reverse, vertex


def port(carrier, owner):
    tet, face = carrier.pages[owner]
    return arc(carrier.tri, tet.triangle(face), vertex(carrier.v), vertex(carrier.b))


def face_arcs(carrier, faces):
    pole = vertex(carrier.v)
    graph = defaultdict(list)
    for idx in faces:
        face = carrier.tri.triangle(idx)
        start = next(face.vertex(k).index() for k in range(3) if face.vertex(k).index() != pole)
        e = arc(carrier.tri, face, pole, start)
        graph[e[0]].append(e)
        graph[e[1]].append(reverse(e))
    return graph


def root_paths(carrier, faces, root):
    graph = face_arcs(carrier, faces)
    parents, queue = {root: None}, deque([root])
    while queue:
        u = queue.popleft()
        for e in graph[u]:
            if e[1] not in parents:
                parents[e[1]] = e
                queue.append(e[1])
    assert len(parents) == len(faces) + 1 and set(graph) <= set(parents)
    return graph, parents


def path_to(parents, target):
    path = []
    while parents[target] is not None:
        e = parents[target]
        path.append(e)
        target = e[0]
    return list(reversed(path))


def prune(carrier, faces, root, terminals):
    _, parents = root_paths(carrier, faces, root)
    assert terminals <= set(parents)
    kept = set()
    for target in terminals:
        while target != root:
            e = parents[target]
            if e[2] in kept:
                break
            kept.add(e[2])
            target = e[0]
    return kept


def face_addresses(tri, faces):
    return {idx: [(e.simplex().index(), e.face()) for e in tri.triangle(idx).embeddings()]
            for idx in faces}


def ideal_tree(carrier, faces, left, right):
    # Preserve both flanks through local simplification and tetrahedron renumbering.
    saved = face_addresses(carrier.tri, faces)
    for i in {t for sides in saved.values() for t, _ in sides}:
        tet = carrier.tri.tetrahedron(i)
        tet.setDescription(f'forward-id|{i}|' + tet.description())
    ideal = carrier.ideal_write(left, right)
    ideal.audit(True)
    remapped = {}
    for t in ideal.tri.tetrahedra():
        if t.description().startswith('forward-id|'):
            _, i, original = t.description().split('|', 2)
            remapped[int(i)] = t
            t.setDescription(original)
    result = set()
    for sides in saved.values():
        hits = {remapped[i].triangle(f).index() for i, f in sides if i in remapped}
        assert len(hits) == 1, 'Prior tree face was lost or split by the ideal surgery'
        result.update(hits)
    assert len(result) == len(faces)
    return ideal, result


def gap_audit(carrier, faces):
    active, gaps = live_gaps(carrier)
    if active is None:
        return
    cuts = {gaps[e[2]] for e in face_arcs(carrier, faces)[active]}
    for i in carrier.seeds:
        e = port(carrier, i)
        if active in e[:2]:
            cuts.add(gaps[e[2]])
    assert len(cuts) <= 1, 'Protected unopened tip interval was crossed'


def target_words(carrier, parents, root, targets, records, include_b=False):
    """Read historical true names, omitting b and any excluded fresh record."""
    pole = vertex(carrier.v)
    names = {vertex(carrier.owners[i]): ('owner', i) for i, _, _ in records}
    names.update({vertex(m): ('centre', i) for i, _, m in records})
    if include_b:
        names[vertex(carrier.b)] = ('b', 0)
    result = {}
    for target in targets:
        end = port(carrier, target)[0]
        material = [root] + [e[1] for e in path_to(parents, end)]
        word = []
        for k in material:
            edge = carrier.tri.edge(k)
            tip = next(edge.vertex(j).index() for j in range(2) if edge.vertex(j).index() != pole)
            if tip in names:
                word.append(names[tip])
        result[target] = word
    return result


def forward_write(carrier, tree, left, right, next_sources, next_targets, stage, depths=None, *, grouped=False, projected_far=False, far_only=False, raw_aliases=False):
    ideal, tree = ideal_tree(carrier, tree, left, right)
    first, last = port(ideal, left), reverse(port(ideal, right))
    assert first[1] == last[0]
    gap_audit(ideal, tree | {first[2], last[2]})
    _, parents = root_paths(ideal, tree, first[0])
    old_words = target_words(ideal, parents, first[0], next_targets, ideal.records[:-1])
    if grouped or raw_aliases:
        # A radial group can repeat an old blue vertex name. Compare actual edge
        # occurrences through the fill, using the surviving old tetrahedral corners.
        old_labels = {target: [e[3] for e in path_to(parents, port(ideal, target)[0])]
                      for target in next_targets}
    path = path_to(parents, last[1])
    if far_only and (projected_far or grouped or depths is None):
        raise ValueError("A one-sided forward schedule requires explicit chord depths")
    if projected_far:
        if depths is not None or grouped:
            raise ValueError("Projected far stars determine their own occupied chords")
        # Only larger keys use this star. Count their actual last common
        # station on the queried path; endpoints already have native pages.
        far_ends = set()
        for target in next_targets:
            if target <= right:
                continue
            other = path_to(parents, port(ideal, target)[0])
            length_common = 0
            for here, there in zip(path, other):
                if here[2] != there[2]:
                    break
                length_common += 1
            far_ends.add(length_common)
        depths = sorted(d for d in far_ends if 0 < d < len(path))
    cycle = [first, last] + [reverse(e) for e in reversed(path)]
    num = R.Edge3.edgeNumber
    blue_use = Counter(ideal.tri.tetrahedron(t).edge(num[i][j]).index()
                       for _, _, _, (t, _, i, j) in cycle)
    degree = max(blue_use.values())
    assert degree <= 4
    left_over = face_addresses(ideal.tri, tree - {e[2] for e in path})
    size, length, distance = ideal.tri.size(), len(cycle), len(path)
    out = fill_edge_cycle(ideal.tri, [e[3] for e in cycle])
    final = ideal.transport(out, lambda t: out.tetrahedron(t.index()))
    for i in range(size, size + length):
        out.tetrahedron(i).setDescription('fill-fan')
    chords = fresh_fan_chords(final, left, length, stage, next_sources, depths, raw_aliases=raw_aliases)
    if not next_sources:
        return final, set(), length, chords, degree

    tree = {out.tetrahedron(sides[0][0]).triangle(sides[0][1]).index()
            for sides in left_over.values()}
    def banks(t):
        tree.update(out.tetrahedron(t).triangle(f).index() for f in (0, 1))

    if projected_far or far_only:
        # V occurs twice in the ordinary row. These bank indices are corner
        # indices, while triangle(k) denotes the face opposite corner k.
        root = port(final, next_sources[0])[0]
        first_cell = out.tetrahedron(size)
        near, = [i for i in (0, 1) if first_cell.edge(num[i][2]).index() == root]
        far = 1 - near
        for i in (0, *range(2, length)):
            tree.add(out.tetrahedron(size + i).triangle(far).index())
        if far_only:
            # Keep the old near path, and only the uncut forward intervals on far.
            far_ends = {0, distance}
            landmarks = {*far_ends, *depths}
            for depth in range(1, distance + 1):
                if depth not in landmarks:
                    tree.add(out.tetrahedron(size + length - depth).triangle(near).index())
        if 0 in far_ends:
            tree.add(first_cell.triangle(near).index())
        if distance and distance in far_ends:
            tree.add(out.tetrahedron(size + 1).triangle(near).index())
        far_owner = first_cell.edge(num[far][3]).index()
        for j in range(chords):
            pillow = out.tetrahedron(size + length + 2*j)
            options = []
            for k in range(4):
                f = pillow.triangle(k)
                if (pillow.vertex(k).index() == vertex(final.v) and
                        far_owner in {f.edge(i).index() for i in range(3)}):
                    options.append(f.index())
            assert len(options) == 1
            tree.add(options[0])
    else:
        # Native endpoint pages, then the actual chord faces and forward intervals.
        banks(size)
        landmarks = {0, distance}
        if distance:
            banks(size + 1)
        chosen = [2**j for j in range(chords)] if depths is None else depths
        assert len(chosen) == chords
        for j, depth in enumerate(chosen):
            landmarks.add(depth)
            tet = out.tetrahedron(size + length + 2*j)
            tree.update(tet.triangle(f).index() for f in range(4)
                        if tet.vertex(f).index() == vertex(final.v))
        for depth in range(1, distance + 1):
            if depth not in landmarks:
                banks(size + length - depth)
    g, mid, pole = vertex(final.owners[left]), vertex(final.records[-1][2]), vertex(final.v)
    bridge = {}
    for face in out.triangles():
        if {face.vertex(k).index() for k in range(3)} == {g, mid, pole}:
            step = arc(out, face, pole, g)
            bridge.setdefault(step[:2], face.index())
    assert len(bridge) == 2 and len({dest for _, dest in bridge}) == 1
    tree.update(bridge.values())
    roots = {port(final, i)[0] for i in next_sources}
    assert len(roots) == 1
    root, = roots
    terminals = {port(final, i)[0] for i in next_targets}
    tree = prune(final, tree, root, terminals)
    gap_audit(final, tree)
    _, parents = root_paths(final, tree, root)
    new_words = target_words(final, parents, root, next_targets, final.records)
    for target, word in new_words.items():
        counts = Counter(word)
        if not (grouped or raw_aliases):
            assert all(n <= (2 if kind == 'owner' else 1) for (kind, _), n in counts.items())
        old = iter(old_words[target])
        for letter in word:
            if letter[1] != left:
                assert letter in old, 'History on the transported target path is not a subsequence'
    if grouped or raw_aliases:
        def blue_index(corners):
            t, _, i, j = corners
            return out.tetrahedron(t).edge(R.Edge3.edgeNumber[i][j]).index()

        old_words = {target: [blue_index(e) for e in word] for target, word in old_labels.items()}
        historical = {label for word in old_words.values() for label in word}
        for target, before in old_words.items():
            steps = path_to(parents, port(final, target)[0])
            current = [blue_index(e[3]) for e in steps]
            old = iter(before)
            assert all(label in old for label in current if label in historical)
            assert max(Counter(current).values(), default=0) <= 4
    return final, tree, length, chords, degree


def check(count=15, seed=1729, random_order=False, model_check=False, level_sweep=False,
          anchor_schedule=None, target_order=None):
    if level_sweep and random_order:
        raise ValueError("Level sweeps require the paired level order")
    if anchor_schedule is not None:
        if level_sweep or len(anchor_schedule) != count:
            raise ValueError("An explicit schedule needs one anchor list per write and no level sweep")
    use_model = model_check or level_sweep or anchor_schedule is not None
    rng = Random(seed)
    targets = list(range(count, 2*count))
    if target_order is not None:
        if random_order or level_sweep or sorted(target_order) != list(range(count)):
            raise ValueError('An explicit target order must permute the native right sites')
        targets = [count + target for target in target_order]
    elif random_order:
        rng.shuffle(targets)
    else:
        targets = paired_interleaving(targets, rng)
    carrier = Carrier.initial(2*count)
    tree, rows = set(), []
    if use_model:
        from forward_tree_model import Model
        model = Model(count)
    for left, right in enumerate(targets):
        chosen = None if anchor_schedule is None else anchor_schedule[left]
        if use_model:
            if level_sweep and left & (left+1) == 0:
                model.freeze()
            expected = model.write(right-count, sweep=level_sweep, depths=chosen)
            if level_sweep:
                chosen = model.last_anchors
        carrier, tree, length, num, degree = forward_write(
            carrier, tree, left, right, list(range(left+1, count)), targets[left+1:], left, chosen)
        audit_unspent_target_blocks(carrier, count)
        if use_model:
            assert expected == (length, num)
            model.audit()
            if left+1 < count:
                root = port(carrier, left+1)[0]
                _, parents = root_paths(carrier, tree, root)
                words = target_words(carrier, parents, root, targets[left+1:], carrier.records, True)
                ids, reverse_ids = {}, {}
                for target, word in words.items():
                    nodes = model.path(target-count)
                    assert [node.name for node in nodes] == word, (left, target)
                    real = [root] + [e[1] for e in path_to(parents, port(carrier, target)[0])]
                    assert len(nodes) == len(real)
                    for node, radial in zip(nodes, real):
                        key = id(node)
                        assert ids.setdefault(key, radial) == radial, (left, target, 'model node split')
                        assert reverse_ids.setdefault(radial, key) == key, (left, target, 'radial edges merged')
                assert set(reverse_ids) == set(parents)
                assert len(ids) == model.audit()
        rows.append((length, num, degree))
    return dict(targets=targets, rows=rows, total_length=sum(r[0] for r in rows),
                total_chords=sum(r[1] for r in rows), max_multiplicity=max(r[2] for r in rows))


if __name__ == '__main__':
    import argparse, json
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--count', type=int, default=15)
    args.add_argument('--seed', type=int, default=1729)
    args.add_argument('--random-order', action='store_true')
    args.add_argument('--model-check', action='store_true')
    args.add_argument('--level-sweep', action='store_true')
    a = args.parse_args()
    print(json.dumps(check(a.count, a.seed, a.random_order, a.model_check, a.level_sweep), indent=2))
