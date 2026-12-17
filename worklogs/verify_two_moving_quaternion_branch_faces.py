"""Check both moving hole returns, their Klein puncture and coprime amplifications."""

from math import gcd

from verify_two_branch_faces_on_the_order_56_cell import (
    cyclic_reduce, inverse, reduced, substitute,
)


A = (2, 4, 1, 6, 0, 3, 5)
B = (6, 4, 5, 2, 3, 0, 1)
ALPHA = (1, 1, -2, -2)
BETA = ((-1,) * 3 + (-2,) * 3) * 2 + (-1, -1)


def permutation_inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def action(a, b):
    return {1: a, 2: b, -1: permutation_inverse(a), -2: permutation_inverse(b)}


def cycles(permutation):
    result = []
    seen = set()
    for i in range(len(permutation)):
        if i in seen:
            continue
        cycle = []
        while i not in seen:
            cycle.append(i)
            seen.add(i)
            i = permutation[i]
        result.append(tuple(cycle))
    return result


def evaluate(edges, word):
    images = range(len(edges[1]))
    for letter in word:
        images = [edges[letter][j] for j in images]
    return images


def tree_gauge(edges):
    """Deterministic depth-first tree, then names in generator/site order."""
    tree = set()
    reached = {0}
    stack = [0]
    while stack:
        i = stack.pop()
        for k in (1, 2, -1, -2):
            j = edges[k][i]
            if j not in reached:
                stack.append(j)
                reached.add(j)
                tree.add((k, i) if k > 0 else (-k, j))
    n = len(edges[1])
    assert len(reached) == n
    names = {}
    next_name = 1
    for k in (1, 2):
        for i in range(n):
            names[k, i] = 0 if (k, i) in tree else next_name
            next_name += (k, i) not in tree
    return names


def klein_coordinate(word):
    """Use B=xA and x^i A^j normal form in the drilled group."""
    x_exp, a_exp = 0, 0
    for letter in word:
        assert abs(letter) in (3, 10)
        if abs(letter) == 10:
            # Both B=xA and B^-1=x A^-1 start with x.
            x_exp += -1 if a_exp % 2 else 1
        a_exp += 1 if letter > 0 else -1
    return x_exp, a_exp


def certificate():
    edges = action(A, B)
    names = tree_gauge(edges)
    rows = []
    for word, expected in ((ALPHA, [1, 3, 1, 1, 1]), (BETA, [2, 1, 4])):
        orbits = cycles(evaluate(edges, word))
        assert [len(c) for c in orbits] == expected
        for orbit in orbits:
            i = orbit[0]
            row = []
            for _ in orbit:
                for k in word:
                    j = edges[k][i]
                    letter = names[k, i] if k > 0 else -names[-k, j]
                    if letter:
                        row.append(letter)
                    i = j
            assert i == orbit[0]
            rows.append(reduced(row))

    assert len(cycles(evaluate(edges, ALPHA + BETA))) == 1
    assert cycles(evaluate(edges, BETA))[0] == (0, 1)
    omitted = rows[5]
    rels = {j: cyclic_reduce(w) for j, w in enumerate(rows) if j != 5}
    images = {j: (j,) for j in range(1, 9)}

    def replace(symbol, new_word):
        nonlocal omitted
        omitted = substitute(omitted, symbol, new_word)
        for j, w in rels.items():
            rels[j] = cyclic_reduce(substitute(w, symbol, new_word))
        for j, w in images.items():
            images[j] = substitute(w, symbol, new_word)

    for row, symbol in ((4, 2), (2, 6), (6, 7), (3, 5), (0, 1)):
        rel = rels.pop(row)
        pos, = [i for i, k in enumerate(rel) if abs(k) == symbol]
        rest = rel[pos+1:] + rel[:pos]
        replace(symbol, rest if rel[pos] < 0 else inverse(rest))

    # Write c=3, d=4, h=8 and adjoin t=h²d^-1 (symbol 9).
    replace(4, (-9, 8, 8))
    assert rels[7] in ((-8, 9, 9, -3, -3, 8, 8), (9, 9, -3, -3, 8))
    # The cyclically reduced second equation gives h=c²t^-2.
    replace(8, (3, 3, -9, -9))
    # Writing b=(ct)^-1 (symbol 10) gives the Klein presentation.
    replace(9, (-3, -10))
    assert rels == {1: (3, 3, -10, -10), 7: ()}
    assert klein_coordinate(omitted) == (-34, -98)
    return names, {j: klein_coordinate(w) for j, w in images.items()}


def check_amplification(names, images, horizontal, vertical):
    width = horizontal * vertical
    generators = []
    for k, p in ((1, A), (2, B)):
        lift = []
        for i, dst in enumerate(p):
            u, v = images.get(names[k, i], (0, 0))
            for j in range(vertical):
                for h in range(horizontal):
                    h1 = ((-1 if v % 2 else 1) * (h + u)) % horizontal
                    lift.append(dst*width + ((j+v) % vertical)*horizontal + h1)
        generators.append(lift)
    edges = action(*generators)
    face_cycles = [cycles(evaluate(edges, w)) for w in (ALPHA, BETA)]
    # All old faces except the distinguished beta face lift in width copies.
    expected_lengths = [[1, 3, 1, 1, 1]*width,
                        [1, 4]*width + [2*width]]
    assert [sorted(map(len, c)) for c in face_cycles] == list(map(sorted, expected_lengths))
    assert len(cycles(evaluate(edges, ALPHA + BETA))) == 1


if __name__ == '__main__':
    edge_names, coordinates = certificate()
    cases = 0
    for m in range(1, 52, 2):
        for s in range(1, m+1, 2):
            if m % s:
                continue
            l = m // s
            if gcd(s, 34*l) == gcd(l, 98) == 1:
                check_amplification(edge_names, coordinates, s, l)
                cases += 1
    print(f'Both moving first returns, signed Klein certificate and {cases} odd lifts passed.')
