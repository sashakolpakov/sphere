"""Check both donor rotations, the selected facial walks, and the cycle pins."""

from functools import lru_cache
from itertools import product


@lru_cache(None)
def noncrossing(start, stop):
    if start == stop:
        return ((),)
    return tuple(
        ((start, mate),) + inside + outside
        for mate in range(start + 1, stop, 2)
        for inside in noncrossing(start + 1, mate)
        for outside in noncrossing(mate + 1, stop)
    )


def assignments(size, source_parity):
    for matching in noncrossing(0, 2 * size):
        result = [None] * size
        for left, right in matching:
            if left % 2 == source_parity:
                result[left // 2] = right // 2
            else:
                result[right // 2] = left // 2
        yield result


def cycles(successor):
    seen = set()
    for start in successor:
        if start in seen:
            continue
        cycle = []
        current = start
        while current not in seen:
            seen.add(current)
            cycle.append(current)
            current = successor[current]
        assert current == start
        yield cycle


def check(red, blue):
    size = len(red)
    step = dict(zip(red, blue))
    pred = {v: u for u, v in step.items()}
    red_inv = {v: u for u, v in enumerate(red)}
    pins = sorted(min(cycle) for cycle in cycles(step))
    pin_occ = {t: 6 * size + 2 * i for i, t in enumerate(pins)}
    stars = [[] for _ in range(size + 1)]
    words = []
    for slot in range(size):
        subject, following, conj = slot + 1, step[slot] + 1, red_inv[slot] + 1
        words.append([following, -conj, 0, -subject, conj, 0])
        stars[0].append(6 * slot + 2)
        if slot in pin_occ:
            stars[0].append(pin_occ[slot] + 1)
        stars[0].append(6 * pred[slot] + 5)
        star = stars[subject]
        star.append(6 * pred[slot])
        if slot in pin_occ:
            star.append(pin_occ[slot])
        star.extend([6 * slot + 3, 6 * red[slot] + 4, 6 * red[slot] + 1])
    words.extend([[slot + 1, 0] for slot in pins])
    assert sorted(o for star in stars for o in star) == list(range(sum(map(len, words))))

    # Darts 2*i, 2*i+1 follow and reverse the side leaving occurrence i.
    first = 0
    incoming = {}
    side_colour = {}
    prescribed = []
    site = {}
    for word in words:
        boundary = []
        for i, letter in enumerate(word):
            occ = first + i
            site[occ] = abs(letter)
            side_colour[occ] = 1 - i % 2
            incoming[occ] = 2 * (first + (i - 1) % len(word)) + 1
            boundary.append(2 * occ)
        prescribed.append(boundary)
        first += len(word)
    for v, star in enumerate(stars):
        assert all(site[o] == v for o in star)
    paired = [[d for o in star for d in (incoming[o], 2 * o)] for star in stars]
    for colour in (0, 1, None):
        turn = {}
        for star in paired:
            filtered = [d for d in star if colour is None or side_colour[d // 2] == colour]
            turn.update(zip(filtered, filtered[1:] + filtered[:1]))
        face = {d: turn[d ^ 1] for d in turn}
        if colour is None:
            for boundary in prescribed:
                assert all(face[d] == e for d, e in zip(boundary, boundary[1:] + boundary[:1]))
        else:
            assert len(stars) - len(face) // 2 + len(list(cycles(face))) == 2
    return len(pins)


if __name__ == "__main__":
    for size in range(1, 7):
        cases = single = 0
        for red, blue in product(assignments(size, 1), assignments(size, 0)):
            single += check(red, blue) == 1
            cases += 1
        print(f"{size} slots: {cases} verified pairs, {single} with one pin")
