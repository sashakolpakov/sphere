"""Compare marked packet equations with the native square stabilizer."""
from regina import engine as regina
from verify_rectangle_return_group import square_group
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def cyclic_map(order):
    return dict(zip(order, order[1:] + order[:1]))


def rotation(size, order):
    return [cyclic_map(order).get(i, i) for i in range(size)]


def cycle_defect(left, right):
    return len(left) + 2 - sum(len(cycles(row)) for row in
                               (left, right, compose(left, right)))


def add_equation(group, terms):
    relation = regina.GroupExpression()
    for generator, exponent in terms:
        relation.addTermLast(generator, exponent)
    group.addRelation(relation)


def compare(order, starts, eta_images, root_cut):
    n = len(order)
    successor = cyclic_map(order)
    previous = {v: k for k, v in successor.items()}
    firsts = [i for i in order if i in starts]
    assert order[0] == firsts[0]
    c = cyclic_map(firsts)
    beginning, last = firsts[0], firsts[-1]
    t = lambda i: (i + 1) % n
    eta = dict(zip(sorted(starts), eta_images))
    back = {v: k for k, v in eta.items()}
    size = 2 * n + 1 + len(starts)
    a = lambda i: 1 + i
    b = lambda i: 1 + n + i
    m = {j: 2 * n + 1 + k for k, j in enumerate(sorted(starts))}
    theta = list(range(size))
    lists = [[] for _ in theta]
    lists[0] = [0] + [a((root_cut - i) % n) for i in range(n)]
    for i in range(n):
        theta[a(i)], theta[b(i)] = b(i), a(i)
        if i in starts:
            theta[m[i]] = m[eta[i]]
            lists[a(t(i))].append(m[i])
        lists[a(t(i))].append(b(i))

    packet = [0]
    for j in firsts:
        members = [j]
        while successor[members[-1]] not in starts:
            members.append(successor[members[-1]])
        packet.extend([m[j], *map(a, members), *map(b, reversed(members))])
    closing = rotation(size, packet)
    paths = [[size + v for v in group] + [i] for i, group in enumerate(lists)]

    def close(returns):
        result = list(range(2 * size))
        for i, path in enumerate(paths):
            for u, v in zip(path, path[1:]):
                result[u] = v
            result[i] = paths[returns[i]][0]
        return result

    x = [(i + size) % (2 * size) for i in range(2 * size)]
    old, s = close(theta), close(closing)
    r = compose(old, x)
    y = compose(x, compose(inverse(s), r))
    t_firsts = sorted(starts)
    black_expected = len(starts) + 1 - len(cycles(
        [t_firsts.index(eta[i]) for i in t_firsts])) - len(cycles([
            t_firsts.index(back[t_firsts[(k + 1) % len(starts)]])
            for k in range(len(starts))]))
    assert cycle_defect(x, r) == black_expected

    q = list(range(size))
    for i in range(n):
        if i not in starts:
            q[a(previous[i])], q[b(i)] = b(i), a(previous[i])
        else:
            q[m[i]], q[b(i)] = b(i), m[back[c[i]]]
    q[b(last)], q[0] = 0, m[back[beginning]]
    assert tuple(q) == compose(inverse(theta), closing)
    kappa = rotation(size, [child for end in packet for child in lists[end]])
    assert cycle_defect(y, s) == cycle_defect(inverse(q), kappa)

    packet_group = regina.GroupPresentation(n)
    for i in range(n):
        if i in starts:
            u = firsts[firsts.index(i)-1]
            terms = [(i,-1),(t(back[i]),1),(t(u),-1),(u,1)]
        else:
            terms = [(i,-1),(t(i),1),(previous[i],1)]
        add_equation(packet_group, terms)
    add_equation(packet_group, [(last,-1),(t(last),1)])
    native = square_group(x, r, y, s)
    assert str(packet_group.abelianisation()) == str(native.abelianisation())
    for group in (packet_group, native):
        group.simplify()
    return (cycle_defect(x, r), cycle_defect(y, s),
            packet_group.countGenerators(), native.countGenerators())


def main():
    # Nested dependence on 4,5,6. Its middle generator has two internal inputs.
    assert compare([2,4,5,6,0,1,3], {0,2}, [2,0], 5) == (0,0,0,0)
    # A single nonfirst placed after the numerical successor of the pin.
    for n in (3, 6, 12):
        order = [2,1,*range(3,n),0]
        starts = set(order) - {1}
        eta = cyclic_map([i for i in order if i in starts])
        assert compare(order, starts, [eta[i] for i in sorted(starts)], 2) == (0,0,0,0)
    compare([2,4,3,0,1], {0,1,2,4}, [1,4,0,2], 2)
    print("The marker presentations, both rotation defects and the sphere examples agree.")


if __name__ == "__main__":
    main()
