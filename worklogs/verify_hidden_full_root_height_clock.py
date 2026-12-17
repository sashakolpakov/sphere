"""Trace the shifted height flag, the full-root placement and its exact group."""

from itertools import permutations
from math import factorial

from verify_fission_table_with_a_square_root import TABLE, right_word
from verify_removed_exceptional_cycle import constellations, orbit_sets
from verify_ternary_square_triangle_test import compose, cycle, inverse, presentation


def full(p):
    return len(orbit_sets([p])) == 1


def stock(pi):
    b = len(pi)
    n = 2*b + 1
    identity = tuple(range(n))
    k = list(identity)
    for j in range(b):
        cycle(k, [2*j, 2*j + 1])
    clock = tuple((i+1) % n for i in identity)
    v = tuple(2*pi[i//2] + i % 2 if i < 2*b else i for i in identity)
    x = right_word(v, clock)
    if not full(x):
        return None
    d = identity
    for _ in range(b+1):
        d = right_word(d, x)
    e = right_word(inverse(v), k)
    a = right_word(d, e)
    assert right_word(d, d) == x and right_word(e, k, x) == clock
    return {"A": a, "B": identity, "D": d, "K": tuple(k)}


def build(phases, broken=()):
    n = len(phases["K"])
    occurrences = [[] for _ in range(14*n)]
    c = list(range(60*n))
    rows = []
    for s, body in enumerate(TABLE):
        for i in range(n):
            slots = [None]*4
            for slot, entry in enumerate(body, 1):
                if (s, slot) == (14, 2) and i not in broken:
                    entry = (13, "K")
                if entry is None:
                    continue
                label, sheet = entry, i
                if isinstance(entry, tuple):
                    label, letter = entry
                    sheet = phases[letter][i]
                address = n*label + sheet
                occurrences[address].append((slot, 4*(s*n+i) + slot))
                slots[slot] = address
            rows.append([(slots[t], 1 if t == 2 else -1)
                         for t in (2, 3, 1) if slots[t] is not None])
    for occ in occurrences:
        cycle(c, [i for _, i in sorted(occ)])
    return tuple(c), rows


def check(pi):
    phases = stock(pi)
    if phases is None:
        return False
    c, rows = build(phases)
    ports = tuple(i for i in range(len(c)) if c[i] == i)
    u, v = [constellations(c, tuple(i ^ t for i in range(len(c))), ports)
            for t in (1, 3)]
    assert u is not None and v is not None
    faces = compose(inverse(u), v)
    n = 2*len(pi) + 1
    defects = len(orbit_sets([u])) + len(orbit_sets([v])) + len(orbit_sets([faces]))
    assert len(orbit_sets([u, v])) == n+1 and defects == len(ports) + 2*(n+1)
    group = presentation(14*n, rows)
    group.simplify()
    assert (group.countGenerators(), group.countRelations()) == (len(pi)+1, 0)
    _, pinned_rows = build(phases, set(range(0, n, 2)))
    pinned = presentation(14*n, pinned_rows)
    pinned.simplify()
    assert pinned.countGenerators() == pinned.countRelations() == 1
    assert abs(pinned.relation(0).term(0).exponent) == 2
    return True


if __name__ == "__main__":
    for b in (1, 3, 5, 7):
        counted = 0
        for pi in permutations(range(b)):
            if not full(pi):
                continue
            phases = stock(pi)
            if phases is not None:
                if b <= 5 or counted == 0:
                    assert check(pi)
                counted += 1
        assert counted == 2*factorial(b-1)//(b+1)
        print(f"{b} pairs gave {counted} full successful clocks before height pinning.")
