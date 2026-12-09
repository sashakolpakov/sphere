"""Check the deletion words used in the zero-framed link construction."""

from itertools import combinations, permutations


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def commutator(first, second):
    return first + second + inverse(first) + inverse(second)


def is_nontrivial_after_deletion(word, retained):
    reduced = []
    for letter in word:
        if abs(letter) in retained:
            if reduced and reduced[-1] == -letter:
                reduced.pop()
            else:
                reduced.append(letter)
    return bool(reduced)


def check_size(n, k):
    data = tuple(range(1, n + 1))
    auxiliary = tuple(range(n + 1, n + k - 2))
    required = frozenset(auxiliary)
    all_stations = data + auxiliary
    retained_sets = [
        frozenset(subset)
        for count in range(min(k - 1, len(all_stations)) + 1)
        for subset in combinations(all_stations, count)
    ]
    checked = 0
    for order in permutations(data):
        word = order + inverse(data)
        for station in auxiliary:
            word = commutator(word, (station,))
        positions = {station: index for index, station in enumerate(order)}
        for retained in retained_sets:
            pair = sorted(retained.intersection(data))
            expected = (
                required.issubset(retained)
                and len(pair) == 2
                and positions[pair[0]] > positions[pair[1]]
            )
            observed = is_nontrivial_after_deletion(word, retained)
            if observed != expected:
                raise AssertionError((n, k, order, retained, expected, observed))
            checked += 1
    return checked


if __name__ == "__main__":
    for k in (3, 4, 5):
        checked = sum(check_size(n, k) for n in range(2, 7))
        print(f"First nontrivial sublink size {k}: {checked:,} deletion tests passed.")
