"""Read the entire group of closed walks inside the four split visits of one packet."""

from collections import defaultdict, deque

from verify_factorial_three_corner_registrations import compose, verify_caps
from verify_phase_port_cyclic_repair import eliminate_short_rows, setup


def inverted(word):
    return [-letter for letter in reversed(word)]


def reduced(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return result


def cyclic_class(word):
    return min(tuple(row[i:] + row[:i])
               for row in (word, inverted(word)) for i in range(len(row)))


def packet_graph():
    phases, _, corners, _ = setup([0])
    p, minus, _ = verify_caps([0])
    h = compose(p, minus)

    def endpoint(edge):
        i, _, sign = edge
        physical = i if sign == 1 else h[i]
        visit = 'p' if physical < 24 and physical % 6 < 2 else 'q'
        return corners[edge][0], visit

    graph = defaultdict(list)
    faces = defaultdict(set)
    for i, colour, sign in corners:
        if sign == -1:
            continue
        left, right = endpoint((i, colour, 1)), endpoint((i, colour, -1))
        graph[left].append((right, i + 1))
        graph[right].append((left, -i - 1))
        faces[colour].add(left[0])
    cut_faces = {v for v, kind in graph if (v, 'p') in graph and (v, 'q') in graph}
    exterior, long_face = (next(iter(faces[colour] & cut_faces)) for colour in (1, 2))
    return graph, exterior, long_face, len(phases)


def forest(graph):
    relators, potentials, roots = [], {}, {}
    unseen = set(graph)
    while unseen:
        base = min(unseen)
        queue = deque([base])
        potentials[base] = []
        roots[base] = base
        while queue:
            initial = queue.popleft()
            unseen.discard(initial)
            for terminal, edge in graph[initial]:
                word = reduced(potentials[initial] + [edge])
                if terminal not in potentials:
                    potentials[terminal] = word
                    roots[terminal] = base
                    queue.append(terminal)
                else:
                    loop = reduced(word + inverted(potentials[terminal]))
                    if loop and loop not in relators and inverted(loop) not in relators:
                        relators.append(loop)
    return relators, potentials, roots


def check():
    graph, first, second, site_count = packet_graph()
    words, paths, roots = forest(graph)
    assert len(graph) == 32 and len(words) == 56
    images, remaining = eliminate_short_rows(site_count, words)
    a, b, c = [images[i] for i in (1, 2, 18)]
    assert {abs(i) for i in images} == {0, abs(a), abs(b), abs(c)}
    expected = [[b, c, a, c], [b, -a, -c, -a], [-b, a, -b, -c]]
    assert set(map(cyclic_class, remaining)) == set(map(cyclic_class, expected))

    # Normal form on z of order three and a free b. The integers 1 and 2
    # encode the respective positive generator letters.
    substitutions = {a: [-1, 2], b: [2], c: [-2, -1], 0: []}
    substitutions.update({-i: inverted(w) for i, w in tuple(substitutions.items())})

    def evaluate(word):
        result = []
        for letter in word:
            image = images[abs(letter)] * (1 if letter > 0 else -1)
            for x in substitutions[image]:
                if result and result[-1] == -x:
                    result.pop()
                elif abs(x) == 1 and result and result[-1] == x:
                    result[-1] = -x
                else:
                    result.append(x)
        return result

    assert all(not evaluate(w) for w in words)
    start = (first, 'p')
    for end, required in [((second, 'p'), [1]), ((second, 'q'), [2])]:
        assert roots[start] == roots[end]
        assert evaluate(inverted(paths[start]) + paths[end]) == required
    assert roots[first, 'q'] != roots[start]
    print('All split-visit relators and all four terminal potentials verified.')


if __name__ == '__main__':
    check()
