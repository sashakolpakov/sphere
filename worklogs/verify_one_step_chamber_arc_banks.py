"""Read the shifted-sector words and test their free-basis elimination order."""

from collections import deque
from itertools import pairwise, permutations


def cyclic_successor(order):
    result = [None] * len(order)
    for a, b in pairwise((*order, order[0])):
        result[a] = b
    return result


def shifted_pairing(tau, mu):
    result = [None] * len(mu)
    for a, b in enumerate(mu):
        result[tau[a]] = tau[b]
    return result


def words(tau, mu, selected):
    # Use actual oriented sides as flags. At u the departing side is before
    # the cuff station, and the arriving side is after the same station.
    lam = shifted_pairing(tau, mu)
    chords = [(a, b) for a, b in enumerate(mu) if a < b]
    letter = {}
    for j, (a, b) in enumerate(chords, start=1):
        letter[tau[a]] = j
        letter[tau[b]] = -j

    def crossing(u, start, finish):
        assert start in (u, lam[u]) and finish in (u, lam[u])
        if start == finish:
            return []
        return [letter[u] if start == u else -letter[u]]

    rows = []
    for a, b in chords:
        left = crossing(a, selected[a], lam[a])
        middle = crossing(tau[b], tau[a], tau[b])
        right = crossing(b, lam[b], selected[b])
        rows.append(left + middle + right)
    return rows


def check(tau, mu):
    lam = shifted_pairing(tau, mu)
    chords = [(a, b) for a, b in enumerate(mu) if a < b]
    owner = {u: j for j, chord in enumerate(chords) for u in chord}
    incoming = [[] for _ in chords]
    for child, chord in enumerate(chords):
        for u in chord:
            incoming[owner[tau[u]]].append((child, tau[u]))
    root = len(chords) - 1
    todo = deque([root])
    visited = {root}
    parent_first = []
    selected = lam.copy()  # Initially use the after-bank at every station.
    while todo:
        parent = todo.popleft()
        parent_first.append(parent)
        for child, tip in incoming[parent]:
            if child not in visited:
                visited.add(child)
                todo.append(child)
                selected[tip] = tip
    assert len(visited) == len(chords)
    for j, (a, b) in enumerate(chords):
        same = selected[tau[a]] == selected[tau[b]]
        assert same == (j != root)
    rows = words(tau, mu, selected)
    known = set()
    for j in reversed(parent_first):
        unsigned = [abs(letter) - 1 for letter in rows[j]]
        assert unsigned.count(j) == 1
        assert set(unsigned) - {j} <= known
        known.add(j)


def binary_rank(rows):
    pivots = {}
    for row in rows:
        bits = 0
        for letter in row:
            bits ^= 1 << (abs(letter) - 1)
        while bits:
            high = bits.bit_length() - 1
            if high not in pivots:
                pivots[high] = bits
                break
            bits ^= pivots[high]
    return len(pivots)


def blocked_involution():
    t = 8
    g = [i ^ 1 for i in range(t)]
    # x_i=i and y_i=t+i; tau preserves both sets, with g on X and gc on Y.
    tau = g + [t + g[(i + 1) % t] for i in range(t)]
    mu = [t + (i - 1) % t for i in range(t)] + [(i + 1) % t for i in range(t)]
    lam = shifted_pairing(tau, mu)
    assert lam == list(range(t, 2 * t)) + list(range(t))
    face = [tau[lam[u]] for u in range(2 * t)]
    slot = 0
    for i in range(t):
        assert slot == i
        slot = face[face[slot]]
    assert slot == 0
    selected = [i % t for i in range(2 * t)]
    assert binary_rank(words(tau, mu, selected)) == t // 2
    selected[0] = lam[0]
    assert binary_rank(words(tau, mu, selected)) == t // 2 + 1
    check(tau, mu)


def main():
    count = 0
    for k in (2, 4, 6, 8):
        mu = [i ^ 1 for i in range(k)]
        for tail in permutations(range(1, k)):
            face = cyclic_successor((0, *tail))
            tau = [face[mu[u]] for u in range(k)]
            check(tau, mu)
            count += 1
    blocked_involution()
    print(f"{count} one-face rotations passed; fixed two-point-cuff ranks 4 and 5 of 8")


if __name__ == "__main__":
    main()
