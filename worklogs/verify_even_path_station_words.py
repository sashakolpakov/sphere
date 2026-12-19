"""Check the two vertex-face incidence systems against the native interval rows."""

from verify_positive_tree_branch_extension import cycles, inverse, product
from verify_three_marker_banks import permutation


def rank(rows):
    basis = {}
    for row in rows:
        while row:
            bit = row.bit_length() - 1
            if bit not in basis:
                basis[bit] = row
                break
            row ^= basis[bit]
    return len(basis)


def component_count(a, b):
    unseen = set(range(len(a)))
    count = 0
    while unseen:
        todo = [unseen.pop()]
        count += 1
        while todo:
            x = todo.pop()
            for y in (a[x], b[x]):
                if y in unseen:
                    unseen.remove(y)
                    todo.append(y)
    return count


def setup(k):
    return (
        permutation(2*k, [(j, j+k) for j in range(k)]),
        permutation(2*k, [(j+k, j+1) for j in range(k-1)]),
    )


def check(q, k_match, r):
    size = len(q)
    k = size // 2
    assert component_count(k_match, r) == 1
    ri = inverse(r)
    f = len(cycles(product(k_match, ri)))
    v = len(cycles(r))
    assert v + f == k+1
    label = {x: j for j, row in enumerate(cycles(q)) for x in row}
    station = {x: j for j, row in enumerate(cycles(k_match)) for x in row}
    original = []
    for x, y in cycles(q):
        row = 0
        for i in (x, y, ri[x], ri[y]):
            row ^= 1 << station[i]
        original.append(row)
    # The pin removes the common station shift. Every row has even weight.
    native_betti = k-rank(original)
    rows = []
    for p in (ri, product(k_match, ri)):
        for cycle in cycles(p):
            row = 0
            for x in cycle:
                row ^= 1 << label[x]
            rows.append(row)
    assert native_betti == k-rank(rows)
    assert native_betti >= component_count(q, r) + component_count(q, product(k_match, ri))-1
    if native_betti == 1:
        q_prime = product(ri, product(q, r))
        assert component_count(q, q_prime) <= f+1
        assert component_count(product(k_match, product(q, k_match)), q_prime) <= v+1
    return native_betti


def antipode(q, q_prime):
    cycle = [0]
    for i in range(1, len(q)):
        edge = q if i % 2 else q_prime
        cycle.append(edge[cycle[-1]])
    assert len(set(cycle)) == len(q)
    half = len(q) // 2
    return permutation(len(q), [(x, y) for x, y in zip(cycle[:half], cycle[half:])])


def check_fixed_reflections(k):
    q, fixed = setup(k)
    clock = product(q, fixed)
    order = cycles(clock)[0]
    def shift(amount):
        shifted = order[amount:] + order[:amount]
        indices = dict(zip(order, shifted))
        return tuple(indices[j] for j in range(2*k))
    s = product(q, shift((k+1)//2))
    source = product(q, shift(k+1))
    assert product(s, product(q, s)) == source
    assert component_count(s, fixed) == component_count(s, q) == 1
    squares = []
    for x in range(2*k):
        square = {x, fixed[x], source[x], fixed[source[x]]}
        if len(square) == 4 and x == min(square):
            squares.append(square)
    assert len(squares) == (k-1)//2
    for selected in (squares[::2], squares[1::2], squares):
        chosen = set().union(*selected)
        v = tuple(fixed[i] if i in chosen else i for i in range(2*k))
        moving = product(s, v)
        assert product(moving, product(source, inverse(moving))) == q
        assert len(cycles(moving)) == k-2*len(selected)
        assert len(cycles(product(fixed, moving))) == 1+2*len(selected)
        assert check(q, fixed, moving) == 1


def free(*pieces):
    out = []
    for piece in pieces:
        for letter in piece:
            if out and out[-1] == -letter:
                out.pop()
            else:
                out.append(letter)
    return tuple(out)


def reverse(word):
    return tuple(-letter for letter in reversed(word))


def check_cross_square_words(signed):
    m = len(signed)
    k = 2*m+1
    assert m % 2 and sorted(abs(v) for v in signed) == list(range(1, m+1))
    size = 2*k
    # Specify the inverse station permutation and lift it with preserved signs.
    pi = list(range(k+1))
    for j, image in enumerate(signed, 1):
        pi[j] = image if image > 0 else k+image
        pi[k-j] = k-pi[j]
    vi = tuple(pi[i] if i <= k else -pi[-i % size] % size for i in range(size))
    reflection = tuple((-i-1) % size for i in range(size))
    ri = product(vi, reflection)
    moving = inverse(ri)
    target = tuple((k-2-i) % size for i in range(size))
    source = tuple((k-i) % size for i in range(size))
    assert product(ri, product(target, moving)) == source
    # The unlabelled decoder takes pairs of out-neighbours.
    station = lambda j: min(j, size-j)
    pairs = {tuple(sorted((station(moving[i]), station(moving[size-i])))) for i in range(1, k)}
    assert pairs == {(j-1, j+1) for j in range(1, k)}

    b = [(j+1,) for j in range(m+1)]
    b.append(reverse(b[m]))
    w = [b[0]] + [b[image] if image > 0 else reverse(b[-image]) for image in signed]
    tail = [(), ()]
    for j in range(1, m):
        tail.append(free(tail[j-1], w[j], reverse(b[j+1])))
    a1 = free(tail[m-1], w[m], reverse(tail[m]))
    a = [free(a1 if j % 2 else (), word) for j, word in enumerate(tail)]
    d = a + [free(a[j], b[j]) for j in reversed(range(m+1))]
    gi = lambda i: d[station(i % size)]
    for j in range(1, m+1):
        i = j-1
        assert not free(reverse(gi(i)), gi(target[i]), reverse(w[j]))
        i = (-j-1) % size
        row = free(reverse(gi(i)), gi(target[i]), reverse(w[j]))
        assert row == free(b[j+1], reverse(w[j]), b[j-1], reverse(w[j]))
    native_binary = []
    for x, y in cycles(target):
        row = 0
        for i in (x, y, ri[x], ri[y]):
            row ^= 1 << station(i)
        native_binary.append(row)
    assert k-rank(native_binary) == 1


if __name__ == "__main__":
    for k in (3, 8, 19):
        q, fixed = setup(k)
        assert check(q, fixed, q) == k
        clock = permutation(2*k, [[site for j in range(k) for site in (j, k+j)]])
        check(q, fixed, clock)
        flip = permutation(2*k, [(j+k, j+1) for j in range(0, k-1, 3)])
        check(q, fixed, product(flip, q))
    q, fixed = setup(3)
    source = permutation(6, [(0, 5), (1, 2), (3, 4)])
    s = antipode(q, source)
    assert product(s, product(q, s)) == source and check(q, fixed, s) == 1
    u = permutation(6, [(3, 1)])
    v = permutation(6, [(4, 2)])
    moving = product(u, product(s, v))
    moved_target = product(u, product(q, u))
    moved_source = product(v, product(source, v))
    assert product(moving, product(moved_source, inverse(moving))) == moved_target
    assert check(moved_target, fixed, moving) == 1
    for k in (3, 7, 19, 47):
        check_fixed_reflections(k)
    check_cross_square_words([2, -3, 1])
    check_cross_square_words([-5, 1, 3, -2, 4])
    check_cross_square_words([3, 6, -4, 1, -7, -2, 5])
    print("Verified the native and face-word ranks, their orbit bounds, and the odd antipodal example with independent station flips.")
