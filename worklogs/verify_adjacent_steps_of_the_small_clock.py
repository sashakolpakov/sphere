"""Find the two upper bands killing every numerical step in a small clock."""

from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon, disk_cycles
from verify_half_turn_gates_in_ordered_chunks import chunk_clocks, half_turn_gates
from verify_primitive_ribbon_fillings import freely_reduce, inverse_word
from verify_two_matching_batches_on_paired_prisms import cap_batch


def upper_step_curves(rotation, opposite, provenance, names, first_clock):
    """Return one two-band curve per x with A(x-1)=x, and its private disks."""
    copies = {}
    for dart, source in enumerate(provenance):
        if isinstance(source, int):
            copies.setdefault(names[source], []).append(dart)
    disks = list(disk_cycles(rotation))
    owner = {x: i for i, disk in enumerate(disks) for x in disk}
    occupied = set()
    curves = {}
    for x in range(1, len(first_clock)):
        if first_clock[x-1] != x:
            continue
        z = 6*x
        row = (copies['U', z, 1, 'e'][-1], copies['U', z+2, 1, 'e'][0])
        assert all(owner[opposite[a]] == owner[b] for a, b in zip(row, reversed(row)))
        # Read each disk clockwise from the displayed positive letter.
        patterns = (
            (z, ((0,1,'e'),(0,1,'r'),(-1,1,'e'),None,(2,-1,'e'),(2,-1,'r'),(3,-1,'e'),None)),
            (z+3, ((3,1,'e'),(3,1,'r'),(2,1,'e'),None,(-1,-1,'e'),(-1,-1,'r'),(0,-1,'e'),None)),
        )
        for dart, (start, expected) in zip(row, patterns):
            face = owner[dart]
            assert face not in occupied
            occupied.add(face)
            disk = disks[face]
            tag = []
            for v in disk:
                old = provenance[v]
                if isinstance(old, tuple):
                    tag.append(None)
                else:
                    side, s, sign, role = names[old]
                    assert side == 'U'
                    tag.append((s-z, sign, role))
            i = tag.index((start-z, 1, 'e'))
            assert tuple(tag[i:]+tag[:i]) == expected
        curves[x] = row
    signs = [1 if x < y else -1 for x, y in enumerate(opposite)]
    cut_normal_ribbon(rotation, opposite, signs, list(curves.values()))
    return curves, occupied


def check(A, P):
    n = len(A)
    B = chunk_clocks((range(n), A, P))
    f, q, names, p, upper, lower, orbits = half_turn_gates(B, 3)
    prev = {y: x for x, y in enumerate(B)}
    pinv = {y: x for x, y in enumerate(p)}
    roots = {min(c) for c in disk_cycles(B)}

    def height(i):
        return () if i in roots else (i+1,)

    def reduce(*words):
        return freely_reduce((v for w in words for v in w), int.__neg__)

    increments = [reduce(inverse_word(height(prev[i])), height(i)) for i in range(3*n)]
    w = []
    for _, s, sign, role in names:
        i, odd = divmod(s, 2)
        word = increments[i] if not odd else inverse_word(increments[pinv[i]])
        w.append((word if sign == 1 else inverse_word(word)) if role == 'e' else ())
    # The same upper octagons occur with either choice of small odd cap.
    for omit in (False, True):
        active = upper + [row for row, orbit in zip(lower, orbits)
                          if not omit or orbit[0] % 6 != 5]
        ff, qq, ww, history = cap_batch(f, q, w, active)
        curves, _ = upper_step_curves(ff, qq, history, names, A)
        for x, (a, b) in curves.items():
            assert reduce(ww[a], ww[b]) == increments[3*x+1]


if __name__ == '__main__':
    rng = Random(20261217)
    for n, width in ((6,2), (15,3), (20,5), (27,9)):
        first = [x-x%width+(x+1)%width for x in range(n)]
        for _ in range(4):
            order = rng.sample(range(n), n)
            second = [0]*n
            for x, y in zip(order, order[1:]+order[:1]):
                second[x] = y
            check(first, second)
    print('Checked both private octagons and the exact free word on every numerical step.')
