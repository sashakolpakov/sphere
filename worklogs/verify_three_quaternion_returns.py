"""Verify the six-block substitutions symbolically and trace the quaternion rectangles."""

from itertools import product

# Lowercase letters are positive and uppercase letters are their inverses.
# In a normal form (word, parity), the final bit denotes the exponent of c.
IDENTITY = ("", 0)
REFLECTION = ("", 1)
QUATERNION_WORDS = ("rrUU", "rURU", "Urur")


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == letter.swapcase():
            stack.pop()
        else:
            stack.append(letter)
    return "".join(stack)


def conjugate_by_c(word):
    return word.translate(str.maketrans("rRuU", "RrUu"))


def multiply(*elements):
    word, parity = IDENTITY
    for following, bit in elements:
        word += conjugate_by_c(following) if parity else following
        parity ^= bit
    return reduce_word(word), parity


def inverse(element):
    word, parity = element
    return multiply(("", parity), (word[::-1].swapcase(), 0))


def cyclically_equal(word, target):
    return len(word) == len(target) and word in target + target


def check_block_words():
    x = [("r", 1), ("U", 1), REFLECTION]
    z = ("v", 1)
    y = [x[0], multiply(x[2], x[0]), multiply(x[2], z)]
    registers = [IDENTITY, IDENTITY, z]
    b_words = []
    c_words = []
    for i in range(3):
        previous = (i - 1) % 3
        following = (i + 1) % 3
        b_words.append(multiply(registers[i], inverse(y[previous]),
                                x[previous], registers[previous]))
        c_words.append(multiply(y[i], x[previous], inverse(registers[following]),
                                y[following]))
    assert all(bit and multiply((word, bit), (word, bit)) == IDENTITY for word, bit in x)
    assert b_words[:2] == c_words[:2] == [IDENTITY, IDENTITY]
    p, r_word = b_words[2], c_words[2]
    assert p == ("vRu", 0) and r_word == ("vUR", 0)
    first_return_words = [p[0], conjugate_by_c(p[0]),
                          r_word[0], conjugate_by_c(r_word[0])]
    fixed = [reduce_word(word.replace("v", "Ur")) for word in first_return_words]
    assert fixed[0] == ""
    for word, target in zip(fixed[1:], QUATERNION_WORDS, strict=True):
        assert cyclically_equal(word, target)


def quaternion_multiply(left, right):
    i, j = left
    k, ell = right
    return (i + (-1) ** j * k + 2 * ((j + ell) // 2)) % 4, (j + ell) % 2


def check_rectangles():
    red = {(0, 0): "A", (2, 0): "B", (1, 1): "C", (3, 1): "D"}
    blue = {(0, 1): "0", (1, 0): "1", (2, 1): "2", (3, 0): "3"}
    moves = {"r": (1, 0), "R": (3, 0), "u": (0, 1), "U": (2, 1)}
    rectangles = {}
    for start in product(range(4), range(2)):
        for word in QUATERNION_WORDS:
            position = start
            vertices = []
            for step in word:
                vertices.append(position)
                position = quaternion_multiply(position, moves[step])
            assert position == start and len(set(vertices)) == 4
            row = "".join(sorted(red[v] for v in vertices if v in red))
            column = "".join(sorted(blue[v] for v in vertices if v in blue))
            rectangles.setdefault(row, []).append(column)
    for row in rectangles:
        rectangles[row].sort()
    first = ["01", "02", "03", "12", "23"]
    second = ["01", "03", "12", "13", "23"]
    assert rectangles == {"AB": ["01", "23"], "CD": ["03", "12"],
                          "AC": first, "BD": first, "AD": second, "BC": second}


if __name__ == "__main__":
    check_block_words()
    check_rectangles()
    print("Six native words, two shores, three residual words, 24 distinct rectangles verified.")
