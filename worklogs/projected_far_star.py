"""Compare actual material and occupied-diagonal far stars after each complete write."""
import json

from iterated_owner_resets import Carrier, vertex
from maintained_owner_routes import forward_write, path_to, port, root_paths
from one_sided_hub_refunds import write


def projected_paths(carrier, faces, source, targets):
    root = port(carrier, source)[0]
    _, parents = root_paths(carrier, faces, root)
    v = vertex(carrier.v)
    names = {vertex(carrier.b): 'b'}
    for i, j, middle in carrier.records:
        names[vertex(carrier.owners[i])] = ('G', i)
        names[vertex(middle)] = ('M', i)
    for i, corner in enumerate(carrier.hubs):
        names[vertex(corner)] = ('P', i)
    result = {}
    for target in targets:
        ids = [root] + [e[1] for e in path_to(parents, port(carrier, target)[0])]
        stations, words = [], []
        for index in ids:
            edge = carrier.tri.edge(index)
            end = next(edge.vertex(i).index() for i in range(2) if edge.vertex(i).index() != v)
            letter = names[end]
            if letter[0] == 'P':
                letter = ('G', letter[1])
                if words and words[-1] == letter:
                    stations[-1] = index
                    continue
            words.append(letter)
            stations.append(index)
        result[target] = stations, words
    return result


def check(order=(0, 3, 1, 2, 4)):
    n = len(order)
    records = [n + i for i in order]
    ordinary, material = Carrier.initial(2*n), Carrier.initial(2*n)
    plain_tree, full_tree, costs = set(), set(), []
    for stage, target in enumerate(records):
        sources, future = list(range(stage+1, n)), records[stage+1:]
        ordinary, plain_tree, p, d, mult = forward_write(
            ordinary, plain_tree, stage, target, sources, future, stage, projected_far=True)
        material, full_tree, q, *_ = write(material, full_tree, stage, target, sources, future)
        assert p <= q
        costs.append([p, q, d, mult])
        if future:
            phys = projected_paths(ordinary, plain_tree, sources[0], future)
            virt = projected_paths(material, full_tree, sources[0], future)
            # Check a bijection on physical directions, including equal-name
            # occurrences on different branches, as well as the vertex names.
            forward, backward = {}, {}
            for target in future:
                real, actual_names = phys[target]
                model, expected_names = virt[target]
                assert actual_names == expected_names and len(real) == len(model)
                for a, b in zip(real, model):
                    assert forward.setdefault(a, b) == b and backward.setdefault(b, a) == a
    return costs


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
