"""Trace the crossing cliques in the overlapping four-state construction."""

from itertools import combinations

from verify_folded_four_state_transporters import verify
from verify_full_cycle_coset_matchings import chord_words, noncrossing, peels, shifted_path


def verify_clique(k):
    slots = ["z"] + [("r", i) for i in reversed(range(k))]
    slots += [(name, i) for i in range(k) for name in "dfwe"]
    slots += [("y", i) for i in range(k)]
    position = {slot: j for j, slot in enumerate(slots)}
    p = len(slots)
    pairs = [
        tuple(sorted((position[left, i], position[right, i])))
        for left, right in (("d", "e"), ("r", "f"), ("w", "y"))
        for i in range(k)
    ]
    assert all(not noncrossing([x, y]) for x, y in combinations(pairs[2*k:], 2))
    assert noncrossing(pairs[:k]) and noncrossing(pairs[k:2*k])
    states = []
    words = []
    for names in ([], list(range(k)), list(range(k, 2*k)), list(range(3*k))):
        selected = [pairs[i] for i in names]
        state = list(range(p))
        for x, y in selected:
            state[x], state[y] = y, x
        states.append(state)
        for word in chord_words(p, selected):
            words.append([(1 if x > 0 else -1) * (names[abs(x) - 1] + 1) for x in word])
    assert shifted_path(states[-1]) and peels(words, 3*k)
    assert verify(states[-1], list(range(1, p)) + [0], states)


if __name__ == "__main__":
    for size in (1, 2, 4, 9, 19):
        verify_clique(size)
    print("Alternating paths, complete chord eliminations and four native states checked through clique size 19.")
