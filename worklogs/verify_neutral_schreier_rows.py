"""Verify the punctured presentation in the two-Schreier-graph note."""

A = (1, 2, 0, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11)
D = (9, 6, 3, 12, 7, 11, 1, 4, 10, 0, 8, 5, 2)
PORTS = (4, 7)
# Pairs give the original row index and the sheet generator to eliminate.
CERTIFICATE = (
    (0, 0), (9, 10), (1, 1), (6, 5), (2, 6), (3, 3),
    (10, 2), (8, 7), (11, 11), (5, 9), (12, 4),
)


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def reduce_word(word):
    reduced = []
    for letter in word:
        if reduced and reduced[-1] == -letter:
            reduced.pop()
        else:
            reduced.append(letter)
    return tuple(reduced)


def cyclically_reduce(word):
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def substitute(word, letter, replacement):
    substitutions = {letter: replacement, -letter: inverse(replacement)}
    return reduce_word(
        new for old in word for new in substitutions.get(old, (old,))
    )


def verify():
    # Signed one-based letters distinguish a generator from its inverse.
    rows = {
        j: (-(j + 1), A[j] + 1, D.index(j) + 1)
        for j in range(len(A)) if j not in PORTS
    }
    values = [(j + 1,) for j in range(len(A))]
    for index, generator in CERTIFICATE:
        row = cyclically_reduce(rows.pop(index))
        positions = [i for i, letter in enumerate(row) if abs(letter) == generator + 1]
        assert len(positions) == 1
        position = positions[0]
        letter = row[position]
        replacement = inverse(row[:position]) + inverse(row[position + 1:])
        rows = {j: substitute(word, letter, replacement) for j, word in rows.items()}
        values = [substitute(word, letter, replacement) for word in values]
    assert not rows
    u, v = 9, 13
    assert values == [
        (-u,), (-u,), (-u, v), (-u, v), (), (-v, u), (-v,), (),
        (u,), (), (u,), (u,), (v,),
    ]
    print('Verified 11 Tietze eliminations, two neutral ports and a free basis of rank 2.')


if __name__ == '__main__':
    verify()
