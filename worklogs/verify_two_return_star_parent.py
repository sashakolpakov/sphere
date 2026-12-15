"""Check the double-star-return lift and its full wreath action on ten sheets."""

from itertools import permutations
from math import factorial

from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


def group_order(generators):
    identity = tuple(range(len(generators[0])))
    reached = {identity}
    queue = [identity]
    for a in queue:
        for g in generators:
            b = compose(g, a)
            if b not in reached:
                reached.add(b)
                queue.append(b)
    return len(queue)


def check():
    # R=(0 1), V=(1 2 3 4). The black tree has a red hub and a blue hub.
    r, v = (1, 0, 2, 3, 4), (0, 2, 3, 4, 1)
    e = len(r)
    extra = tuple(range(e, 2*e))
    r_new = r + extra
    v_new = extra + v
    assert group_order((r_new, v_new)) == 2 * factorial(e)**2
    assert len(cycles(compose(v_new, inverse(r_new)))) == 1
    count = trees = spheres = both = 0
    for t in permutations(range(e)):
        t_new = t + extra
        is_sphere = native_table(r, v, t).isSphere()
        assert native_table(r_new, v_new, t_new).isSphere() == is_sphere
        tv = compose(t, v)
        assert compose(t_new, v_new) == extra + tv
        old_face = compose(compose(r, t), inverse(tv))
        new_face = compose(compose(r_new, t_new), inverse(compose(t_new, v_new)))
        assert len(cycles(new_face)) == len(cycles(old_face))
        tree = len(cycles(old_face)) == 1
        count += 1
        spheres += is_sphere
        trees += tree
        both += tree and is_sphere
    print(f"{count} paired sphere tests; {spheres} spheres, {trees} white trees, "
          f"{both} meeting both requirements; sheet group order {2 * factorial(e)**2}.")


if __name__ == "__main__":
    check()
