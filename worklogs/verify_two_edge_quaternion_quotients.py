"""Verify an exact sparse retraction and the phase returns of its column words."""

from verify_balanced_quaternion_free_basis import (
    TREE, UNITS, inverse, multiply, reduce_word, substitute, trace_returns,
)


def project(word, active):
    names = {edge: i+1 for i, edge in enumerate(active)}
    return reduce_word((1 if a > 0 else -1)*names[abs(a)] for a in word if abs(a) in names)


def verify_retraction(active):
    raw, _ = trace_returns()
    basis_rows = [reduce_word(d for d in word if abs(d) not in TREE) for word in raw]
    faces = [reduce_word(basis_rows[i]+basis_rows[i+2]+basis_rows[i+1]) for i in range(0, 24, 3)]
    relators = [w for w in basis_rows+faces if not project(w, active)]
    other_edges = set(range(1, 25))-TREE-set(active)
    while other_edges:
        options = [(sum(abs(d) == edge for row in relators for d in row)*len(word), j, edge)
                   for j, word in enumerate(relators) for edge in other_edges
                   if sum(abs(d) == edge for d in word) == 1]
        assert options, other_edges
        _, index, edge = min(options)
        word = relators[index]
        i = next(i for i, a in enumerate(word) if abs(a) == edge)
        replacement = inverse(word[:i])+inverse(word[i+1:])
        if word[i] < 0:
            replacement = inverse(replacement)
        relators = [substitute(w, edge, replacement) for w in relators]
        other_edges.remove(edge)
    assert all(not w for w in relators)
    return [project(w, active) for w in basis_rows+faces]


def phase_returns(active, increment, length):
    """P increments the phase and left s_i is the inverse right Cayley step."""
    words = []
    for initial_phase in range(3):
        for initial_site in range(8):
            phase, site = initial_phase, initial_site
            word = []
            for _ in range(length):
                phase = (phase+increment) % 3
                site = multiply(site, UNITS[phase] ^ 4)
                word.append(-(1+3*site+phase))
            assert (phase, site) == (initial_phase, initial_site)
            words.append(project(word, active))
    return words


def verify():
    first = verify_retraction((1, 4))
    second = verify_retraction((1, 17))
    a, b = [1], [2]
    blank = [[], [], []]
    triples = [
        (first, [blank, blank, [[], a, []], [[], b, []],
                 [[-2, 1, 2], [], [-1]], [b, [], [-2]], blank, blank]),
        (second, [blank, [[-1, -2, 1], b, []], [[], a, []], blank,
                  [a, [], [-1]], blank, [[], [], b], blank]),
    ]
    for rows, expected in triples:
        assert rows[:24] == [w for triple in expected for w in triple]
        assert rows[24:] == [reduce_word(r[0]+r[2]+r[1]) for r in expected]
    for increment, length in [(0, 4), (1, 6), (-1, 3)]:
        words = phase_returns((1, 17), increment, length)
        assert all(w in ([], [-1], [-2]) for w in words)
        assert [-1] in words and [-2] in words
    print('Both sparse F2 retractions and all 72 coarse phase returns verified.')


if __name__ == '__main__':
    verify()
