"""Read two independent chord systems on the signed polygon of a one-face map."""

import argparse
from collections import defaultdict


def side_pairing(polygon):
    positions = {letter: pos for pos, letter in enumerate(polygon)}
    if 0 in positions or len(positions) != len(polygon):
        raise ValueError("each oriented side must be distinct and nonzero")
    if any(-letter not in positions for letter in polygon):
        raise ValueError("a physical side is missing its oppositely oriented copy")
    return [positions[-letter] for letter in polygon]


def vertex_relations(polygon):
    opposite = side_pairing(polygon)
    words = []
    seen = set()
    for start in range(len(polygon)):
        if start in seen:
            continue
        word = []
        pos = start
        while pos not in seen:
            seen.add(pos)
            word.append(polygon[pos])
            pos = (opposite[pos] + 1) % len(polygon)
        words.append(word)
    return words


def strand_relations(polygon, multiplicities, chords):
    """Number terminal copies in polygon boundary order, reversing lanes on a minus side."""
    side_pairing(polygon)
    letters = []
    physical = defaultdict(list)
    for letter in polygon:
        count = multiplicities.get(abs(letter), 0)
        if count < 0:
            raise ValueError("negative terminal count")
        lanes = range(count) if letter > 0 else reversed(range(count))
        for lane in lanes:
            physical[abs(letter), lane].append(len(letters))
            letters.append(letter)

    opposite = [-1] * len(letters)
    for first, second in physical.values():
        opposite[first], opposite[second] = second, first
    arcs = [-1] * len(letters)
    for first, second in chords:
        if not (0 <= first < len(arcs) and 0 <= second < len(arcs)):
            raise ValueError("chord endpoint outside the polygon")
        if first == second or arcs[first] >= 0 or arcs[second] >= 0:
            raise ValueError("each chord must have two unused ends")
        arcs[first], arcs[second] = second, first
    stack = []
    for pos, mate in enumerate(arcs):
        if mate < 0:
            raise ValueError("unused terminal")
        if pos < mate:
            stack.append(mate)
        elif not stack or stack.pop() != pos:
            raise ValueError("chords of one system interlace")

    seen = set()
    words = []
    for start in range(len(letters)):
        if start in seen:
            continue
        word = []
        pos = start
        while pos not in seen:
            seen.add(pos)
            seen.add(opposite[pos])
            word.append(letters[pos])
            pos = arcs[opposite[pos]]
        if pos != start:
            raise AssertionError("strand failed to close at its first terminal")
        words.append(word)
    return words


def reduced(word, killed):
    stack = []
    for letter in word:
        if abs(letter) in killed:
            continue
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    left, right = 0, len(stack)
    while right - left >= 2 and stack[left] == -stack[right - 1]:
        left += 1
        right -= 1
    return stack[left:right]


def killed_by_single_letters(words):
    killed = set()
    while True:
        survivors = (reduced(word, killed) for word in words)
        additions = {abs(word[0]) for word in survivors if len(word) == 1}
        if not additions:
            return killed
        killed.update(additions)


def nested_fixture(genus):
    # Positive odd labels name red bands, positive even labels name green bands.
    red = [2 * index + 1 for index in range(genus)]
    green = [name + 1 for name in red]
    polygon = [-name for name in reversed(green)]
    for first, second in zip(red, green):
        polygon.extend((-first, second))
    polygon.extend(reversed(red))
    words = vertex_relations(polygon)
    assert len(words) == 1

    for family in (red, green):
        names = set(family)
        subpolygon = [letter for letter in polygon if abs(letter) in names]
        positions = {letter: pos for pos, letter in enumerate(subpolygon)}
        chords = [(positions[name], positions[-name]) for name in family]
        meridians = strand_relations(polygon, dict.fromkeys(family, 1), chords)
        assert len(meridians) == genus and all(len(word) == 1 for word in meridians)
        words.extend(meridians)
    assert killed_by_single_letters(words) == set(red + green)

    position = {letter: pos for pos, letter in enumerate(polygon)}
    crossing_count = 0
    for i, first in enumerate(red):
        lo, hi = sorted((position[first], position[-first]))
        for j, second in enumerate(green):
            crosses = (lo < position[second] < hi) != (lo < position[-second] < hi)
            assert crosses == (i <= j)
            crossing_count += crosses
    return crossing_count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-genus", type=int, default=32)
    args = parser.parse_args()
    if args.max_genus < 1:
        parser.error("--max-genus must be positive")
    # Two disjoint parallel meridians on the square torus test the side reversal.
    assert strand_relations((1, 2, -1, -2), {1: 2}, [(0, 3), (1, 2)]) == [[1], [1]]
    for genus in range(1, args.max_genus + 1):
        crossings = nested_fixture(genus)
        assert crossings == genus * (genus + 1) // 2
    print(
        f"All genera 1 through {args.max_genus} certified; at the last genus "
        f"{2 * args.max_genus} terminals force {crossings} mutual intersections."
    )
