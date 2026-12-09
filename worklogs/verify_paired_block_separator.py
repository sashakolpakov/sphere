"""Independent exact replay of the paired-block separator theorem.

Run with ordinary Python for the return/word checks.  Add --regina with
Regina on PYTHONPATH to build the actual four-colour tetrahedral table.
This is a certificate verifier: it does not search for successful schedules.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


def cycle(order):
    result = list(range(len(order)))
    for a, b in zip(order, order[1:] + order[:1]):
        result[a] = b
    return result


def inverse(p):
    result = [0] * len(p)
    for a, b in enumerate(p):
        result[b] = a
    return result


def cycles(p):
    unseen = set(range(len(p)))
    result = []
    while unseen:
        a = min(unseen)
        row = []
        while a in unseen:
            unseen.remove(a)
            row.append(a)
            a = p[a]
        result.append(row)
    return result


def interval(p, a, d):
    result = [a]
    while result[-1] != d:
        a = p[result[-1]]
        assert a != result[0], ("different return cycles", result[0], d)
        result.append(a)
    return result


def first_return(p, retained):
    """Return a dictionary in the original names, not a new numbering."""
    retained = set(retained)
    result = {}
    for a in retained:
        b = p[a]
        while b not in retained:
            b = p[b]
        result[a] = b
    return result


def split(p, a, d):
    """Literal (a z) p (d z), with the old p fixing fresh z."""
    z = len(p)
    extended = p + [z]
    result = []
    for x in range(z + 1):
        right = z if x == d else d if x == z else x
        y = extended[right]
        result.append(z if y == a else a if y == z else y)
    return result


def reduce_word(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def invert_word(word):
    return tuple(-x for x in reversed(word))


class Returns:
    def __init__(self, sigma):
        self.g = len(sigma)
        self.u = inverse(cycle(list(range(2 * self.g + 1))))
        self.v = inverse(cycle([0] + [x for i in sigma for x in (2*i, 2*i-1)]))
        self.words = [()] + [(-i,) if a % 2 else (i,)
                             for a in range(1, 2*self.g + 1)
                             for i in [(a+1)//2]]
        self.killed = set()
        self.history = []

    def delta(self):
        ui = inverse(self.u)
        return [self.v[ui[a]] for a in range(len(ui))]

    def apply(self, triple):
        a, b, d = triple
        interval(self.delta(), a, b)
        U = reduce_word(x for slot in interval(self.u, a, d)
                        for x in self.words[slot])
        V = reduce_word(x for slot in interval(self.v, b, d)
                        for x in self.words[slot])
        relation = reduce_word(U + invert_word(V))
        # The chosen seed library uses literal one-generator kills only.
        assert len(relation) == 1, (triple, relation)
        generator = abs(relation[0])
        assert generator not in self.killed
        z = len(self.u)
        new_words = self.words + [U]
        new_words[d] = reduce_word(self.words[d] + invert_word(U))
        self.killed.add(generator)
        self.words = [reduce_word(x for x in word if abs(x) != generator)
                      for word in new_words]
        self.u = split(self.u, a, d)
        self.v = split(self.v, b, d)
        self.history.append((triple, relation))
        return z


@dataclass(frozen=True)
class Seed:
    sigma: tuple[int, ...]
    moves: tuple[tuple[int, int, int], ...]


@dataclass(frozen=True)
class Join:
    low: object
    high: object


NONTRIVIAL = Seed((2, 4, 1, 3), ((0, 0, 1), (0, 0, 5),
                               (1, 2, 3), (1, 8, 3)))
EMPTY = Seed((), ())
SINGLETON = Seed((1,), ((0, 0, 1),))
IDENTITY4 = Seed((1, 2, 3, 4), tuple((2*i-1, 2*i, 2*i-1) for i in range(1, 5)))


def source_word(tree):
    if isinstance(tree, Seed):
        return tree.sigma
    low, high = source_word(tree.low), source_word(tree.high)
    shift = len(low) + 1
    return low + (shift,) + tuple(shift + i for i in high)


def is_bridge(u, v, edge):
    """Bridge test in the actual bipartite return graph, including loops in lists."""
    us, vs = cycles(u), cycles(v)
    left = {a: i for i, row in enumerate(us) for a in row}
    right = {a: len(us) + i for i, row in enumerate(vs) for a in row}

    def component_count(omit):
        parent = list(range(len(us) + len(vs)))

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        for a in range(len(u)):
            if a != omit:
                x, y = find(left[a]), find(right[a])
                parent[x] = y
        return len({find(a) for a in parent})

    return component_count(edge) == component_count(None) + 1


def check_child_projection(full, child, names, generator_names):
    retained = set(names.values())
    for fp, cp in ((full.u, child.u), (full.v, child.v)):
        projected = first_return(fp, retained)
        assert all(projected[names[a]] == names[cp[a]] for a in range(len(cp)))
    for a, word in enumerate(child.words):
        expected = tuple((1 if x > 0 else -1)*generator_names[abs(x)] for x in word)
        assert full.words[names[a]] == expected
    # Check the whole cofacial implication, not just the next scheduled pair.
    full_faces = {a: i for i, row in enumerate(cycles(full.delta())) for a in row}
    for row in cycles(child.delta()):
        assert len({full_faces[names[a]] for a in row}) == 1


def replay(tree):
    sigma = source_word(tree)
    state = Returns(sigma)
    if isinstance(tree, Seed):
        for move in tree.moves:
            state.apply(move)
        assert state.killed == set(range(1, state.g + 1))
        return state

    low_size = len(source_word(tree.low))
    separator = low_size + 1
    separator_a, separator_b = 2*separator-1, 2*separator
    low_root = state.apply((0, 0, separator_a))
    high_root = separator_a
    assert state.killed == {separator}
    assert all(state.words[a] == () for a in (0, separator_a, separator_b, low_root))

    def separator_invariants():
        assert inverse(state.u)[0] == inverse(state.v)[0]
        assert state.delta()[0] == 0
        # Remove 0 from both lists, then test the physical separator edge.
        kept = [a for a in range(len(state.u)) if a != 0]
        rename = {a: i for i, a in enumerate(kept)}
        up = first_return(state.u, kept)
        vp = first_return(state.v, kept)
        u = [rename[up[a]] for a in kept]
        v = [rename[vp[a]] for a in kept]
        assert is_bridge(u, v, rename[separator_b])

    separator_invariants()
    # Run high first to exercise the root a_separator in the displayed chart.
    for subtree, root, shift in ((tree.high, high_root, separator),
                                 (tree.low, low_root, 0)):
        certificate = replay(subtree)
        child = Returns(source_word(subtree))
        names = {0: root}
        generator_names = {i: shift + i for i in range(1, child.g + 1)}
        for i in range(1, child.g + 1):
            names[2*i-1], names[2*i] = 2*(shift+i)-1, 2*(shift+i)
        check_child_projection(state, child, names, generator_names)
        for move, relation in certificate.history:
            actual = tuple(names[a] for a in move)
            child_z = child.apply(move)
            full_z = state.apply(actual)
            names[child_z] = full_z
            expected = tuple((1 if x > 0 else -1)*generator_names[abs(x)] for x in relation)
            assert state.history[-1][1] == expected
            check_child_projection(state, child, names, generator_names)
            separator_invariants()
    assert len(state.history) == state.g
    assert state.killed == set(range(1, state.g + 1))
    assert all(not word for word in state.words)
    return state


def insert_after(p, a):
    z = len(p)
    result = p + [p[a]]
    result[a] = z
    return result


def native_rows(sigma, second_moves):
    """Construct A,B,D independently, without using the return-update helper."""
    g = len(sigma)
    n = 2*g + 1
    u = cycle(list(range(n)))
    v = cycle([0] + [x for i in sigma for x in (2*i, 2*i-1)])
    ui = inverse(u)
    delta = [v[ui[i]] for i in range(n)]
    di = inverse(delta)
    A = list(range(2*n))
    B = A.copy()
    D = A.copy()
    for i in range(n):
        A[i], A[n+i] = n+i, i
        B[n+i], B[i] = delta[i], n+di[i]
        D[i], D[n+u[i]] = n+u[i], i
    original = [row.copy() for row in (A, B, D)]

    def insert(triple):
        nonlocal A, B, D
        a, b, d = triple
        Ai, Bi = inverse(A), inverse(B)
        current_u = [Ai[D[i]] for i in range(len(A))]
        current_v = [Bi[D[i]] for i in range(len(A))]
        current_delta = [Bi[A[i]] for i in range(len(A))]
        interval(current_u, a, d)
        interval(current_v, b, d)
        interval(current_delta, a, b)
        A, B, D = insert_after(A, a), insert_after(B, b), insert_after(D, d)

    for i in range(1, g + 1):
        insert((2*i-1, 2*i-1, 2*i))
    physical = {i: n+u[i] for i in range(n)}
    reference = Returns(sigma)
    for triple, _ in second_moves:
        new_slot = len(A)
        insert(tuple(physical[a] for a in triple))
        local_new = reference.apply(triple)
        physical[local_new] = new_slot
        Ai, Bi = inverse(A), inverse(B)
        native_u, native_v = [Ai[D[i]] for i in range(len(A))], [Bi[D[i]] for i in range(len(A))]
        assert all(native_u[physical[i]] == physical[reference.u[i]] for i in physical)
        assert all(native_v[physical[i]] == physical[reference.v[i]] for i in physical)
    for row, old in zip((A, B, D), original):
        assert first_return(row, range(2*n)) == dict(enumerate(old))
    assert len(A) * 2 == 12*g + 4
    return A, B, D


def regina_check(rows):
    import regina
    if not hasattr(regina, "Triangulation3"):
        from regina import engine as regina

    q = len(rows[0])
    tri = regina.Triangulation3()
    tetrahedra = [tri.newTetrahedron() for _ in range(2*q)]
    for colour, row in enumerate((list(range(q)),) + rows):
        for a, b in enumerate(row):
            tetrahedra[a].join(colour, tetrahedra[q+b], regina.Perm4())
    assert tri.isValid() and tri.isClosed() and tri.isOrientable()
    assert tri.homology().isTrivial()
    before = tri.size()
    tri.simplify()
    assert tri.isSphere()
    return before, tri.size()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    args = parser.parse_args()
    fixtures = [
        ("2413 + separator + 2413", Join(NONTRIVIAL, NONTRIVIAL)),
        ("left nested (child auxiliary corners)", Join(Join(NONTRIVIAL, SINGLETON), NONTRIVIAL)),
        ("right nested (child auxiliary corners)", Join(NONTRIVIAL, Join(SINGLETON, NONTRIVIAL))),
        ("independent identity and nontrivial children", Join(IDENTITY4, NONTRIVIAL)),
        ("empty low child", Join(EMPTY, NONTRIVIAL)),
        ("empty high child", Join(NONTRIVIAL, EMPTY)),
        ("both children empty", Join(EMPTY, EMPTY)),
    ]
    for label, tree in fixtures:
        sigma = source_word(tree)
        state = replay(tree)
        rows = native_rows(sigma, state.history)
        detail = ""
        if args.regina:
            original, reduced = regina_check(rows)
            detail = f"; Regina S^3, {original}->{reduced} tetrahedra"
        print(f"PASS {label}: sigma={sigma}; {state.g} exact rank drops{detail}", flush=True)


if __name__ == "__main__":
    main()
