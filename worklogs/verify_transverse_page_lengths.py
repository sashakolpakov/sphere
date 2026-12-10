#!/usr/bin/env python3
"""Check both selected page genera against the physical, unrelabeled rotations."""

from collections import Counter
from math import factorial

from verify_paired_four_cycle_banks import (
    compose, cycles, full_cycles, inverse, lifted_e, lifted_x, ribbon_data, stationary,
)


def matching(cycle):
    """Tag i has phase zero and n+i has phase one."""
    n = len(cycle)
    return tuple(n + i for i in inverse(cycle)) + cycle


def restricted(rotation, slots):
    positions = {slot: i for i, slot in enumerate(slots)}
    out = []
    for slot in slots:
        successor = rotation[slot]
        while successor not in positions:
            successor = rotation[successor]
        out.append(positions[successor])
    return tuple(out)


def genus(a, b, slots, expected_vertices):
    components = ribbon_data(restricted(a, slots), restricted(b, slots))
    assert len(components) == 1
    component, = components
    assert component["vertices"] == expected_vertices
    return component["genus"]


def verify(n):
    k = 2 * n
    gamma = tuple((i + 1) % n for i in range(n))
    alpha_rotation = stationary(matching(gamma))
    phase_flip = lifted_e(tuple(range(n, k)) + tuple(range(n)))
    incoming = tuple(range(k + n))
    incoming_selected = tuple(slot for slot in incoming if slot != n)
    counts = Counter()
    for delta in full_cycles(n):
        b = stationary(matching(delta))
        incoming_b = compose(phase_flip, compose(b, phase_flip))
        expected = (n - len(cycles(compose(inverse(gamma), delta)))) // 2
        assert genus(alpha_rotation, incoming_b, incoming, 2 * n) == expected
        assert genus(alpha_rotation, incoming_b, incoming_selected, 2 * n) == expected
        for tau in full_cycles(n):
            s = tau.index(0)
            y = tuple(tau[i % n] + n * ((i // n) ^ (i % n == s)) for i in range(k))
            on_x, on_e = lifted_x(y), lifted_e(y)
            a_top = compose(inverse(on_x), compose(alpha_rotation, on_x))
            b_top = compose(on_e, compose(incoming_b, inverse(on_e)))
            outgoing = tuple(range(k)) + tuple(k + y[i] for i in range(n))
            c = compose(inverse(tau), compose(gamma, tau))
            faces = cycles(compose(inverse(c), delta))
            same_face = any(s in face and c.index(s) in face for face in faces)
            correction = int(not same_face)
            expected_top = (n - len(faces)) // 2 + correction
            assert genus(a_top, b_top, outgoing, 2 * n) == expected_top
            assert genus(a_top, b_top, outgoing[1:], 2 * n) == expected_top
            counts[correction] += 1
    assert sum(counts.values()) == factorial(n - 1) ** 2
    return sum(counts.values()), counts[1]


if __name__ == "__main__":
    for size in range(2, 7):
        checked, shifted = verify(size)
        print(f"n={size}: {checked} pairs, {shifted} genus-one phase corrections")
