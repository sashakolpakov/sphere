"""Check cut orientation, provenance and shortest signed-band cycles."""
from collections import deque
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon, disk_cycles, shortest_binary_voltage_curve


def euler_and_boundary(rotation, partner):
    boundary = tuple(rotation[y] for y in partner)
    return (len(list(disk_cycles(rotation))) - len(partner)//2,
            len(list(disk_cycles(boundary))))


def exhaustive_one_bit(rotation, partner, voltages):
    disks = list(disk_cycles(rotation))
    owner = {x: i for i, face in enumerate(disks) for x in face}
    best = None
    for i in range(len(disks)):
        todo = deque([(i, 0, 0)])
        seen = {(i, 0)}
        while todo:
            u, parity, d = todo.popleft()
            if u == i and parity:
                best = d if best is None else min(d, best)
                break
            for x in disks[u]:
                state = (owner[partner[x]], parity ^ voltages[x])
                if state not in seen:
                    seen.add(state)
                    todo.append((*state, d+1))
    return best or 0


def run():
    rng = Random(99017)
    # A bouquet of two interleaved loops gives a punctured torus.
    f = (1, 2, 3, 0)
    q = (2, 3, 0, 1)
    labels = (1, 2, -1, -2)
    assert euler_and_boundary(f, q) == (-1, 1)
    f1, q1, a1, source = cut_normal_ribbon(f, q, labels, [(0,)])
    assert euler_and_boundary(f1, q1) == (-1, 3)
    assert all(a1[i] == labels[source[i]] and source[q1[i]] == q[source[i]]
               for i in range(len(q1)))
    try:
        cut_normal_ribbon(f, q, labels, [(0,), (1,)])
    except ValueError:
        pass
    else:
        raise AssertionError("The two interleaved loops should cross")

    trials = 0
    for size in range(4, 41, 2):
        for _ in range(4):
            permutation = list(range(size))
            rng.shuffle(permutation)
            f = tuple(permutation)
            pairs = list(range(size))
            rng.shuffle(pairs)
            q = [-1]*size
            a = [0]*size
            val = [0]*size
            for i in range(0, size, 2):
                x, y = pairs[i:i+2]
                q[x], q[y] = y, x
                a[x], a[y] = i+1, -i-1
                val[x] = val[y] = rng.randrange(2)
            route = shortest_binary_voltage_curve(f, q, val)
            assert len(route) == exhaustive_one_bit(f, q, val)
            if route:
                f1, q1, a1, origin = cut_normal_ribbon(f, q, a, [route])
                old, boundary = euler_and_boundary(f, q)
                new, after = euler_and_boundary(f1, q1)
                assert old == new and after == boundary+2
                second = shortest_binary_voltage_curve(f1, q1, [val[x] for x in origin])
                f2, q2, a2, origin2 = cut_normal_ribbon(f1, q1, a1, [second] if second else [], origin)
                assert all(a2[i] == a[origin2[i]] and origin2[q2[i]] == q[origin2[i]]
                           for i in range(len(q2)))
            trials += 1
    print(f"Checked {trials} small signed ribbons and an interleaved punctured-torus model.")


if __name__ == '__main__':
    run()
