"""Compare private-edge tree equations to the full native positive quotient."""

from itertools import permutations, product
from math import factorial
from random import Random

from regina import engine as regina

from verify_complementary_packet_returns import component_count
from verify_doubled_dihedral_cycle_transfer import matchings
from verify_fixed_paired_prefix_transfer import fixed_prefixes, from_cycles
from verify_permutation_cycle_splits import planar
from verify_tree_shore_positive_cycles import compose, cycles, inverse
from verify_two_packet_clock_trees import orbit_names


def check(sequence, *, expect_trivial=False):
    n = len(sequence)//4
    r, t = fixed_prefixes(n)
    f = from_cycles([sequence], 4*n)
    private = from_cycles([[4*i+1, 4*i+2] for i in range(n)], 4*n)
    q = compose(private, f)
    assert planar(private, q) and planar(t, q)
    owner = orbit_names(q)
    tree = [[] for _ in range(n+1)]
    assert max(owner) == n
    for i in range(n):
        u, v = owner[4*i+1], owner[4*i+2]
        tree[u].append((v, i+1))
        tree[v].append((u, -i-1))
    group = regina.GroupPresentation(n)
    total = 0
    for i in range(n):
        start, end = owner[4*i], owner[4*i+3]
        parent = {start: None}
        stack = [start]
        while end not in parent:
            current = stack.pop()
            for neighbor, step in tree[current]:
                if neighbor not in parent:
                    parent[neighbor] = current, step
                    stack.append(neighbor)
        relation = regina.GroupExpression()
        relation.addTermLast(i, 1)
        current = end
        while current != start:
            current, step = parent[current]
            relation.addTermLast(abs(step)-1, -1 if step > 0 else 1)
            total += 1
        group.addRelation(relation)
    assert total <= 2*n
    group.simplify()
    if expect_trivial:
        assert group.countGenerators() == 0
    components = component_count(cycles(r) + cycles(q), 4*n)
    if not planar(r, q):
        return False
    native = matchings(r, inverse(t), q)
    corrected = native.group()
    corrected.addGenerator(components-1)
    assert corrected.abelianisation() == group.abelianisation()
    if group.countGenerators() == 0:
        assert components == 1 and native.isSphere()
    return True


def path_fixture(order, signs):
    n = len(order)
    up, down = [None]*n, [None]*n
    for i, edge in enumerate(order):
        down[edge] = 4*i + (2 if signs[i] else 1)
        up[edge] = 4*i + (1 if signs[i] else 2)
    sequence = [4*n-1, 4*n-4]
    for i in reversed(range(n-1)):
        sequence.extend((4*i+3, down[i], 4*i))
    return sequence + up + [down[-1]]


def random_tree(rng, n):
    boundary = [item for i in reversed(range(n)) for item in (4*i+3, 4*i)]
    order = list(range(n))
    rng.shuffle(order)
    stack = []
    endpoints = []
    for _ in range(2*n):
        if order and (not stack or rng.randrange(2)):
            i = order.pop()
            first = 4*i + 1 + rng.randrange(2)
            endpoints.append(first)
            stack.append(8*i+3-first)
        else:
            endpoints.append(stack.pop())
    positions = set(rng.sample(range(4*n), 2*n))
    a, b = iter(boundary), iter(endpoints)
    return [next(a) if i in positions else next(b) for i in range(4*n)]


if __name__ == "__main__":
    rng = Random(918352)
    for n in range(1, 7):
        for _ in range(40):
            check(random_tree(rng, n))
    for n in range(1, 6):
        good = total = 0
        for order in permutations(range(n)):
            if len(cycles(order)) != 1:
                continue
            for signs in product((False, True), repeat=n):
                good += check(path_fixture(order, signs), expect_trivial=True)
                total += 1
        assert total == 2**n * factorial(n-1)
        print(f"Path size {n}: {total} full-cycle tree solutions, {good} planar.")
