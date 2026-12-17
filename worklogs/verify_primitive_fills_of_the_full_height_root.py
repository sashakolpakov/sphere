"""Construct a hidden-root boundary chart and certify primitive filling words."""

from argparse import ArgumentParser
from functools import lru_cache
from itertools import permutations
from random import Random

from verify_adaptive_ribbon_cap_voltages import euler, find_primitive, sew, verify_flat
from verify_fission_table_with_a_square_root import TABLE
from verify_hidden_full_root_height_clock import build, full, stock
from verify_primitive_ribbon_fillings import freely_reduce, inverse_word
from verify_removed_exceptional_cycle import constellations
from verify_reversing_cycle_registrations import cycles
from verify_ternary_square_triangle_test import cycle, inverse


class Components:
    def __init__(self, n):
        self.parent = list(range(n))

    def root(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def unite(self, x, y):
        x, y = self.root(x), self.root(y)
        if x == y:
            return False
        self.parent[x] = y
        return True


def exposed(c):
    ports = tuple(i for i, j in enumerate(c) if i == j)
    u, v = [constellations(c, tuple(i ^ d for i in range(len(c))), ports)
            for d in (1, 3)]
    assert u is not None and v is not None
    return ports, (u, v, inverse(u), inverse(v))


@lru_cache(maxsize=8)
def reference(b):
    c, _ = build(stock(tuple(range(b))))
    ports, maps = exposed(c)
    u, v = maps[:2]
    order = list(inverse(u))
    predecessor = list(u)
    pieces = Components(len(ports))
    for i, j in enumerate(order):
        pieces.unite(i, j)
    priority = list(range(len(ports)))
    Random(0).shuffle(priority)
    for i in priority:
        if pieces.unite(i, v[i]):
            j = order[v[i]]
            x, y = predecessor[i], predecessor[j]
            order[x], order[y] = j, i
            predecessor[i], predecessor[j] = y, x
    port_order = tuple(i for piece in cycles(order) for i in piece)
    return ports, maps, port_order


def completion(phases):
    n = len(phases["D"])
    c, _ = build(phases)
    ports, maps = exposed(c)
    _, old_maps, old_order = reference(n//2)
    for target in range(len(ports)):
        address = {0: target}
        queue = [0]
        valid = True
        for i in queue:
            for src, dst in zip(old_maps, maps):
                j, t = src[i], dst[address[i]]
                if j not in address:
                    address[j] = t
                    queue.append(j)
                elif address[j] != t:
                    valid = False
                    break
            if not valid:
                break
        if valid and len(queue) == len(ports) - 4*n:
            break
    else:
        raise AssertionError("The two based port maps disagree")
    for i in range(len(ports)):
        if i not in address:
            address[i] = i
    assert len(set(address.values())) == len(ports)
    completed = list(c)
    cycle(completed, [ports[address[i]] for i in old_order])
    return tuple(completed)


def reduce_word(*pieces):
    return freely_reduce((x for part in pieces for x in part), int.__neg__)


def ordinary_voltages(phases):
    a, d, k = (phases[x] for x in ("A", "D", "K"))
    n = len(d)
    root = n-1
    height = {i: (min(i, k[i])//2+1,) for i in range(root)}
    state = {root: (n//2+1,)}
    i = root
    for _ in range(n-1):
        j = d[i]
        state[j] = reduce_word(inverse_word(height[j]), inverse_word(state[i]))
        i = j
    height[root] = reduce_word(inverse_word(state[i]), inverse_word(state[root]))
    words = []
    for row, entries in enumerate(TABLE):
        for i in range(n):
            words.append(())
            for slot, original in enumerate(entries, 1):
                cell = (13, "K") if (row, slot) == (14, 2) else original
                if cell is None:
                    words.append(())
                    continue
                label, j = cell, i
                if isinstance(cell, tuple):
                    label, letter = cell
                    j = phases[letter][i]
                h, t, z = height[j], height[a[j]], state[j]
                by_label = (h, z, reduce_word(t, inverse_word(z)), (), t, z,
                            reduce_word(h, z), (), z, inverse_word(z), t,
                            inverse_word(t), z, h)
                words.append(inverse_word(by_label[label]))
    return tuple(words)


def boundary(pi):
    phases = stock(tuple(pi))
    if phases is None:
        raise ValueError("The proposed full root splits into several cycles")
    c = completion(phases)
    n = len(c)
    clockwise_a = inverse(tuple(c[i ^ 1] for i in range(n)))
    clockwise_b = tuple(c[i ^ 3] for i in range(n))
    rotation = tuple(clockwise_a) + tuple(n+i for i in clockwise_b)
    partner = tuple(range(n, 2*n)) + tuple(range(n))
    positive = ordinary_voltages(phases)
    words = positive + tuple(inverse_word(w) for w in positive)
    verify_flat(rotation, partner, words)
    owners = {dart: vertex for vertex, disk in enumerate(cycles(rotation)) for dart in disk}
    forest = Components(max(owners.values())+1)
    tree = set()
    for i, w in enumerate(positive):
        if not w and forest.unite(owners[i], owners[n+i]):
            tree.update((i, n+i))
    flags = [i for i in range(2*n) if i not in tree]
    new_id = {x: i for i, x in enumerate(flags)}
    contracted = []
    for x in flags:
        y = rotation[x]
        while y in tree:
            y = rotation[partner[y]]
        contracted.append(new_id[y])
    triple = (tuple(contracted), tuple(new_id[partner[i]] for i in flags),
              tuple(words[i] for i in flags))
    verify_flat(*triple)
    return triple


def total_genus(r, p):
    components = Components(len(r))
    for i in range(len(r)):
        components.unite(i, r[i])
        components.unite(i, p[i])
    chi = euler(r, p)
    return len({components.root(i) for i in range(len(r))}) - chi//2


def fill(pi, seed=17, starts=8):
    r, p, words = boundary(pi)
    rank = len(pi)+1
    assert total_genus(r, p) == rank
    rng = Random(seed)
    lengths = []
    while rank > 1:
        selected = find_primitive(r, p, words, rng, starts)
        if selected is None:
            break
        _, curve, word, pivot = selected
        tail = word[pivot+1:] + word[:pivot]
        replacements = {word[pivot]: inverse_word(tail), -word[pivot]: tail}
        r, p, lifted, _ = sew(r, p, words, curve)
        words = tuple(reduce_word(*(replacements.get(x, (x,)) for x in w)) for w in lifted)
        verify_flat(r, p, words)
        lengths.append(len(curve))
        rank -= 1
    assert total_genus(r, p) == rank
    return rank, lengths


def sample(b, seed):
    rng = Random(seed)
    while True:
        order = list(range(b))
        rng.shuffle(order)
        pi = list(range(b))
        cycle(pi, order)
        if stock(tuple(pi)) is not None:
            return tuple(pi)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("b", type=int)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--seed", type=int, default=17)
    args = parser.parse_args()
    if args.all:
        stock_list = (pi for pi in permutations(range(args.b)) if full(pi) and stock(pi) is not None)
    else:
        stock_list = [sample(args.b, args.seed)]
    tested = passed = max_cost = 0
    for pi in stock_list:
        tested += 1
        rank, lengths = fill(pi, args.seed)
        if rank == 1:
            passed += 1
            max_cost = max(max_cost, sum(lengths))
        if not args.all:
            print("order", pi, "residual rank", rank, "band traversals", lengths)
    print(f"{passed}/{tested} packets reached the solid torus; maximum certified cost {max_cost}.")
