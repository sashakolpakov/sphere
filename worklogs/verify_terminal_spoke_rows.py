"""Track both physical banks at each released depth of the rightmost-first star."""

from collections import Counter
from itertools import permutations
from random import Random


def check(order):
    n = len(order)
    rank = {label: i for i, label in enumerate(order)}
    slots = [("red", i) for i in range(n)] + [("green", i) for i in order]
    totals = Counter()
    live = set(range(n))
    for i in reversed(range(n)):
        rim = []
        for colour, x in slots:
            rim.append(("slot", colour, x))
            if (colour == "red") == (x in live):
                rim.extend(
                    [
                        ("out", colour, x),
                        ("rim", colour, x),
                        ("other leaf slot", x),
                        ("rim", "other " + colour, x),
                        ("back", colour, x),
                    ]
                )
            rim.append(("material", colour, x))
        # The clockwise side between the new leaf slot and its bank slot
        # contains the right tip of the old red bank.
        a = rim.index(("other leaf slot", i))
        b = rim.index(("slot", "green", i))
        assert a < b
        small = set(rim[a + 1 : b])
        for x in range(n):
            colour = "red" if x in live else "green"
            banks = [("out", colour, x) in small, ("back", colour, x) in small]
            if x == i:
                assert sum(banks) == 1
                totals["own old red"] += sum(banks)
                # Each joined side of the new slit meets the released layer.
                totals["own new green"] += 1
            elif x in live:
                assert banks == [False, False]
                totals["other old red"] += sum(banks)
            else:
                assert banks == [rank[x] < rank[i]] * 2
                totals["spent green"] += sum(banks)
        live.remove(i)
    inversions = sum(order[a] > order[b] for a in range(n) for b in range(a + 1, n))
    assert totals == Counter(
        {"own old red": n, "own new green": n, "spent green": 2 * inversions}
    )


if __name__ == "__main__":
    cases = 0
    for size in range(1, 8):
        for order in permutations(range(size)):
            check(order)
            cases += 1
    rng = Random(126)
    for size in (16, 32, 64):
        order = list(range(size))
        for _ in range(5):
            rng.shuffle(order)
            check(order)
            cases += 1
    print(f"{cases} rectangle orders checked on both spoke banks")
