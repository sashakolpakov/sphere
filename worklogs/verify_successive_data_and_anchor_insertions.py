"""Check the two daughter lengths directly in the full phase rosters."""

from itertools import permutations

from verify_alternating_guard_returns import cycles, rotation
from verify_phase_inflated_height_clocks import restrict


def test(sigma, insertion):
    h = len(sigma)
    mate = dict(enumerate(h + v for v in sigma))
    mate.update({v: k for k, v in list(mate.items())})
    c = rotation([list(range(4 * h))])
    e = {2 * i + phase: 2 * mate[i] + phase for i in mate for phase in (0, 1)}
    a = {c[i]: e[i] for i in c}
    active = {0}
    lengths = []
    for j in insertion:
        data, anchor = 2 * j + 1, 2 * (j + 1)
        c0, a0 = restrict(c, active), restrict(a, active)
        old = {t: a0[c0[t]] for t in active}
        assert len(list(cycles(old))) == 1
        active.add(data)
        c1, a1 = restrict(c, active), restrict(a, active)
        pred_c = next(t for t in active if c1[t] == data)
        pred_q = a1[data]
        distance = 0
        t = pred_q
        while t != pred_c:
            t = old[t]
            distance += 1
        faces = list(cycles({t: a1[c1[t]] for t in active}))
        assert len(faces) == 2
        assert sorted(map(len, faces)) == sorted((distance + 1, len(active) - distance - 1))
        assert all(sum(t == data or c1[t] == data for t in face) == 1 for face in faces)
        lengths.append(min(map(len, faces)))
        active.add(anchor)
        c2, a2 = restrict(c, active), restrict(a, active)
        assert len(list(cycles({t: a2[c2[t]] for t in active}))) == 1
    return tuple(lengths)


if __name__ == '__main__':
    count = 0
    for h in range(1, 6):
        for sigma in permutations(range(h)):
            for insertion in permutations(range(h)):
                test(sigma, insertion)
                count += 1
    print(f"Checked the splits and lengths in {count} pairs of orders.")
