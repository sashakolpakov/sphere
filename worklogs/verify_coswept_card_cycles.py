"""Trace actual sibling cards promoted in one donor gate of the successor model."""
from collections import deque

from aligned_atom_family import generate as aligned_word
from cap_merge_family import generate as bounded_word
from forward_tree_model import Model
from visible_predecessor_routing import groups


def old_path(graph, start, end):
    previous = {start: None}
    queue = deque([start])
    while queue and end not in previous:
        vertex = queue.popleft()
        for neighbour in graph.get(vertex, {}):
            if neighbour not in previous:
                previous[neighbour] = vertex
                queue.append(neighbour)
    if end not in previous:
        return None
    path = [end]
    while path[-1] != start:
        path.append(previous[path[-1]])
    return path[::-1]


def first_cycle(word):
    model, history = Model(len(word)), []
    graph, names = {}, {}
    for stage, rank in enumerate(word):
        path = model.path(rank)
        selected = {pivot for _, pivot in groups(history, rank)}
        depths = [j for j, node in enumerate(path)
                  if node.token[0] == 'owner-' and node.token[1] in selected]
        # write attaches the free root chunk first, then all declared donors
        # in increasing depth, then the terminal. Only donor chunks count.
        leading = 0
        if len(path) > 1:
            root = path[0]
            leading = int(any(c is not path[1] and c.lo > rank for c in root.children)
                          or (root.gap is not None and root.gap.lo > rank))
        model.write(rank, depths=depths, far_only=True, promote_depths=depths)
        children = model.last_births[-1].children
        if depths:
            offset = leading
            for donor, count in model.last_promotions:
                cards = sorted(children[offset:offset+count], key=lambda node: node.lo)
                assert len(cards) == count
                offset += count
                for card in cards:
                    if card not in names:
                        names[card] = (stage, card.lo, card.hi)
                for left, right in zip(cards, cards[1:]):
                    assert left.hi < right.lo
                    graph.setdefault(left, {})
                    graph.setdefault(right, {})
                    if right in graph[left]:
                        continue
                    old = old_path(graph, left, right)
                    event = (stage, rank, donor[1])
                    if old is not None:
                        events = [graph[a][b] for a, b in zip(old, old[1:])]
                        return tuple(names[c] for c in old), tuple([*events, event])
                    graph[left][right] = graph[right][left] = event
            assert len(children)-offset in (0, 1)
        history.append(rank)
    return None


if __name__ == '__main__':
    for label, word, expected in (
        ('bounded', bounded_word(4, 6, bounded=True)[0], (1039, 1012)),
        ('aligned', aligned_word(4, 1)[0], (1269, 575)),
    ):
        cycle, events = first_cycle(word)
        assert len(cycle) == len(set(cycle)) == 7
        assert events[-1][:2] == expected
        print(label, 'cards at first swept occurrence (stage,min,max)', cycle)
        print('cyclic edge events (stage,query,donor birth stage)', events)


    short = (2, 8, 1, 10, 14, 3, 16, 4, 5, 11, 0, 17, 6, 7, 9, 12, 13, 15, 18)
    cycle, events = first_cycle(short)
    assert len(cycle) == 6 and events[-1] == (16, 13, 15)
    for removed in short:
        standardized = [rank - int(rank > removed) for rank in short if rank != removed]
        assert first_cycle(standardized) is None
    print('19-key cycle', cycle, events)
