"""Check the native tour inverse and the two first-return decisions."""

from itertools import permutations, product
from math import factorial


def traversal(successor, start):
    seen = set()
    order = []
    edge = start
    while edge not in seen:
        seen.add(edge)
        order.append(edge)
        edge = successor[edge]
    return order


def successors(degree, assignments, sign):
    vertices = 2 * degree + 1
    return {
        (x, j): ((x + j) % vertices, assignments[(x + j) % vertices][(j - 1 + sign) % degree])
        for x in range(vertices)
        for j in range(1, degree + 1)
    }


def relative_order(first, second):
    order = traversal(first, (0, 1))
    other = traversal(second, (0, 1))
    if min(len(order), len(other)) < len(first):
        return None
    names = {edge: index for index, edge in enumerate(order)}
    return tuple(names[edge] for edge in other)


def decode(degree, record):
    """Use only the two word orders to recover each outgoing permutation."""
    count = len(record)
    turns = [[] for _ in range(2 * count)]
    for tour in (tuple(range(count)), record):
        for old, new in zip(tour, tour[1:] + tour[:1]):
            turns[count + old].append(new)
            turns[new].append(count + old)
    components = {}
    for site in range(2 * count):
        if site in components:
            continue
        queue = [site]
        components[site] = site
        for here in queue:
            for other in turns[here]:
                if other not in components:
                    components[other] = site
                    queue.append(other)
        if len(queue) != 2 * degree:
            raise ValueError("a patch has the wrong length")
    endpoints = [(components[i], components[count + i]) for i in range(count)]
    neighbours = {}
    for source, target in endpoints:
        neighbours.setdefault(source, set()).add(target)
    numbering = {}
    current = endpoints[0][0]
    while current not in numbering:
        numbering[current] = len(numbering)
        out = neighbours[current]
        candidates = [a for a in out if out - {a} <= neighbours[a]]
        if len(candidates) != 1:
            raise ValueError("the next tournament vertex is ambiguous")
        current = candidates[0]
    vertices = 2 * degree + 1
    if len(numbering) != vertices:
        raise ValueError("the vertex clock did not close correctly")
    edges = [(numbering[a], (numbering[b] - numbering[a]) % vertices) for a, b in endpoints]
    recovered = [[0] * degree for _ in range(vertices)]
    for (_, offset), (vertex, new_offset) in zip(edges, edges[1:] + edges[:1]):
        recovered[vertex][offset % degree] = new_offset
    return tuple(tuple(row) for row in recovered)


def first_return_at(successor, vertex, degree):
    result = []
    for index in range(1, degree + 1):
        edge = successor[vertex, index]
        while edge[0] != vertex:
            edge = successor[edge]
        result.append(edge[1] - 1)
    return tuple(result)


def check_prefixes(degree, variable_vertices):
    vertices = 2 * degree + 1
    identity = tuple(range(1, degree + 1))
    choices = tuple(permutations(identity))
    reached = set()
    trials = 0
    survivors = 0
    for prefix in product(choices, repeat=len(variable_vertices) - 1):
        rows = [identity] * vertices
        for vertex, row in zip(variable_vertices, prefix):
            rows[vertex] = row
        first = successors(degree, rows, 1)
        second = successors(degree, rows, -1)
        if relative_order(first, second) is None:
            continue
        last = variable_vertices[-1]
        returns = [first_return_at(tour, last, degree) for tour in (first, second)]
        local_successes = 0
        for choice in choices:
            trials += 1
            predicted = all(
                len(traversal(tuple(choice[target] - 1 for target in local), 0)) == degree
                for local in returns
            )
            rows[last] = choice
            record = relative_order(successors(degree, rows, 1), successors(degree, rows, -1))
            if predicted != (record is not None):
                raise ValueError("first returns and whole-graph tours disagree")
            if record is None:
                continue
            if decode(degree, record) != tuple(rows) or record in reached:
                raise ValueError("relative tour order failed to recover the local choices")
            reached.add(record)
            local_successes += 1
        if local_successes * (degree + 2) < 2 * factorial(degree - 1):
            raise ValueError("local completion bound failed")
        survivors += local_successes
    return trials, survivors


if __name__ == "__main__":
    for width, sites in [(3, (1, 3, 4, 6)), (5, (2, 7)), (7, (5,))]:
        tested, accepted = check_prefixes(width, sites)
        print(f"d={width}: {tested:,} final extensions of successful prefixes, {accepted:,} records decoded")
