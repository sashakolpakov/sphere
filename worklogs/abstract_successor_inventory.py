"""Count inherited b children in the abstract all-successor routing rule."""
from collections import Counter

from cap_merge_family import generate
from forward_tree_model import Model
from visible_predecessor_routing import groups, stack


def check(word):
    model, history = Model(len(word)), []
    degrees = Counter()
    total_route = transfers = 0
    largest = None
    incidences = 0
    for q in word:
        path = model.path(q)
        selected = {stage for _, stage in groups(history, q)}
        depths = [j for j, node in enumerate(path)
                  if node.token[0] == 'owner-' and node.token[1] in selected]
        assert len(depths) == len(selected)
        frames = stack(history, q)
        stations = [next(j for j, node in enumerate(path) if node.token == ('owner-', i))
                    for i in reversed(frames)]
        if stations:
            assert stations[0] == 3 and len(path)-1-stations[-1] == 1
            assert all(b-a == 4 for a, b in zip(stations, stations[1:]))
        else:
            assert len(path) == 1
        cost, _ = model.write(q, depths=depths, far_only=True, promote_depths=depths)
        assert cost == 2 + 4*len(frames)
        incidences += len(frames)
        owner = model.last_births[-1]
        assert all(node.name[0] == 'b' for node in owner.children)
        degree = len(owner.children)
        degrees[degree] += 1
        transfers += sum(count for _, count in model.last_promotions)
        if largest is None or degree > largest[0]:
            largest = degree, len(history), q, tuple(model.last_promotions)
        total_route += cost
        history.append(q)
    return dict(n=len(word), traffic=total_route, increasing_pairs=incidences,
                transferred_children=transfers,
                newborn_degree_histogram=dict(sorted(degrees.items())), largest_birth=largest)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--height', type=int, default=3)
    parser.add_argument('--seed', type=int, default=1729)
    args = parser.parse_args()
    word, _ = generate(args.height, args.seed, bounded=True)
    print(check(word))
