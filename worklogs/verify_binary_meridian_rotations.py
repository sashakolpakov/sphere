"""Compare all paired subcubic flips with the proposed intersection equations."""
from itertools import combinations, product
from random import Random


def whitehead(words):
    spots = {}
    for word in words:
        offset = sum(map(len, spots.values())) // 2
        for i, letter in enumerate(word):
            incoming = 2 * (offset + (i - 1) % len(word)) + 1
            outgoing = 2 * (offset + i)
            plus, minus = (incoming, outgoing) if letter > 0 else (outgoing, incoming)
            spots.setdefault(abs(letter), []).append(plus)
            spots.setdefault(-abs(letter), []).append(minus)
    for vertex in spots:
        if vertex < 0:
            spots[vertex].reverse()
    return spots


def tree_and_cycles(spots):
    owner = {d: v for v, darts in spots.items() for d in darts}
    root = next(iter(spots))
    paths = {root: frozenset()}
    tree = set()
    queue = [root]
    for v in queue:
        for d in spots[v]:
            w = owner[d ^ 1]
            if w not in paths:
                edge = d // 2
                paths[w] = paths[v] | {edge}
                tree.add(edge)
                queue.append(w)
    if len(paths) != len(spots):
        return None
    chords = {i for i in range(len(owner) // 2) if i not in tree}
    cycles = {i: paths[owner[2*i]] ^ paths[owner[2*i+1]] ^ {i} for i in chords}
    return tree, cycles


def chord_pairings(spots, tree, pairs):
    successor = {d: darts[(i+1) % len(darts)]
                 for darts in spots.values() for i, d in enumerate(darts)}
    location = {}
    dart = 0
    while True:
        if dart // 2 not in tree:
            location[dart] = len(location)
            dart = successor[dart]
        else:
            dart = successor[dart ^ 1]
        if dart == 0:
            break
    values = []
    for e, f in pairs:
        a, b = sorted((location[2*e], location[2*e+1]))
        values.append((a < location[2*f] < b) != (a < location[2*f+1] < b))
    return values


def check(words):
    spots = whitehead(words)
    decomposition = tree_and_cycles(spots)
    if decomposition is None:
        return 0, 0
    tree, cycles = decomposition
    pairs = list(combinations(sorted(cycles), 2))
    reference = chord_pairings(spots, tree, pairs)
    variables = [v for v in spots if v > 0 and len(spots[v]) == 3]

    def local(v, e, f):
        de = {d for d in spots[v] if d // 2 in cycles[e]}
        df = {d for d in spots[v] if d // 2 in cycles[f]}
        return bool(de and df and de != df)

    coefficients = [[local(x, e, f) ^ local(-x, e, f) for x in variables]
                    for e, f in pairs]
    planar = 0
    for bits in product((0, 1), repeat=len(variables)):
        changed = dict(spots)
        for x, bit in zip(variables, bits):
            if bit:
                changed[x] = list(reversed(spots[x]))
                changed[-x] = list(reversed(spots[-x]))
        actual = chord_pairings(changed, tree, pairs)
        expected = [v ^ (sum(c*b for c, b in zip(row, bits)) % 2)
                    for v, row in zip(reference, coefficients)]
        if actual != expected:
            raise ValueError((words, bits, actual, expected))
        # Count the boundary cycles independently by the dart face permutation.
        face = {d ^ 1: darts[(i+1) % len(darts)]
                for darts in changed.values() for i, d in enumerate(darts)}
        seen = set()
        faces = 0
        for d in face:
            if d not in seen:
                faces += 1
                while d not in seen:
                    seen.add(d)
                    d = face[d]
        is_plane = len(spots) - len(face)//2 + faces == 2
        if is_plane != (not any(expected)):
            raise ValueError((words, bits, faces, expected))
        planar += is_plane
    return 2**len(variables), planar


def main():
    rng = Random(184773)
    connected = rotations = planar = 0
    for g in range(1, 8):
        for _ in range(100):
            letters = [x*rng.choice((-1, 1)) for x in range(1, g+1)
                       for _ in range(rng.randint(1, 3))]
            rng.shuffle(letters)
            cuts = [0, *sorted(rng.sample(range(1, len(letters)), g-1)), len(letters)]
            words = [letters[a:b] for a, b in zip(cuts, cuts[1:])]
            n, h = check(words)
            connected += n > 0
            rotations += n
            planar += h
    print(f"{connected} connected tuples, {rotations} rotations, {planar} plane rotations")


if __name__ == "__main__":
    main()
