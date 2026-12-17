"""Check the height-band first-return and the private three-cycle group."""

from collections import defaultdict
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_adaptive_ribbon_cap_voltages import sew
from verify_fission_table_with_a_square_root import TABLE, right_word
from verify_hidden_full_root_height_clock import build
from verify_mixed_returns_on_the_crossed_height_banks import skip_zero
from verify_primitive_fills_of_the_full_height_root import Components
from verify_reversing_cycle_registrations import cycles, inverse


def entries():
    table = {}
    for square, row in enumerate(TABLE):
        for slot, entry in enumerate((None, *row)):
            if (square, slot) == (14, 2):
                entry = (13, "K")
            label, phase = entry if isinstance(entry, tuple) else (entry, "")
            table[square, slot] = label, "" if phase == "B" else phase
    return table


def trace_height_returns():
    table = entries()
    occurrences = defaultdict(list)
    for (square, slot), (label, _) in table.items():
        if label is not None:
            occurrences[label].append((slot, square))
    for part in occurrences.values():
        part.sort()

    def first_return(side):
        square, slot = 2, 1
        address = []
        for step in range(1, 121):
            if side:
                slot ^= 3
            label, phase = table[square, slot]
            if label is not None:
                part = occurrences[label]
                place = part.index((slot, square))
                slot, square = part[(place + (1 if side else -1)) % len(part)]
                for letter in phase + table[square, slot][1].lower():
                    if address and address[-1] == letter.swapcase():
                        address.pop()
                    else:
                        address.append(letter)
            if not side:
                slot ^= 1
            if (square, slot) == (2, 1):
                return side, "".join(address), step
            if table[square, slot][0] in (None, 3, 7):
                side = 1-side
        raise AssertionError("Height ribbon first return did not close")

    assert first_return(0) == (1, "AKDDka", 42)
    assert first_return(1) == (0, "Ad", 15)


def triple_phases(sigma):
    k = len(sigma)
    assert k % 2 and sorted(sigma) == list(range(k))
    n = 9*k
    pi = list(range(3*k))
    for i, j in enumerate(sigma):
        a, q, r = 3*i, 3*i+1, 3*j+2
        pi[a], pi[q], pi[r] = q, r, a
    clock = tuple((i+1) % n for i in range(n))
    local = tuple(3*(i//3)+(i%3+1) % 3 for i in range(n))
    transport = tuple(3*pi[i//3]+(i%3-1) % 3 for i in range(n))
    square = right_word(transport, clock)
    root = list(range(n))
    for orbit in cycles(square):
        assert len(orbit) % 2
        shift = (len(orbit)+1)//2
        for i, x in enumerate(orbit):
            root[x] = orbit[(i+shift) % len(orbit)]
    root = tuple(root)
    assert right_word(root, root) == square
    phases = {"A": right_word(root, inverse(transport), inverse(local)),
              "B": tuple(range(n)), "D": root, "K": local}
    return tuple(pi), phases


def native_words(sigma, phases):
    k = len(sigma)
    n = 9*k

    def invert(word):
        return tuple(t if abs(t) > k else -t for t in reversed(word))

    def reduce_words(*pieces):
        out = []
        for piece in pieces:
            for value in piece:
                t = abs(value) if abs(value) > k else value
                if out and (out[-1] == -t or (out[-1] == t and abs(t) > k)):
                    out.pop()
                else:
                    out.append(t)
        return tuple(out)

    height, state = {}, {}
    for i, j in enumerate(sigma):
        a, q, r = 3*i, 3*i+1, 3*j+2
        x = (i+1,)
        for phase in range(3):
            for block, value in ((a, ()), (q, x), (r, invert(x))):
                height[3*block+phase] = value
            if phase:
                y = (phase*k+i+1,)
                state[3*a+phase] = reduce_words(y, x)
                state[3*q+phase] = reduce_words(invert(x), y)
                state[3*r+phase] = y

    outer = next(c for c in cycles(right_word(phases["D"], phases["D"])) if 0 in c)
    length = len(outer)
    assert length == 3*k
    prefix = [()]
    for i in range(1, length+1):
        prefix.append(reduce_words(prefix[-1], height[outer[i % length]]))
    assert not prefix[-1]
    for i, site in enumerate(outer):
        state[site] = reduce_words(invert(prefix[i]), (3*k+1,),
                                   prefix[(i+(length-1)//2) % length])
    for i, j in enumerate(phases["D"]):
        assert invert(state[i]) == reduce_words(height[j], state[j])

    table = entries()
    words = []
    for square in range(len(TABLE)):
        for i in range(n):
            for slot in range(4):
                kind, phase = table[square, slot]
                if kind is None:
                    words.append(())
                    continue
                j = phases[phase][i] if phase else i
                h, z, t = height[j], state[j], height[phases["A"][j]]
                values = (h, z, reduce_words(t, invert(z)), (), t, z,
                          reduce_words(h, z), (), z, invert(z), t, invert(t), z, h)
                words.append(values[kind])
    return tuple(words), invert, reduce_words


def frontier(sigma):
    pi, phases = triple_phases(sigma)
    n = len(phases["D"])
    half = 60*n
    ordinary, invert, reduce_words = native_words(sigma, phases)
    cut_cycle, _ = build(phases)
    table = entries()
    keep = [table[d//(4*n), d%4][0] not in (None, 3, 7) for d in range(half)]
    successor = skip_zero(cut_cycle, keep)
    darts = sorted(successor)
    number = {t: i for i, t in enumerate(darts)}
    rotation = tuple(number[successor[t]] for t in darts)
    partner = tuple(number[(t+half) % (2*half)] for t in darts)
    words = tuple(invert(ordinary[t]) if t < half else ordinary[t-half] for t in darts)
    phase_address = inverse(phases["A"])

    def height_dart(x):
        return number[half+4*(2*n+phase_address[x])+1]

    caps = []
    for i in range(len(sigma)):
        for phase in range(2):
            x = 9*i+phase
            circuit = []
            for _ in range(3):
                circuit.append(height_dart(x))
                x = 3*pi[x//3]+x%3
            caps.append(tuple(circuit))
        caps.append((height_dart(9*i+2),))
    signs = tuple(1 if t < u else -1 for t, u in enumerate(partner))
    cut_normal_ribbon(rotation, partner, signs, caps)
    assert all(not reduce_words(*(words[d] for d in curve)) for curve in caps)
    return rotation, partner, words, caps, invert, reduce_words


def opened_frontier(sigma):
    rotation, partner, words, caps, _, reduce_words = frontier(sigma)
    names = list(range(len(rotation)))
    for cap in caps:
        index = {name: t for t, name in enumerate(names) if name is not None}
        path = tuple(index[t] for t in cap)
        rotation, partner, words, sources = sew(rotation, partner, words, path)
        words = tuple(reduce_words(w) for w in words)
        names = [names[t] for t in sources] + [None]*(len(rotation)-len(sources))

    disks = list(cycles(rotation))
    owner = {t: i for i, disk in enumerate(disks) for t in disk}
    forest = Components(len(disks))
    remove = set()
    for t, v in enumerate(partner):
        if t < v and not words[t] and forest.unite(owner[t], owner[v]):
            remove.update((t, v))
    darts = [t for t in range(len(rotation)) if t not in remove]
    index = {t: i for i, t in enumerate(darts)}

    def successor(t):
        u = rotation[t]
        while u in remove:
            u = rotation[partner[u]]
        return index[u]

    return (tuple(successor(t) for t in darts), tuple(index[partner[t]] for t in darts),
            tuple(words[t] for t in darts), reduce_words)


def verify_seven_example():
    sigma = (1, 4, 5, 6, 0, 2, 3)
    rotation, partner, words, reduce_words = opened_frontier(sigma)
    last_caps = [(213, 1285), (2487, 2699), (1163, 1482), (3137, 3214),
                 (3106, 3119), (140, 2722), (1025, 3006)]
    signs = tuple(1 if t < v else -1 for t, v in enumerate(partner))
    cut_normal_ribbon(rotation, partner, signs, last_caps)
    for i, curve in enumerate(last_caps):
        word = reduce_words(*(words[t] for t in curve))
        while len(word) > 1 and not reduce_words((word[0], word[-1])):
            word = word[1:-1]
        assert word in ((i+1,), (-i-1,)), (i, word)
    print("Seven disjoint two-band returns normally kill the seven free letters.")


if __name__ == "__main__":
    trace_height_returns()
    for k in (1, 3, 5, 7, 11):
        for seed in range(4):
            frontier(tuple(Random(seed).sample(range(k), k)))
    verify_seven_example()
