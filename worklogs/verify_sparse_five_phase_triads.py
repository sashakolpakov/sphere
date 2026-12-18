"""Verify the eight based shore images in the five-phase relative groups."""

from verify_boundary_image_sphere_criterion import stallings
from verify_five_block_triad_lifts import TREE, evaluate, invert, local, reduce_word
from verify_two_cyclic_return_splittings import after


def cyclic(word):
    while word and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def quotient(rows, omitted):
    images = {j: [] if j in TREE else [j] for j in range(1, 31)}
    kept = {j for j in range(24) if j // 6 != omitted}
    for _ in range(16):
        current = {i: cyclic(evaluate(rows[i], images)) for i in kept}
        choices = [(len(word), i, k, x) for i, word in current.items()
                   for k, x in enumerate(word) if word.count(x) + word.count(-x) == 1]
        _, j, k, x = min(choices)
        word = current[j]
        rest = word[k + 1:] + word[:k]
        replace = {e: [e] for e in images}
        replace[abs(x)] = rest if x < 0 else invert(rest)
        images = {e: evaluate(value, replace) for e, value in images.items()}
        kept.remove(j)
    basis = sorted({abs(i) for value in images.values() for i in value})
    assert len(basis) == 5
    assert all(not cyclic(evaluate(rows[j], images)) for j in kept)
    names = {e: [i + 1] for i, e in enumerate(basis)}
    return [evaluate(images[e], names) for e in range(1, 31)]


def split_graph(p, turn, other):
    parts = [{i} for i in range(len(p))]
    for a, b in zip(turn, other):
        first = next(c for c in parts if a in c)
        second = next(c for c in parts if b in c)
        if first != second:
            first.update(second)
            parts.remove(second)
    names = {i: min(c) for c in parts for i in c}
    assert len(parts) == 20
    return [(names[i], names[turn[p[i]]]) for i in range(len(p))]


def image_loops(edges, words):
    start = edges[0][0]
    tree = set()
    paths = {start: []}
    queue = [start]
    for v in queue:
        for i, (a, b) in enumerate(edges):
            if v not in (a, b):
                continue
            dest, word = (b, words[i]) if v == a else (a, invert(words[i]))
            if dest not in paths:
                paths[dest] = reduce_word(paths[v] + word)
                tree.add(i)
                queue.append(dest)
    assert len(paths) == 20
    return [reduce_word(paths[a] + words[i] + invert(paths[b]))
            for i, (a, b) in enumerate(edges) if i not in tree]


def main():
    p = [(i + 6) % 30 for i in range(30)]
    r, t = local((1, 0, 2)), local((2, 1, 0))
    turns = [list(range(30)), r, t, after(r, t)]
    rows = []
    for turn in turns:
        step = after(turn, p)
        for j in range(6):
            row = [j]
            while step[row[-1]] != j:
                row.append(step[row[-1]])
            assert len(row) == 5
            rows.append([i + 1 for i in row])
    for omitted, neighbours in enumerate(((1, 2), (0, 3), (0, 3), (1, 2))):
        words = quotient(rows, omitted)
        for j in neighbours:
            edges = split_graph(p, turns[omitted], turns[j])
            loops = image_loops(edges, words)
            assert stallings(5, loops) == ((0,) * 10,)
    print("All four relative groups are F5 and all eight based shore images are full.")


if __name__ == "__main__":
    main()
