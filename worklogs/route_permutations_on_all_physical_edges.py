"""Route an indexed permutation by 0-to-2 moves across adjacent physical edges."""
import argparse
from collections import defaultdict, deque
import json
from pathlib import Path
import random

from verify_interleaved_two_hub_reset import R, ed, point
from verify_material_chord_reset import cycle_join, v_link_table


def endpoints(edge):
    return tuple(sorted((edge.vertex(0).index(), edge.vertex(1).index())))


def find_route(t, x, y, protected):
    incident = defaultdict(list)
    starts, ends = set(), set()
    for face in t.triangles():
        names = [face.vertex(j).index() for j in range(3)]
        if protected in names:
            continue
        if x in names:
            if y not in names:
                starts.add(face.edge(names.index(x)).index())
            continue
        if y in names:
            ends.add(face.edge(names.index(y)).index())
            continue
        edges = [face.edge(j).index() for j in range(3)]
        for edge in edges:
            incident[edge].append((edges, face.index()))

    prev = {edge: None for edge in sorted(starts)}
    queue = deque(prev)
    while queue:
        edge = queue.popleft()
        if edge in ends:
            path, faces = [edge], []
            while prev[edge] is not None:
                edge, face_id = prev[edge]
                faces.append(face_id)
                path.append(edge)
            path.reverse()
            faces.reverse()
            references = []
            for edge_id in path:
                emb = t.edge(edge_id).embedding(0)
                perm = emb.vertices()
                references.append((emb.simplex().index(), perm[0], perm[1]))
            transfers = []
            for face_id in faces:
                emb = t.triangle(face_id).embedding(0)
                transfers.append((emb.simplex().index(), emb.vertices()[3]))
            return references, transfers
        for neighbours, face_id in incident[edge]:
            for neighbour in neighbours:
                if neighbour not in prev:
                    prev[neighbour] = edge, face_id
                    queue.append(neighbour)
    raise ValueError("no carrier path in the allowed triangle set")


def move_with_tip(t, axis_ref, source, *, transfer=None, target=None):
    axis = ed(t, *axis_ref)
    source_name = point(t, *source)
    face_id = None if transfer is None else t.tetrahedron(transfer[0]).triangle(transfer[1]).index()
    target_name = None if target is None else point(t, *target)
    in_port = out_port = None
    for j, emb in enumerate(axis.embeddings()):
        tet, local = emb.simplex(), emb.vertices()
        name = tet.vertex(local[2]).index()
        if name == source_name:
            in_port = j
        if name == target_name or (face_id is not None and tet.triangle(local[3]).index() == face_id):
            out_port = j
    assert in_port is not None and out_port is not None and in_port != out_port
    assert t.zeroTwoMove(axis, in_port, out_port)


def run(n, pairs, keep_index, native):
    t = cycle_join(n)
    v = (2*n, 1)
    reference = v_link_table(t, v, t.size()) if keep_index else None
    ordered = [(i, 2) for i in range(2*n)]
    costs = []
    for a, b in pairs:
        start, finish = ordered[2*a], ordered[2*b+1]
        x, y = point(t, *start), point(t, *finish)
        if any(endpoints(e) == tuple(sorted((x, y))) for e in t.edges()):
            costs.append(0)
            continue
        path, transfers = find_route(t, x, y, point(t, *v) if keep_index else None)
        for axis_ref, face in zip(path, transfers):
            move_with_tip(t, axis_ref, start, transfer=face)
        move_with_tip(t, path[-1], start, target=finish)
        costs.append(len(path))
        assert any(endpoints(e) == tuple(sorted((point(t, *start), point(t, *finish))))
                   for e in t.edges())
        if native:
            assert t.isValid() and t.isSphere()
    names = [point(t, *r) for r in ordered]
    edges = {endpoints(e) for e in t.edges()}
    assert all(tuple(sorted((names[2*a], names[2*b+1]))) in edges for a, b in pairs)
    assert all(tuple(sorted((names[i], names[(i+1) % (2*n)]))) in edges for i in range(2*n))
    assert t.countVertices() == 2*n+4 and t.size() == 8*n+2*sum(costs)
    if keep_index:
        assert reference == v_link_table(t, v, 8*n)
    if native:
        anon = R.Triangulation3.fromIsoSig(t.isoSig())
        assert anon.isValid() and anon.isSphere() and anon.size() == t.size()
        assert all(len({tet.vertex(j).index() for j in range(4)}) == 4 for tet in anon.tetrahedra())
    return dict(n=n, requested_pairs=len(pairs), protected_index=keep_index, visits=sum(costs), tetrahedra=t.size(),
                maximum_visits=max(costs), already_adjacent=costs.count(0), costs=costs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sizes', nargs='+', type=int, default=[12])
    parser.add_argument('--seeds', type=int, default=1)
    parser.add_argument('--sample-edges', type=int, metavar='DEGREE',
                        help='sample n times DEGREE distinct pairs uniformly from the n-by-n grid')
    parser.add_argument('--protect-index', action='store_true')
    parser.add_argument('--native', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    records = []
    for n in args.sizes:
        for seed in range(args.seeds):
            rng = random.Random(seed)
            if args.sample_edges is None:
                permutation = list(range(n))
                rng.shuffle(permutation)
                pairs = list(enumerate(permutation))
            else:
                if not 1 <= args.sample_edges <= n:
                    parser.error('--sample-edges must be between 1 and each requested size')
                pairs = [divmod(i, n) for i in rng.sample(range(n*n), n*args.sample_edges)]
            row = run(n, pairs, args.protect_index, args.native)
            row['seed'] = seed
            records.append(row)
            print(json.dumps({k: v for k, v in row.items() if k != 'costs'}), flush=True)
    if args.output:
        args.output.write_text(json.dumps(records, indent=2)+'\n')


if __name__ == '__main__':
    main()
