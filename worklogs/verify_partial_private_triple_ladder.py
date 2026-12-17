"""Check the private exterior ladder and seven unit pairs at their raw slots."""

from itertools import permutations

from verify_private_triple_height_ribbon import (
    Components, cycles, entries, frontier, native_words, sew, triple_phases,
)


def check_rungs(sigma):
    k = len(sigma)
    _, phases = triple_phases(sigma)
    clock = phases["D"]
    orbit = [0]
    for _ in range(3 * k - 1):
        orbit.append(clock[clock[orbit[-1]]])
    assert len(set(orbit)) == 3 * k and clock[clock[orbit[-1]]] == 0
    words, invert, reduced = native_words(sigma, phases)
    # Square 1 slot 2 is raw state 1. Square 0 slot 2 is raw height 0.
    degree = len(clock)
    heights = [words[4 * i + 2] for i in orbit]
    states = [words[4 * (degree + i) + 2] for i in orbit]
    count = len(orbit)
    shift = (count + 1) // 2
    prefix = [()]
    for step in range(1, count + 1):
        prefix.append(reduced(prefix[-1], heights[step % count]))
    assert prefix[-1] == ()
    assert all(x == () or (len(x) == 1 and -k <= x[0] < 0) for x in prefix)
    t = (3 * k + 1,)
    for s in range(count):
        a, b, next_s = (s + shift - 1) % count, (s + shift) % count, (s + 1) % count
        assert clock[orbit[s]] == orbit[b]
        assert states[s] == reduced(invert(prefix[s]), t, prefix[a])
        assert reduced(prefix[s], states[s]) == reduced(t, prefix[a])
        assert reduced(prefix[a], heights[b]) == prefix[b]
        assert reduced(t, prefix[b], states[b]) == prefix[s]
        assert reduced(heights[next_s], states[next_s]) == reduced(states[s], heights[b])


def check_seven_addresses():
    sigma = (1, 4, 5, 6, 0, 2, 3)
    k = len(sigma)
    _, phases = triple_phases(sigma)
    n = len(phases["D"])
    half = 60 * n
    table = entries()
    rotation, partner, words, caps, invert, reduced = frontier(sigma)
    kept = [d for d in range(2 * half)
            if table[(d % half) // (4*n), d % 4][0] not in (None, 3, 7)]
    names = list(range(len(rotation)))
    physical = kept.copy()
    for cap in caps:
        index = {name: t for t, name in enumerate(names) if name is not None}
        path = tuple(index[t] for t in cap)
        rotation, partner, words, sources = sew(rotation, partner, words, path)
        words = tuple(reduced(w) for w in words)
        extra = [None] * (len(rotation) - len(sources))
        names = [names[t] for t in sources] + extra
        physical = [physical[t] for t in sources] + extra
    disks = tuple(cycles(rotation))
    owner = {d: i for i, disk in enumerate(disks) for d in disk}
    forest = Components(len(disks))
    remove = set()
    for i, j in enumerate(partner):
        if i < j and not words[i] and forest.unite(owner[i], owner[j]):
            remove.update((i, j))
    remain = [i for i in range(len(rotation)) if i not in remove]
    witness = [(213, 1285), (2487, 2699), (1163, 1482), (3137, 3214),
               (3106, 3119), (140, 2722), (1025, 3006)]
    involution = (3*k + 1,)
    for j, (a, b) in enumerate(witness, start=1):
        first, second = remain[a], remain[b]
        open_words = (words[first], invert(words[second]))
        assert any(
            {left, right} == {involution, (sign*j, *involution)}
            for left, right in (open_words, tuple(invert(u) for u in open_words))
            for sign in (1, -1)
        ), (j, open_words)
        for port in (first, second):
            old = physical[port]
            assert old is not None
            d = old % half
            kind, shift = table[d // (4*n), d % 4]
            site = (d // 4) % n
            if shift:
                site = phases[shift][site]
            assert kind in (1, 2, 5, 6, 8, 9, 12) and site % 3 == 0


if __name__ == "__main__":
    for k in (1, 3, 5):
        for sigma in permutations(range(k)):
            check_rungs(sigma)
    check_seven_addresses()
    print("Checked 127 exterior ladders and all fourteen raw sites of the seven-cap certificate.")
