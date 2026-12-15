"""Compare two compact-core fundamental groups relative to four peripheral loops."""

import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

FIXTURE = Path(__file__).with_name('fixtures') / 'recurrent-ear-relative-presentations.json'
CORNERS = frozenset(range(4))


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def reduced(letters):
    word = []
    for letter in letters:
        if word and word[-1] == -letter:
            word.pop()
        elif letter:
            word.append(letter)
    return tuple(word)


def substitute(word, replacements):
    return reduced(y for x in word for y in replacements.get(x, (x,)))


def relator(word):
    """A canonical cyclically reduced representative, up to inversion."""
    word = reduced(word)
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return min(
        (w[i:] + w[:i] for w in (word, inverse(word)) for i in range(len(w))),
        default=(),
    )


def simplify(relations, eliminable, targets=()):
    """Eliminate a letter only by solving a relator in which it occurs once."""
    relations = {relator(word) for word in relations} - {()}
    eliminable = set(eliminable)
    targets = list(targets)
    while True:
        totals = Counter(abs(letter) for word in relations for letter in word)
        choices = []
        for word in relations:
            for letter, count in Counter(map(abs, word)).items():
                if count == 1 and letter in eliminable:
                    growth = (len(word) - 1) * (totals[letter] - 1)
                    choices.append((growth, len(word), letter, word))
        if not choices:
            return relations, eliminable, targets

        _, _, letter, word = min(choices)
        eliminable.remove(letter)
        position = next(i for i, value in enumerate(word) if abs(value) == letter)
        after = word[position+1:] + word[:position]
        value = inverse(after) if word[position] > 0 else after
        substitution = {letter: value, -letter: inverse(value)}

        relations = {relator(substitute(w, substitution)) for w in relations if w != word} - {()}
        targets = [substitute(w, substitution) for w in targets]


def frontier(data):
    """Pair the oriented edge ends of the interface triangles through the exterior."""
    transitions = {}
    corners = defaultdict(list)
    face_count = data['boundary_triangles']
    for number, (f, a, b, g, c, d) in enumerate(data['exterior_runs'], 1):
        assert 0 <= f < face_count and 0 <= g < face_count
        assert len({a, b}) == len({c, d}) == 2
        assert {a, b, c, d} <= {0, 1, 2}
        for left, right, letter in [
            ((f, a, b), (g, c, d), number), ((f, b, a), (g, d, c), number),
            ((g, c, d), (f, a, b), -number), ((g, d, c), (f, b, a), -number),
        ]:
            assert left not in transitions
            transitions[left] = (*right, letter)
            corners[left[:2]].append((right[:2], letter))
    assert len(transitions) == 6 * face_count

    # Each prescribed relation must be a full component of a vertex link on
    # the interface. Its null-homotopy in a completion is a theorem hypothesis.
    cycles = set()
    visited = set()
    for start in corners:
        if start in visited:
            continue
        point, previous = start, 0
        word = []
        while point not in visited:
            assert len(corners[point]) == 2
            visited.add(point)
            point, previous = next((p, a) for p, a in corners[point] if a != -previous)
            word.append(previous)
        assert point == start
        cycles.add(relator(word))
    peripheral = [relator(entry['word']) for entry in data['peripheral_words']]
    assert len(set(peripheral)) == len(peripheral) == 4
    assert set(peripheral) <= cycles
    return transitions, peripheral


def faces(patch, face_count):
    """Read internal pairings and boundary flags in their common corner coordinates."""
    n = patch['tetrahedra']
    internal = {}
    ports = {}
    incoming = {}
    for cell, f, neighbor, *perm in patch['gluings']:
        assert set(perm) == CORNERS
        assert (cell, f) not in internal and (neighbor, perm[f]) not in internal
        internal[cell, f] = neighbor, perm
        internal[neighbor, perm[f]] = cell, tuple(perm.index(i) for i in range(4))
    for cell, f, label, *perm in patch['boundary']:
        assert set(perm) == CORNERS and perm[f] == 3
        assert label not in incoming and (cell, f) not in ports
        ports[cell, f] = label, perm
        incoming[label] = cell, f, tuple(perm.index(i) for i in range(3))
    assert set(incoming) == set(range(face_count))
    assert set(internal).isdisjoint(ports)
    assert set(internal) | set(ports) == {(j, f) for j in range(n) for f in CORNERS}
    return internal, ports, incoming


def dual_letters(n, internal, ports, outside_count):
    """Contract a forest in the dual graph with all interface basepoints marked."""
    parents = list(range(n + 1))

    def root(v):
        while v != parents[v]:
            v = parents[v]
        return v

    letters = {}
    last = outside_count
    for cell in range(n):
        for f in range(4):
            key = (cell, f)
            if key in letters:
                continue
            neighbor = n if key in ports else internal[key][0]
            a, b = root(cell), root(neighbor)
            if a == b:
                last += 1
                letters[key] = last
            else:
                parents[a] = b
                letters[key] = 0
            if key in internal:
                _, perm = internal[key]
                letters[neighbor, perm[f]] = -letters[key]
    assert len({root(i) for i in range(n + 1)}) == 1
    return letters, set(range(outside_count + 1, last + 1))


def boundary_presentation(data, name, transitions):
    patch = data[name]
    n = patch['tetrahedra']
    inner, ports, incoming = faces(patch, data['boundary_triangles'])
    letters, unknown = dual_letters(n, inner, ports, len(data['exterior_runs']))
    visited = set()
    relations = []
    for seed in range(n):
        for first, second in combinations(range(4), 2):
            if (seed, first, second) in visited:
                continue
            cell, a, b = seed, first, second
            enter = min(CORNERS - {a, b})
            initial = cell, a, b, enter
            word = []
            while True:
                sector = (cell, a, b)
                assert sector not in visited
                visited.add(sector)
                leave, = CORNERS - {a, b, enter}
                key = cell, leave
                word.append(letters[key])
                if key in inner:
                    cell, perm = inner[key]
                    a, b = sorted((perm[a], perm[b]))
                    enter = perm[leave]
                else:
                    label, perm = ports[key]
                    label, u, v, exterior = transitions[label, perm[a], perm[b]]
                    cell, enter, back = incoming[label]
                    a, b = sorted((back[u], back[v]))
                    word.extend((exterior, -letters[cell, enter]))
                if (cell, a, b, enter) == initial:
                    break
            relations.append(word)
    assert len(visited) == 6 * n
    pure, unsolved, _ = simplify(relations, unknown)
    assert not unsolved
    return pure, len(unknown)


def verify(data):
    transitions, peripheral = frontier(data)
    direct, d = boundary_presentation(data, 'direct', transitions)
    replacement, r = boundary_presentation(data, 'replacement', transitions)
    exterior = range(1, len(data['exterior_runs']) + 1)
    for source, target in [(direct, replacement), (replacement, direct)]:
        remaining_relations, _, images = simplify([*source, *peripheral], exterior, target)
        assert not remaining_relations
        assert all(not word for word in images)
    return d, r


if __name__ == '__main__':
    data = json.loads(FIXTURE.read_text())
    d, r = verify(data)
    print(f'Eliminated all {d} direct and {r} replacement local generators.')
    print('Both directions fix the exterior generators and preserve all relators.')
