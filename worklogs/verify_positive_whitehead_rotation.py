"""Planarity with prescribed relative signs at paired positive Whitehead stars.

A presentation is a nonempty sequence of nonempty cyclic words, with variable
names 0,...,g-1. The number of words need not equal g. Entries of each returned
star are positions in the concatenated words. The two signs of a cubic variable
are flipped together. Passing twists={x,...} to Diagram takes the same slot
order at the two stars of each listed variable, and the opposite order at all
other variables. Solution counts refer to named paired-flip assignments.
"""

from dataclasses import dataclass
from itertools import permutations, product
from random import Random


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def cycles(p):
    visited = set()
    result = []
    for i in range(len(p)):
        if i in visited:
            continue
        orbit = []
        while i not in visited:
            visited.add(i)
            orbit.append(i)
            i = p[i]
        result.append(orbit)
    return result


class Diagram:
    def __init__(self, words, twists=()):
        if not isinstance(words, (list, tuple)) or not words:
            raise ValueError("expected a nonempty list of cyclic positive words")
        names = []
        successor = []
        for word in words:
            if not isinstance(word, (list, tuple)) or not word:
                raise ValueError("each cyclic positive word must be nonempty")
            if any(type(x) is not int or x < 0 for x in word):
                raise ValueError("use nonnegative integer variable names, without inverses")
            first = len(names)
            names.extend(word)
            successor.extend(list(range(first + 1, len(names))) + [first])
        self.size = len(names)
        distinct = set(names)
        if len(distinct) != max(names) + 1:
            raise ValueError("expected consecutive variable names starting at 0")
        self.variables = len(distinct)
        if not isinstance(twists, (set, frozenset, list, tuple)) or any(
            type(x) is not int or x not in distinct for x in twists
        ):
            raise ValueError("twists must name variables present in the words")
        self.twists = frozenset(twists)
        self.slots = [[] for _ in range(self.variables)]
        for i, x in enumerate(names):
            self.slots[x].append(i)
        if any(len(s) not in (2, 3) for s in self.slots):
            raise ValueError("each variable must occur exactly two or three times")
        self.successor = successor
        self.predecessor = inverse(successor)
        self.cubic = [x for x, slots in enumerate(self.slots) if len(slots) == 3]
        self.bit = {x: i for i, x in enumerate(self.cubic)}
        self.ends = [(2 * names[i], 2 * names[successor[i]] + 1) for i in range(self.size)]
        self.basis = self.cycle_basis()

    def cycle_basis(self):
        adjacency = [[] for _ in range(2 * self.variables)]
        for e, (a, b) in enumerate(self.ends):
            adjacency[a].append((b, e))
            adjacency[b].append((a, e))
        parent = {0: (None, None)}
        stack = [0]
        while stack:
            v = stack.pop()
            for w, e in adjacency[v]:
                if w not in parent:
                    parent[w] = (v, e)
                    stack.append(w)
        if len(parent) < len(adjacency):
            raise ValueError("disconnected Whitehead turn graph")
        paths = {}
        for v in parent:
            path = set()
            w = v
            while parent[w][0] is not None:
                w, e = parent[w]
                path.add(e)
            paths[v] = path
        tree = {e for _, e in parent.values()}
        basis = []
        for e, (a, b) in enumerate(self.ends):
            if e in tree:
                continue
            edges = paths[a] ^ paths[b] ^ {e}
            ports = [set() for _ in adjacency]
            for used in edges:
                u, v = self.ends[used]
                ports[u].add(used)
                ports[v].add(used)
            basis.append(ports)
        return basis

    def positive_orders(self, assignment):
        return [s[::-1] if x in self.bit and assignment >> self.bit[x] & 1 else list(s)
                for x, s in enumerate(self.slots)]

    def stars(self, assignment):
        result = []
        for x, order in enumerate(self.positive_orders(assignment)):
            minus = order if x in self.twists else reversed(order)
            result.extend((order, [self.predecessor[i] for i in minus]))
        return result

    def direct_face_genus(self, assignment):
        # Use the 2d directed darts; the minus dart of physical edge e is d+e.
        d = self.size
        rotate = [0] * (2 * d)
        for v, edges in enumerate(self.stars(assignment)):
            darts = [e + (v % 2) * d for e in edges]
            for i, j in zip(darts, darts[1:] + darts[:1]):
                rotate[i] = j
        faces = len(cycles([rotate[(i + d) % (2 * d)] for i in range(2 * d)]))
        return (2 - 2 * self.variables + d - faces) // 2

    def commutator_genus(self, assignment):
        # On the d occurrence slots the two successive steps around a face
        # act by gamma s^-1 gamma^-1 s, composing from right to left.
        if self.twists:
            raise ValueError("the commutator formula is for untwisted variables")
        gamma = [0] * self.size
        for order in self.positive_orders(assignment):
            for a, b in zip(order, order[1:] + order[:1]):
                gamma[a] = b
        undo = inverse(gamma)
        commutator = [gamma[self.predecessor[undo[self.successor[i]]]]
                      for i in range(self.size)]
        return (2 - 2 * self.variables + self.size - len(cycles(commutator))) // 2

    def intersection(self, first, second, stars):
        value = 0
        for v, cyclic_order in enumerate(stars):
            if not first[v] or not second[v]:
                continue
            endpoints = []
            # Two parallel lanes cross an edge without twisting if their orders
            # on the two vertex-disk boundaries are opposite.
            lanes = (0, 1) if v % 2 == 0 else (1, 0)
            for e in cyclic_order:
                for lane in lanes:
                    if e in (first[v] if lane == 0 else second[v]):
                        endpoints.append(lane)
            if len(endpoints) != 4:
                raise ArithmeticError("basis walks must be simple circuits")
            value ^= int(endpoints[0] != endpoints[1] and endpoints[0] == endpoints[2])
        return value

    def equations(self):
        stars = self.stars(0)
        result = []
        for j, first in enumerate(self.basis):
            for second in self.basis[:j]:
                mask = 0
                for x in self.cubic:
                    for v in (2 * x, 2 * x + 1):
                        if first[v] and second[v] and first[v] != second[v]:
                            mask ^= 1 << self.bit[x]
                result.append((mask, self.intersection(first, second, stars)))
        return result

    def series_kernel_rows(self):
        """Return the homogeneous paired-flip equations, one per nonbridge series class."""
        rows = {}
        for edge, (left, right) in enumerate(self.ends):
            signature = tuple(i for i, cycle in enumerate(self.basis) if edge in cycle[left])
            if not signature:
                continue
            row = rows.get(signature, 0)
            for vertex in (left, right):
                generator = vertex // 2
                if generator in self.bit:
                    row ^= 1 << self.bit[generator]
            rows[signature] = row
        return list(rows.values())


@dataclass(frozen=True)
class RotationSolution:
    cubic_variables: tuple
    witness: int
    kernel_basis: tuple
    positive_stars: tuple

    @property
    def count(self):
        return 1 << len(self.kernel_basis)


def solve(diagram):
    """Return None for an inconsistent valid input; malformed inputs raise ValueError."""
    pivots = {}
    for mask, rhs in diagram.equations():
        while mask:
            pivot = (mask & -mask).bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = (mask, rhs)
                break
            subtract, constant = pivots[pivot]
            mask ^= subtract
            rhs ^= constant
        else:
            if rhs:
                return None

    def backsolve(free, homogeneous):
        answer = free
        for pivot in sorted(pivots, reverse=True):
            row, rhs = pivots[pivot]
            value = ((row & answer).bit_count() & 1) ^ (0 if homogeneous else rhs)
            answer |= value << pivot
        return answer

    witness = backsolve(0, False)
    basis = tuple(backsolve(1 << i, True) for i in range(len(diagram.cubic)) if i not in pivots)
    return RotationSolution(tuple(diagram.cubic), witness, basis,
                            tuple(map(tuple, diagram.positive_orders(witness))))


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            bit = row.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = row
                break
            row ^= pivots[bit]
    return len(pivots)


def check_case(words, twists=(), ordinary_equations=None):
    d = Diagram(words, twists)
    equations = d.equations()
    if not twists:
        dense = [mask for mask, _ in equations]
        sparse = d.series_kernel_rows()
        if not binary_rank(dense) == binary_rank(sparse) == binary_rank(dense + sparse):
            raise AssertionError("series classes and cycle intersections give different kernels")
    if twists:
        if ordinary_equations is None:
            ordinary_equations = Diagram(words).equations()
        index = 0
        for j, first in enumerate(d.basis):
            for second in d.basis[:j]:
                old_mask, old_rhs = ordinary_equations[index]
                correction = 0
                for x in d.twists:
                    v = 2 * x + 1
                    if first[v] and second[v] and first[v] != second[v]:
                        correction ^= 1
                if equations[index] != (old_mask, old_rhs ^ correction):
                    raise AssertionError("twisted reference disagrees with minus-star correction")
                index += 1
    solution = solve(d)
    affine = set()
    if solution is not None:
        affine.add(solution.witness)
        for vector in solution.kernel_basis:
            affine.update(x ^ vector for x in tuple(affine))
        if len(affine) != solution.count:
            raise AssertionError("dependent kernel generators")
    planar = set()
    for assignment in range(1 << len(d.cubic)):
        genus = d.direct_face_genus(assignment)
        if not twists and d.commutator_genus(assignment) != genus:
            raise AssertionError("commutator disagrees with dart face tracing")
        if genus == 0:
            planar.add(assignment)
        rows = [0] * len(d.basis)
        index = 0
        stars = d.stars(assignment)
        for j, first in enumerate(d.basis):
            for i, second in enumerate(d.basis[:j]):
                mask, base = equations[index]
                index += 1
                value = d.intersection(first, second, stars)
                if base ^ ((mask & assignment).bit_count() & 1) != value:
                    raise AssertionError("paired-star flip formula disagrees with lane drawing")
                rows[i] |= value << j
                rows[j] |= value << i
        if binary_rank(rows) != 2 * genus:
            raise AssertionError("intersection rank disagrees with surface genus")
    if planar != affine:
        raise AssertionError("affine solutions differ from planar rotations")
    return len(planar), 1 << len(d.cubic)


def verify():
    for bad in ([], [[]], [[-1]], [[True, True]], [[1, 1]], [[0]], [[0, 0, 0, 0]],
                [[0, 0], [1, 1]]):
        try:
            Diagram(bad)
        except ValueError:
            continue
        raise AssertionError("unsupported or disconnected words accepted")
    for bad in ({2}, {-1}, {True}, ["0"], 1):
        try:
            Diagram([[0, 0]], bad)
        except ValueError:
            continue
        raise AssertionError("unsupported twist set accepted")
    connected = rejected = assignments = unsatisfiable = 0
    twisted_inputs = twisted_assignments = 0

    def test(names, perm):
        nonlocal connected, rejected, assignments, unsatisfiable, twisted_inputs, twisted_assignments
        words = [[names[i] for i in orbit] for orbit in cycles(perm)]
        try:
            count, total = check_case(words)
        except ValueError as error:
            if str(error) != "disconnected Whitehead turn graph":
                raise
            rejected += 1
            return
        connected += 1
        assignments += total
        unsatisfiable += count == 0
        d = Diagram(words)
        ordinary_equations = d.equations()
        # All sign sets, including degree-two variables whose sign is immaterial.
        for choices in range(1, 1 << d.variables):
            twists = {x for x in range(d.variables) if choices >> x & 1}
            _, rotations = check_case(words, twists, ordinary_equations)
            twisted_inputs += 1
            twisted_assignments += rotations

    # All named degree lists and all labelled word-successor permutations
    # through six slots. No restriction on how the slots split into words.
    for g in range(1, 4):
        for profile in product((2, 3), repeat=g):
            if sum(profile) > 6:
                continue
            names = [x for x, degree in enumerate(profile) for _ in range(degree)]
            for perm in permutations(range(len(names))):
                test(names, perm)
    small = (connected, rejected, assignments, unsatisfiable)
    small_twisted = (twisted_inputs, twisted_assignments)
    # Mixed and all-cubic larger systems challenge nonconstant equation rows.
    rng = Random(314159)
    for profile in ((2, 3, 3), (3, 3, 3), (2, 3, 2, 3), (3, 3, 3, 3), (3, 2, 3, 2, 3)):
        names = [x for x, degree in enumerate(profile) for _ in range(degree)]
        for _ in range(48):
            perm = list(range(len(names)))
            rng.shuffle(perm)
            test(names, perm)
    print("connected, disconnected, assignments, no planar solution")
    print("all profiles and word-successors through six slots:", small)
    print("including seeded larger cases:", (connected, rejected, assignments, unsatisfiable))
    print("additional nonempty sign sets and rotations, exhaustive:", small_twisted)
    print("additional nonempty sign sets and rotations, total:", (twisted_inputs, twisted_assignments))


if __name__ == "__main__":
    verify()
