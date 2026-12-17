"""Fold native dual return words, seed the high fibres, and recover the face ports."""

from collections import defaultdict, deque
from random import Random

from regina import engine as regina


def insert_vector(vector, basis):
    while vector:
        key = vector.bit_length()
        if key not in basis:
            basis[key] = vector
            return True
        vector ^= basis[key]
    return False


def face_ports(tri):
    target = {}
    label = {}
    for tet in tri.tetrahedra():
        for side in range(4):
            here = tet.index(), side
            there = tet.adjacentSimplex(side).index(), tet.adjacentGluing(side)[side]
            target[here] = there
            label[here] = side, there[1], here < there
    assert all(target[target[port]] == port for port in target)
    return target, label


def tree_route(tree, start, end):
    paths = {start: []}
    queue = deque([start])
    while end not in paths:
        vertex = queue.popleft()
        for side, other in tree[vertex]:
            if other not in paths:
                paths[other] = [*paths[vertex], (vertex, side)]
                queue.append(other)
    return paths[end]


def dictionary(tri, rng):
    target, labels = face_ports(tri)
    n = tri.size()
    true_images = list(range(n))
    arrows = []

    def copy_edge(first, port, last):
        arrows.append((first, labels[port], last))
        arrows.append((last, labels[target[port]], first))

    tree = defaultdict(list)
    tree_ports = set()
    seen = {0}
    queue = deque([0])
    while queue:
        vertex = queue.popleft()
        sides = list(range(4))
        rng.shuffle(sides)
        for side in sides:
            port = vertex, side
            other, back = target[port]
            if other in seen:
                continue
            seen.add(other)
            queue.append(other)
            tree[vertex].append((side, other))
            tree[other].append((back, vertex))
            tree_ports.update([port, target[port]])
            copy_edge(vertex, port, other)

    basis = {}

    def vector(word):
        result = 0
        for vertex, side in word:
            result ^= 1 << tri.tetrahedron(vertex).triangle(side).index()
        return result

    def attach(word):
        start = rng.randrange(len(word))
        word = word[start:] + word[:start]
        vertex = word[0][0]
        for i, port in enumerate(word):
            assert true_images[vertex] == port[0]
            if i + 1 == len(word):
                following = word[0][0]
            else:
                following = len(true_images)
                true_images.append(word[i+1][0])
            assert true_images[following] == target[port][0]
            copy_edge(vertex, port, following)
            vertex = following

    for edge in tri.edges():
        word = [(emb.simplex().index(), emb.vertices()[2]) for emb in edge.embeddings()]
        insert_vector(vector(word), basis)
        attach(word)
    b = tri.homology().rank() + tri.homology().torsionRank(2)
    assert n + 1 - len(basis) == b
    for port, there in target.items():
        if port in tree_ports or port > there:
            continue
        word = [port, *tree_route(tree, there[0], port[0])]
        if insert_vector(vector(word), basis):
            attach(word)
    assert len(basis) == n + 1
    return arrows, true_images, 7 + b, target, labels


def fold(arrows, size, seeds=()):
    parent = list(range(size))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def join(i, j):
        i, j = root(i), root(j)
        if i != j:
            parent[max(i, j)] = min(i, j)
            return True
        return False

    for i, j in seeds:
        join(i, j)
    while True:
        changed = False
        directions = {}
        for a, label, b in arrows:
            previous = directions.setdefault((root(a), label), b)
            changed |= join(previous, b)
        if not changed:
            return [root(i) for i in range(size)]


def crossing_rank(chords):
    ends = sorted(v for chord in chords for v in chord)
    positions = {v: i for i, v in enumerate(ends)}
    pairs = [sorted([positions[a], positions[b]]) for a, b in chords]
    mate = {}
    basis = {}
    for a, b in pairs:
        mate[a], mate[b] = b, a
        row = 0
        for j, (x, y) in enumerate(pairs):
            if a < x < b < y or x < a < y < b:
                row |= 1 << j
        insert_vector(row, basis)
    unvisited = set(mate)
    faces = 0 if pairs else 1
    while unvisited:
        i = next(iter(unvisited))
        faces += 1
        while i in unvisited:
            unvisited.remove(i)
            i = (mate[i] + 1) % len(ends)
    assert len(basis) == 1 + len(pairs) - faces
    return len(basis)


def check(tri, rng):
    arrows, images, limit, target, labels = dictionary(tri, rng)
    initial = fold(arrows, len(images))
    fibres = defaultdict(set)
    for v, image in enumerate(images):
        assert images[initial[v]] == image
        fibres[image].add(initial[v])
    assert max(map(len, fibres.values())) <= limit
    outgoing = defaultdict(dict)
    for a, label, b in arrows:
        outgoing[initial[a]][label] = initial[b]
    order = {initial[0]: 0}
    queue = deque([initial[0]])
    while queue:
        for _, node in sorted(outgoing[queue.popleft()].items()):
            if node not in order:
                order[node] = len(order)
                queue.append(node)
    assert len(order) == len(set(initial))

    seeds, chords = [], []
    for fibre in fibres.values():
        chain = sorted(fibre, key=order.__getitem__)[:-1]
        for first, second in zip(chain, chain[1:]):
            seeds.append((first, second))
            chords.append((2*order[first]+1, 2*order[second]))
    final = fold(arrows, len(images), seeds)
    assert all(images[v] == images[final[v]] for v in range(len(images)))
    assert len(set(final)) == tri.size()
    expected = {(port[0], labels[port], mate[0]) for port, mate in target.items()}
    recovered = {(images[final[a]], label, images[final[b]]) for a, label, b in arrows}
    assert recovered == expected
    return len(seeds), crossing_rank(chords)


def main():
    examples = regina.Example3
    simplicial = examples.simplicialSphere()
    subdivided = regina.Triangulation3(simplicial)
    subdivided.subdivide()
    tables = [examples.threeSphere(), simplicial, subdivided, examples.s2xs1(),
              examples.threeTorus(), examples.poincare(), examples.rp3rp3()]
    rng = Random(606)
    results = [check(table, rng) for table in tables for _ in range(4)]
    assert any(rank > 0 for _, rank in results)
    print(f"Recovered all dual port maps on {len(results)} dictionaries of seven inputs.")
    print("Largest seed count and largest binary crossing rank:",
          max(seeds for seeds, _ in results), max(rank for _, rank in results))


if __name__ == "__main__":
    main()
