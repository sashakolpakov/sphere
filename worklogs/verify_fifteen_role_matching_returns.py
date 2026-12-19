"""Check the fixed fifteen-role pure-pair transfer with formal directed edge words."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_complementary_matching_forests import orbit_labels
from verify_positive_tree_branch_extension import cycles, cyclic_word, inverse, invert_word
from verify_seven_block_lifts import cancel, compose, inv, labelled, mul


def permutation(rows):
    result = [-1] * sum(map(len, rows))
    for row in rows:
        for i, j in zip(row, row[1:] + row[:1]):
            assert result[i] == -1
            result[i] = j
    return tuple(result)


STARS = ((0, 5, 2, 13), (1, 11, 3, 9, 4), (6, 10), (7, 12), (8, 14))
WORDS = ((0,), (1, 2), (3, 4, 5, 6, 7, 8), (9, 10), (11, 12), (13, 14))
P, Q = map(permutation, (STARS, WORDS))
ROLE_GENERATOR = {r: g for g, row in enumerate(STARS) for r in row}
H = mul(Q, P, inverse(Q))
MIXED = ((0, 10), (1, 8), (2, 3, 7), (4, 6), (5,), (9, 12), (11, 13, 14))


def reverse_arrow(arrow):
    perm, labels = arrow
    back = inverse(perm)
    return back, [invert_word(labels[i]) for i in back]


def follow(arrows, word, i):
    pieces = []
    for letter in word:
        perm, labels = arrows[letter]
        pieces.extend(labels[i])
        i = perm[i]
    return i, cancel(pieces)


def orbit_words(perm, labels):
    """Allow either orientation and starting point of each lifted return."""
    rows = Counter()
    for row in cycles(perm):
        letters = [x for i in row for x in labels[i]]
        signature = min(cyclic_word(letters), cyclic_word(invert_word(letters)))
        if signature:
            rows[signature] += 1
    return rows


def role_pair(u, j):
    size = len(u)
    # A right action i.w means the inverse of the left permutation for w.
    # U steps have distinct formal directed edge labels; J pairs use one
    # formal letter in opposite directions and all J loops are capped.
    steps = {
        1: (inverse(u), [(i + 1,) for i in range(size)]),
        2: (j, [() if i == k else ((1 if i < k else -1) * (size + min(i, k) + 1),)
                for i, k in enumerate(j)]),
    }
    steps[-1], steps[-2] = reverse_arrow(steps[1]), reverse_arrow(steps[2])
    y = [follow(steps, (1, 2), i) for i in range(size)]
    y_step = tuple(i for i, _ in y), [w for _, w in y]
    y_back = reverse_arrow(y_step)
    arrows = steps[2], y_step, y_back, y_back, steps[-2]

    p, q, labels = [], [], []
    for i in range(size):
        for r in range(15):
            successor, words = arrows[ROLE_GENERATOR[r]]
            p.append(15 * i + P[r])
            q.append(15 * successor[i] + Q[r])
            labels.append(words[i])
    return tuple(p), tuple(q), labels, steps


def check(u, j):
    size = len(u)
    p, q, edge_words, steps = role_pair(u, j)
    h = mul(q, p, inverse(q))
    assert h == tuple(15 * i + H[r] for i in range(size) for r in range(15))
    components = orbit_labels(p, h)
    assert components == [15 * i for i in range(size) for _ in range(15)]
    assert len(set(orbit_labels(p, q))) == 1
    recovered_j = tuple(q[15 * i] // 15 for i in range(size))
    recovered_inverse_u = tuple(q[q[15 * i + 1]] // 15 for i in range(size))
    assert (recovered_j, inverse(recovered_inverse_u)) == (j, u)

    # An original commutator, read independently in U,J; J^2 is already
    # the identity as a labelled path. U and J returns use the same steps.
    relator = (2, 1, 2, 1, 2, -1, 2, -1)
    commutator = [follow(steps, relator, i) for i in range(size)]
    targets = tuple(i for i, _ in commutator)
    v = mul(j, u, j)
    assert targets == inverse(mul(v, u, inverse(v), inverse(u)))
    original = orbit_words(*steps[1]) + orbit_words(*steps[2])
    original += orbit_words(targets, [w for _, w in commutator])
    assert orbit_words(q, edge_words) == original


# Left permutations in the reverse transfer. In compose(), each resulting
# signed edge word is printed in the temporal order in which arrows were read.
REVERSE_U = permutation(((0,), (1,), (2,), (3, 4), (5, 6, 7, 8)))
REVERSE_J = permutation(((0, 3), (1, 5), (2, 7), (4, 6), (8,)))


def nine_role_readings():
    letters = [()] * 9
    letters[0], letters[3] = (1,), (2,)
    u, j = (REVERSE_U, letters), labelled(REVERSE_J)
    v = compose(j, u, j)
    q, words = compose(v, u, inv(v), inv(u))
    paths = cycles(q)
    assert paths == [(0, 7, 6), (1, 5, 8), (2, 3, 4)]
    assert [cancel(sum((words[i] for i in row), ())) for row in paths] == [
        (-1, -2, 1, 2), (), (1, -2, -1, 2)]
    uj, moves = compose(u, j)
    assert cycles(uj) == [(0, 4, 7, 2, 8, 5, 1, 6, 3)]
    assert sum((moves[i] for i in cycles(uj)[0]), ()) == (2, 1)
    tree = [(4, 3), (5, 6), (6, 7), (7, 8)]
    tree += [(i, k) for i, k in enumerate(REVERSE_J) if i < k]
    seen = {0}
    for _ in tree:
        seen.update(b for a, b in tree if a in seen)
        seen.update(a for a, b in tree if b in seen)
    assert len(tree) == 8 and len(seen) == 9


def check_reverse(a, b):
    size = len(a)
    ident = tuple(range(size))
    u, j, labels = [], [], []
    for i in range(size):
        for r in range(9):
            step = {0: a, 3: b}.get(r, ident)
            u.append(9 * step[i] + REVERSE_U[r])
            j.append(9 * i + REVERSE_J[r])
            if r == 0:
                labels.append((i + 1,))
            elif r == 3:
                labels.append((i + size + 1,))
            else:
                labels.append(())
    u, j = tuple(u), tuple(j)
    assert len(set(orbit_labels(u, j))) == 1
    assert sum(i == k for i, k in enumerate(j)) == size
    assert tuple(u[9 * i] // 9 for i in range(size)) == a
    assert tuple(u[9 * i + 3] // 9 for i in range(size)) == b
    assert len(cycles(mul(u, j))) == len(cycles(mul(a, b)))

    u_arrow, j_arrow = (u, labels), labelled(j)
    v = compose(j_arrow, u_arrow, j_arrow)
    q, q_labels = compose(v, u_arrow, inv(v), inv(u_arrow))
    a_arrow = a, [(i + 1,) for i in range(size)]
    b_arrow = b, [(size + i + 1,) for i in range(size)]
    comm = compose(a_arrow, b_arrow, inv(a_arrow), inv(b_arrow))
    assert orbit_words(u, labels) == orbit_words(*a_arrow) + orbit_words(*b_arrow)
    assert orbit_words(q, q_labels) == {
        row: 2 * count for row, count in orbit_words(*comm).items()}


def check_native_edge_roles():
    # Follow an ordered tetrahedron edge. Each visited face is the facet
    # opposite its numerical corner. The transport across it exchanges
    # this corner with its specified partner.
    face_steps = (1, 2, -1, -2)
    opposite = (2, 3, 0, 1)
    traces = []
    for first_edge, first_face in [((1, 3), 0), ((0, 2), 1), ((0, 1), 2)]:
        edge, face, trace = first_edge, first_face, []
        while not trace or (edge, face) != (first_edge, first_face):
            trace.append(face_steps[face])
            partner = opposite[face]
            swap = {face: partner, partner: face}
            edge = tuple(swap.get(x, x) for x in edge)
            face, = set(range(4)).difference((*edge, partner))
        traces.append(tuple(trace))
    assert traces == [(1,), (2,), (-1, -2, 1, 2)]


def main():
    check_native_edge_roles()
    nine_role_readings()
    reverse_tests = 0
    assert tuple(cycles(mul(inverse(H), P))) == MIXED
    assert len(set(orbit_labels(P, H))) == 1
    assert len(STARS) * 2 + len(MIXED) == 15 + 2
    checked = fixed = 0
    for size in range(1, 6):
        all_perms = list(permutations(range(size)))
        for j in all_perms:
            if inverse(j) != j:
                continue
            for u in all_perms:
                if len(set(orbit_labels(u, j))) != 1:
                    continue
                check(u, j)
                checked += 1
                fixed += any(i == k for i, k in enumerate(j))

    for size in range(1, 5):
        for a in permutations(range(size)):
            for b in permutations(range(size)):
                if len(set(orbit_labels(a, b))) == 1:
                    check_reverse(a, b)
                    reverse_tests += 1

    rng = Random(130584)
    for size in (9, 17, 64, 223):
        shuffle = rng.sample(range(size), size)
        j = list(range(size))
        for i, k in zip(shuffle[:size // 2:2], shuffle[1:size // 2:2]):
            j[i], j[k] = k, i
        u = permutation((tuple(rng.sample(range(size), size)),))
        check(u, tuple(j))
    print(f"{checked} transitive inputs, {fixed} with a fixed J site; "
          "four additional transitive actions through degree 223; "
          f"{reverse_tests} transitive pairs in the reverse transfer")


if __name__ == "__main__":
    main()
