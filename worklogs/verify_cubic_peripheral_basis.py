"""Check a free basis of 17 triangle returns, the seven remaining words, and enrichments."""

from itertools import permutations, product

from regina import engine as regina
from verify_cubic_prism_sphere_actions import components, four_row_group, parent
from verify_mirrored_involution_returns import original_group
from verify_six_sheet_three_page_returns import cycles

TREE = (4, 5, 6, 11, 16, 17, 22)
BASIS = (5, 19, 4, 6, 22, 16, 12, 20, 17, 9, 11, 23, 24, 21, 14, 2, 1)
CHECKS = {
    3: (24, 23, 22, -1, -2),
    7: (-21, 23, 22, 17, -22, 20, -6),
    8: (-20, 22, 16, 19, -5),
    10: (-12, 4, 6, 5, -11),
    13: (-1, 14, 16, 19, 11, -5, -20, 22, -17),
    15: (2, 14, 16, 19, -12, -9, -19),
    18: (19, 9, 4, -21, -24),
}


def reverse(word):
    return tuple(-x for x in reversed(word))


def reduced(word, cyclic=False):
    stack = []
    for x in word:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    if cyclic:
        while len(stack) > 1 and stack[0] == -stack[-1]:
            stack = stack[1:-1]
    return tuple(stack)


def substitute(word, values):
    return reduced(x for letter in word
                   for x in (values[abs(letter)] if letter > 0 else reverse(values[abs(letter)])))


def peripheral_basis():
    x, y = parent()
    vertex = [min(i, x[i], x[x[i]]) for i in range(24)]
    assert len(set(vertex)) == len(TREE) + 1
    seen = {vertex[0]}
    for _ in TREE:
        for e in TREE:
            ends = {vertex[e-1], vertex[y[e-1]]}
            if ends & seen:
                seen.update(ends)
    assert seen == set(vertex)
    triangles = {i+1: (x[i]+1, y[x[i]]+1, -i-1) for i in range(24)}
    edge_words = {i: () for i in TREE}
    for j in BASIS:
        face = triangles[j]
        missing = [i for i, e in enumerate(face) if abs(e) not in edge_words]
        pos, = missing
        value = reduced((*reverse(substitute(face[:pos], edge_words)), j,
                         *reverse(substitute(face[pos+1:], edge_words))))
        edge_words[abs(face[pos])] = value if face[pos] > 0 else reverse(value)
        assert substitute(face, edge_words) == (j,)
    assert len(edge_words) == 24
    for i, check in CHECKS.items():
        assert reduced(substitute(triangles[i], edge_words), cyclic=True) == check
    return edge_words


def arrows(word, values, size):
    steps = []
    for letter in word:
        p = values[abs(letter)]
        steps.append(p if letter > 0 else tuple(p.index(i) for i in range(size)))
    result = list(range(size))
    for p in steps:
        result = [p[i] for i in result]
    return tuple(result)


def full_group(values, edge_words, size):
    x, y = parent()
    trans = {i: arrows(w, values, size) for i, w in edge_words.items()}
    xx = tuple(x[i]*size + j for i in range(24) for j in range(size))
    yy = tuple(y[i]*size + trans[i+1][j] for i in range(24) for j in range(size))
    assert components((xx, yy))
    return original_group(xx, yy)


def graph_group(values, size):
    # Collapse just a spanning tree of the sheet graph. The last arrow in each
    # basis-permutation cycle is then eliminated using its own positive return.
    tree = regina.GroupPresentation()
    roots = list(range(size))

    def root(i):
        while roots[i] != i:
            i = roots[i]
        return i

    generators = {}
    for label in BASIS:
        p = values[label]
        for cycle in cycles(p):
            path = []
            for i in cycle[:-1]:
                u, v = root(i), root(p[i])
                if u != v:
                    roots[u] = v
                    generators[label, i] = ()
                else:
                    tree.addGenerator()
                    generators[label, i] = (tree.countGenerators(),)
                path.extend(generators[label, i])
            generators[label, cycle[-1]] = reverse(path)
    assert len({root(i) for i in range(size)}) == 1
    expected = 1 - size + sum(size - sum(1 for _ in cycles(p)) for p in values.values())
    assert expected == tree.countGenerators()
    for word in CHECKS.values():
        for cyc in cycles(arrows(word, values, size)):
            relation = []
            for i in cyc:
                j = i
                for letter in word:
                    label = abs(letter)
                    p = values[label]
                    if letter > 0:
                        relation.extend(generators[label, j])
                        j = p[j]
                    else:
                        j = p.index(j)
                        relation.extend(reverse(generators[label, j]))
            expression = regina.GroupExpression()
            for g in reduced(relation, cyclic=True):
                expression.addTermLast(abs(g)-1, 1 if g > 0 else -1)
            tree.addRelation(expression)
    return tree


def same_observables(left, right):
    assert left.abelianisation() == right.abelianisation()
    left.simplify()
    right.simplify()
    assert (left.countGenerators() == 0) == (right.countGenerators() == 0)


def refinements(parent_perm, stock, opposite):
    n = len(parent_perm)
    for h in stock:
        partner = parent_perm if opposite else tuple(parent_perm.index(i) for i in range(n))
        joint = tuple(partner[h[i]] for i in range(n))
        for orbit in cycles(parent_perm):
            sites = set(orbit)
            if any(h[i] not in sites for i in sites):
                break
            h_count = sum(cyc[0] in sites for cyc in cycles(h))
            joint_count = sum(cyc[0] in sites for cyc in cycles(joint))
            if h_count + joint_count != len(sites) + 1:
                break
        else:
            yield h


def check_path_and_enrichment():
    from math import comb, prod

    edge_words = peripheral_basis()
    old_count = decorated_count = 0
    for n in range(1, 4):
        identity = tuple(range(n))
        stock = list(permutations(identity))
        for a, b, c in product(stock, repeat=3):
            if not components((a, b, c)):
                continue
            values = dict.fromkeys(BASIS, identity)
            values.update({14: a, 16: b, 19: c})
            prefixes = [identity, a, arrows((14, 16), values, n),
                        arrows((14, 16, 19), values, n)]
            old = four_row_group(prefixes)
            same_observables(old, graph_group(values, n))
            same_observables(graph_group(values, n), full_group(values, edge_words, n))
            old_count += 1
            count = 0
            for r in refinements(c, stock, opposite=True):
                for s in refinements(r, stock, opposite=True):
                    for u in refinements(s, stock, opposite=False):
                        values.update({4: r, 6: s, 23: u})
                        same_observables(four_row_group(prefixes), graph_group(values, n))
                        count += 1
            expected = prod(comb(4*len(q), len(q)) // (3*len(q)+1) for q in cycles(c))
            assert count == expected
            decorated_count += count
    print("Native path inputs:", old_count)
    print("Nested decorations with the same group observables:", decorated_count)


def check_order_two_lift():
    edge_words = peripheral_basis()
    for size in (4, 8):
        values = dict.fromkeys(BASIS, tuple(range(size)))
        for label, mask in ((14, 1), (16, 3), (19, 1 if size == 4 else 5)):
            values[label] = tuple(i ^ mask for i in range(size))
        for group in (graph_group(values, size), full_group(values, edge_words, size)):
            group.simplify()
            if size == 4:
                assert group.countGenerators() == 1 and group.abelianisation().str() == "Z_2"
            else:
                assert group.countGenerators() == 0
        if size == 8:
            for word in [*((i,) for i in BASIS), *CHECKS.values()]:
                for orbit in cycles(arrows(word, values, size)):
                    assert {i ^ 4 for i in orbit}.isdisjoint(orbit)
    print("Verified order-two quotient, its passing double, and deck freeness on every return.")


if __name__ == '__main__':
    check_path_and_enrichment()
    check_order_two_lift()
