"""Exhaust the four comparisons on two and four blocks and check the crossed sample."""

from itertools import product


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def compose(p, q):
    return [p[i] for i in q]


def cycles(p):
    done = set()
    result = []
    for start in range(len(p)):
        if start in done:
            continue
        cycle = []
        i = start
        while i not in done:
            done.add(i)
            cycle.append(i)
            i = p[i]
        result.append(cycle)
    return result


def components(*permutations):
    n = len(permutations[0])
    owner = [-1] * n
    for i in range(n):
        if owner[i] != -1:
            continue
        owner[i] = i
        todo = [i]
        while todo:
            j = todo.pop()
            for p in permutations:
                k = p[j]
                if owner[k] == -1:
                    owner[k] = i
                    todo.append(k)
    return owner


def nc_partitions(n):
    if n == 0:
        yield ()
        return
    for p in nc_partitions(n - 1):
        yield p + ((n - 1,),)
        for i, block in enumerate(p):
            end = block[-1]
            if any(other[0] < end < other[-1] for other in p):
                continue
            yield p[:i] + (block + (n - 1,),) + p[i + 1:]


def from_cycles(n, partition):
    p = list(range(n))
    for orbit in partition:
        for i, j in zip(orbit, orbit[1:] + orbit[:1]):
            p[i] = j
    return p


def matchings(names):
    if not names:
        yield ()
        return
    for j in range(1, len(names)):
        for remainder in matchings(names[1:j] + names[j + 1:]):
            yield ((names[0], names[j]),) + remainder


def reduced(word):
    stack = []
    for x in word:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    while len(stack) >= 2 and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    return stack


def binary_rank(words):
    pivots = {}
    for word in words:
        row = 0
        for x in word:
            row ^= 1 << (abs(x) - 1)
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    return len(pivots)


def trivial_by_elimination(words, n):
    words = [reduced(word) for word in words]
    for _ in range(n):
        choices = []
        for j, word in enumerate(words):
            for x in word:
                if word.count(x) + word.count(-x) == 1:
                    choices.append((len(word), j, x))
        if not choices:
            return False
        _, j, x = min(choices)
        word = words.pop(j)
        cut = word.index(x)
        after = word[cut + 1:] + word[:cut]
        replacement = [-v for v in reversed(after)]
        result = []
        for w in words:
            new = []
            for letter in w:
                if letter == x:
                    new.extend(replacement)
                elif letter == -x:
                    new.extend(after)
                else:
                    new.append(letter)
            result.append(reduced(new))
        words = result
    return True


def first_return(p, retained):
    index = {site: j for j, site in enumerate(retained)}
    result = []
    for site in retained:
        i = p[site]
        while i not in index:
            i = p[i]
        result.append(index[i])
    return result


def words(p, signed):
    return [[signed[i] for i in orbit] for orbit in cycles(p)]


def planar(rotation, pairing):
    owner = components(rotation, pairing)
    return (
        len(cycles(rotation)) + len(cycles(pairing)) + len(cycles(compose(rotation, pairing)))
        == len(rotation) + 2 * len(set(owner))
    )


def check(pi, flip, B):
    m = len(pi)
    n = 2 * m
    K = [(i + 1) % n for i in range(n)]
    A = [i ^ 1 for i in range(n)]
    assert len(cycles(B)) + len(cycles(compose(inverse(B), K))) == n + 1
    sigma = [2 * pi[i // 2] + ((i % 2) ^ flip[i // 2]) for i in range(n)]
    gen = [0] * m
    pair_names = []
    for i in range(m):
        if i < pi[i]:
            pair_names.append(i)
            gen[i] = len(pair_names)
            gen[pi[i]] = -len(pair_names)
    signed = [gen[i // 2] for i in range(n)]
    wK = words(compose(K, sigma), signed)
    wB = words(compose(B, sigma), signed)
    assert all(not reduced(w) for w in words(sigma, signed) + words(compose(A, sigma), signed))
    passes = binary_rank(wK + wB) == len(pair_names)

    vis = [i for i in pair_names if flip[i]]
    crossing = any(i < j < pi[i] < pi[j] or j < i < pi[j] < pi[i]
                   for i in vis for j in vis)
    if crossing:
        assert not passes
        return 0, False

    retained = [j for j in range(n) if not flip[j // 2]]
    erased = {gen[i] for i in vis}
    assert all(abs(x) in erased for w in wK for x in reduced(w))
    assert binary_rank(wK) == len(erased)
    guard = [sigma[i] if flip[i // 2] else i for i in range(n)]
    R = first_return(compose(B, guard), retained)
    edge = first_return(A, retained)
    h = first_return(sigma, retained)
    short = [signed[i] for i in retained]
    raw_erased = [[x for x in w if abs(x) not in erased] for w in wB]
    raw_restricted = words(compose(R, h), short)

    def cyclic_multiset(rows):
        return sorted(min(tuple(w[i:] + w[:i]) for i in range(len(w))) for w in rows if w)

    assert cyclic_multiset(raw_erased) == cyclic_multiset(raw_restricted)
    assert planar(R, edge)
    if passes:
        assert planar(B, sigma) and planar(R, h)
        owner = components(R, edge)
        assert all(owner[i] == owner[h[i]] for i in range(len(h)))
        # Each original H component contributes one cone. The quotient of its cycle
        # space by the row rank of the mapping-cone presentation checks H1 directly.
        root = components(R, h)
        rv = {d: j for j, cyc in enumerate(cycles(R)) for d in cyc}
        reps = {c: rv[d] for d, c in enumerate(root)}
        squares = []
        for i in range(len(short)):
            if i > edge[i] or short[i] < 0:
                continue
            d = edge[i]
            four = [i, h[i], h[d], d]
            squares.append([rv[t] + 1 for t in four if rv[t] != reps[root[t]]])
        assert binary_rank(squares) == len(cycles(R)) - len(set(root))
    return int(passes), trivial_by_elimination(wK + wB, len(pair_names)) if passes else False


def main():
    for m, target in [(2, 14), (4, 1430)]:
        rotations = [from_cycles(2 * m, blocks) for blocks in nc_partitions(2 * m)]
        assert len(rotations) == target
        tested = passing = trivial = 0
        for pairs in matchings(tuple(range(m))):
            pi = from_cycles(m, pairs)
            for choice in product((0, 1), repeat=len(pairs)):
                flip = [0] * m
                for (i, j), bit in zip(pairs, choice):
                    flip[i] = flip[j] = bit
                for B in rotations:
                    rank_zero, empty = check(pi, flip, B)
                    tested += 1
                    passing += rank_zero
                    trivial += empty
        print(f'{m} blocks, {tested} tables, {passing} binary passes, {trivial} empty presentations')
    pi = [4, 9, 10, 7, 0, 8, 11, 3, 5, 1, 2, 6]
    flip = [0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0]
    B = [23, 2, 3, 1, 4, 12, 7, 8, 9, 10, 6, 11, 13, 14, 21, 16, 18, 17, 15, 19, 20, 22, 5, 0]
    assert check(pi, flip, B) == (1, True)
    print('12-block certificate passed')


if __name__ == '__main__':
    main()
