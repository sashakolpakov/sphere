"""A one-red page with a blue loop, then suppression at a native payload."""

from iterated_owner_resets import vertex
from maintained_owner_routes import forward_write, path_to, port, root_paths
from radial_branch_transfer import peel
from spent_owner_far_merge import RayCarrier


def check():
    order = (2, 4, 0, 3, 1, 5, 7, 6)
    n = len(order)
    car, faces = RayCarrier.initial(2*n), set()
    used_loop = payload_retained = False
    for i, q in enumerate(order):
        rest = [n+y for y in order[i+1:]]
        if i == 1:
            root = port(car, i)[0]
            _, parents = root_paths(car, faces, root)
            path = path_to(parents, port(car, n+q)[0])
            assert len(path) == 1 and path[0][0] != path[0][1]
            f = car.tri.triangle(path[0][2])
            assert [f.vertex(j).index() for j in range(3)].count(vertex(car.b)) == 2
            for j in range(3):
                e = f.edge(j)
                if e.vertex(0) == e.vertex(1):
                    assert e.degree() == 2 and e.isValid()
                    used_loop = True
        car, faces, fan_length, _, _ = forward_write(
            car, faces, i, n+q, list(range(i+1, n)), rest, i, depths=[], raw_aliases=True)
        if i == 1:
            assert fan_length == 3
        if i == 0:
            # Contract the logical four-step return to a single b-to-b page.
            for expected in (4, 3, 2):
                root = port(car, 1)[0]
                _, parents = root_paths(car, faces, root)
                path = path_to(parents, port(car, n+4)[0])
                assert len(path) == expected
                faces, _, _ = peel(car, faces, 1, rest, path[0][1], n, raw_aliases=True)
        if i == 2:
            root = port(car, i+1)[0]
            graph, _ = root_paths(car, faces, root)
            land = {y: port(car,y)[0] for y in rest}
            mid, = {u for u in land.values() if u != root and len(graph[u]) > 1}
            payload = [y for y, end in land.items() if end == mid]
            children = len(graph[mid])-1
            while children:
                faces, mid, _ = peel(car, faces, i+1, rest, mid, n,
                                     raw_aliases=True, retain_payload=True)
                children -= 1
            root = port(car, i+1)[0]
            graph, _ = root_paths(car, faces, root)
            assert {port(car,y)[0] for y in payload} == {mid}
            assert len(graph[mid]) == 1
            payload_retained = True
    car.audit()
    assert used_loop and payload_retained
    return dict(writes=n, next_meridian_fan=3, payload_retained=payload_retained,
                tetrahedra=car.tri.size(), matching=car.read_pairs() ==
                {frozenset((i,n+y)) for i,y in enumerate(order)})


if __name__ == '__main__':
    print(check())
