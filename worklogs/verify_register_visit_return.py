"""Test both complementary block factorizations and their signed group reductions."""

from itertools import permutations
from random import Random

from verify_adaptive_cycle_certificates import check_trivial_presentation, compose, inverse, length
from verify_clock_cycle_substitution import cycles, transitive
from verify_one_cheap_chord_order import toggle


def circle(word, size):
    row = list(range(size))
    for i, j in zip(word, word[1:] + word[:1]):
        row[i] = j
    return row


def move(current, packet, insertion, before):
    # Remove the packet, then install it in the given rotation just before the
    # specified site of the complement.
    predecessor = inverse(current)
    cut = (predecessor[packet[0]], packet[-1])
    split = toggle(current, [cut])
    assert any(set(c) == set(packet) for c in cycles(split))
    joined = toggle(split, [(inverse(split)[before], inverse(split)[insertion[0]])])
    assert all(joined[x] == y for x, y in zip(insertion, insertion[1:]))
    return split, joined


def decode_visits(start, origin, ternaries):
    """Use only the oriented starting circle, its marked origin and unsigned row set."""
    d = (len(start)-1)//4
    head = start.index(origin)
    slots = start[head+1:] + start[:head]
    time_of = {slots[2*i]: d-1-i for i in range(d)}
    address_of = {slots[2*d+2*i+1]: i for i in range(d)}
    visits = [None]*d
    for word in ternaries:
        (time,) = [time_of[x] for x in word if x in time_of]
        (addr,) = [address_of[x] for x in word if x in address_of]
        assert visits[time] is None
        visits[time] = addr
    assert sorted(visits) == list(range(d))
    return tuple(visits)


def check_decoder(start, origin, ternaries, order):
    sample = Random(sum((i+1)*(x+1)**2 for i,x in enumerate(order)))
    names = list(range(len(start)))
    sample.shuffle(names)
    def rename(word):
        shift = sample.randrange(len(word))
        return [names[x] for x in word[shift:]+word[:shift]]
    marked_rows = [rename(row) for row in ternaries]
    sample.shuffle(marked_rows)
    return decode_visits(rename(start), names[origin], marked_rows) == order


def check(d, order):
    marker = 4*d
    size = marker+1
    address = [[2*i, 2*i+1] for i in range(d)]
    packet = [[2*d+2*i, 2*d+2*i+1] for i in range(d)]
    time = [x for pair in reversed(packet) for x in pair]
    rotor = [x for pair in address for x in pair]
    ledger = [marker]
    initial = circle(time+rotor+ledger, size)
    forward, returning = [initial], []
    selected = [time+rotor+ledger]
    for t, j in enumerate(order):
        u, r = address[j]
        w, z = packet[t]
        assert time[-2:] == [w, z]
        split_at = rotor.index(r)
        prefix, suffix = rotor[:split_at], rotor[split_at:]
        assert prefix[-1] == u
        rotated = suffix + prefix
        rem = rotated[1:-1]
        assert len(rem) >= 1
        mid, rotated_row = move(forward[-1], rotor, rotated, ledger[0])
        new_mid, end = move(rotated_row, [w,z,r], [z,r,w], u)
        forward.extend([mid, rotated_row, new_mid, end])
        alternate = toggle(end, [(inverse(rotated_row)[w], r)])
        alternate_word = rem + [z,r]
        selected.extend([rotor, [w,z,r], alternate_word, prefix])
        assert all(alternate[i] == h for i,h in zip(alternate_word,alternate_word[1:]+alternate_word[:1]))
        alt_first, undo = move(rotated_row, prefix, prefix, suffix[0])
        assert undo == forward[-5]
        returning.append([alternate,rotated_row,alt_first,undo])
        time = time[:-2]
        rotor = rem+[z]
        ledger = [r,w,u]+ledger
        assert end == circle(time+rotor+ledger,size)
    schedule = forward + [row for four in reversed(returning) for row in four]
    assert schedule[-1] == initial
    switches = [compose(inverse(a),b) for a,b in zip(schedule,schedule[1:])]
    assert len(switches) == 2*(size-1)
    assert all(length(s) == 1 for s in switches)
    assert transitive(switches)
    assert check_decoder(selected[0], marker, selected[2::4], order)
    if d <= 5:
        check_trivial_presentation(size, selected)


if __name__ == "__main__":
    for d in range(2,8):
        checked = 0
        for visit in permutations(range(d-1)):
            check(d, visit+(d-1,))
            checked += 1
        print(d, checked)
