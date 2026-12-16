"""Check the four active triangular basis faces and the rank repair on sparse tiles."""

from itertools import product

from verify_cubic_prism_sphere_actions import original_group, parent
from verify_mixed_face_port_maps import compose, inverse
from verify_six_sheet_three_page_returns import cycles, path

TREE = (2, 3, 7, 12, 14, 18, 24)
BASIS = (2, 15, 14, 3, 24, 18, 1, 10, 22, 13, 12, 21, 11, 16, 6, 19, 8)
ACTIVE = (10, 15, 16, 24)


def reverse(word):
    return tuple(-i for i in reversed(word))


def reduce_word(word):
    stack = []
    for i in word:
        if stack and stack[-1] == -i:
            stack.pop()
        else:
            stack.append(i)
    return tuple(stack)


def substitute(word, terms):
    return reduce_word(i for sym in word for i in
                       (terms[abs(sym)] if sym > 0 else reverse(terms[abs(sym)])))


def inv_class(word):
    stack = []
    for i in word:
        if stack and stack[-1] == i:
            stack.pop()
        else:
            stack.append(i)
    while len(stack) > 1 and stack[0] == stack[-1]:
        stack = stack[1:-1]
    if not stack:
        return ""
    return min("".join(p[k:]+p[:k]) for p in (stack, stack[::-1]) for k in range(len(p)))


def parent_drill():
    x, y = parent()
    reps = [min(i, x[i], x[x[i]]) for i in range(24)]
    forest = set(TREE)
    connected = {reps[0]}
    for _ in range(8):
        for e in TREE:
            u, v = reps[e-1], reps[y[e-1]]
            if u in connected or v in connected:
                connected.update((u, v))
    assert len(connected) == 8 == len(forest)+1
    edges = {i: () for i in TREE}
    faces = [(x[i]+1, y[x[i]]+1, -i-1) for i in range(24)]
    for j in BASIS:
        word = faces[j-1]
        k, = [n for n, i in enumerate(word) if abs(i) not in edges]
        entry = word[k]
        left, right = substitute(word[:k], edges), substitute(word[k+1:], edges)
        solved = (*reverse(left), j, *reverse(right))
        edges[abs(entry)] = solved if entry > 0 else reverse(solved)
        assert substitute(word, edges) == (j,)
    checks = []
    for j, word in enumerate(faces, 1):
        if j not in BASIS:
            check = substitute(word, edges)
            checks.append(inv_class("abcd"[ACTIVE.index(abs(i))] for i in check if abs(i) in ACTIVE))
    assert checks == [inv_class(w) for w in ("bdc", "acdb", "ba", "cb", "", "bda", "d")]
    return x, y, edges


def matchings(sites):
    if not sites:
        yield {}
        return
    i, *others = sites
    for j in others:
        for rest in matchings(tuple(k for k in others if k != j)):
            yield {i: j, j: i, **rest}


def ncycles(p):
    return len(list(cycles(p)))


def tiles():
    b = (0, 2, 1, 4, 3, 6, 5, 7)
    d = tuple(i ^ 1 for i in range(8))
    banks = []
    for matching in matchings(tuple(range(8))):
        a = tuple(matching[i] for i in range(8))
        w = path(a, b)
        if ncycles(w) == 1 and ncycles(path(w, d)) == 5:
            banks.append(a)
    assert len(banks) == 10
    stock = [(a, b, c, d) for a, c in product(banks, repeat=2)
             if ncycles(path(a, c, b)) <= 3]
    assert len(stock) == 24
    return stock


def join(parts):
    maps = [[], [], [], []]
    ends = []
    for tile in parts:
        start = len(maps[0])
        for target, p in zip(maps, tile):
            target.extend(start+j for j in p)
        if start:
            ends.append(start)
    for k in ends:
        assert maps[1][k-1:k+1] == [k-1, k]
        maps[1][k-1:k+1] = [k, k-1]
    return tuple(map(tuple, maps))


def check_join(parts, parent_data):
    a, b, c, d = join(parts)
    e = len(a)
    old = (a, b, c, tuple(range(e)))
    x, y, edges = parent_data
    for voltages in (old, (a, b, c, d)):
        identity = tuple(range(e))
        images = {j: p for j, p in zip(ACTIVE, voltages)}
        yy = []
        for i in range(24):
            t = identity
            for sym in edges[i+1]:
                m = images.get(abs(sym), identity)
                t = compose(m if sym > 0 else inverse(m), t)
            yy.extend(e*y[i]+j for j in t)
        xx = tuple(e*x[i]+j for i in range(24) for j in range(e))
        result = original_group(xx, yy)
        if voltages == old:
            assert result.abelianisation().rank() >= sum(len(tile[0]) == 8 for tile in parts)
        else:
            result.simplify()
            assert result.countGenerators() == 0


def main():
    parent_data = parent_drill()
    stock = tiles()
    padding = ((1, 0), (0, 1), (0, 1), (0, 1))
    for tile in stock:
        check_join([tile], parent_data)
    for parts in ([stock[0], stock[7]], [padding, stock[2], padding],
                  [stock[4], padding, stock[10]], [stock[0], stock[18], stock[21]]):
        check_join(parts, parent_data)
    print("Verified 24 eight-site repairs and four assemblies, including three independent Betti defects.")


if __name__ == "__main__":
    main()
