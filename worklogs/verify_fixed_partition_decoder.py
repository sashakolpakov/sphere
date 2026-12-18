"""Round-trip the leaf and first-return code using only its named input."""

from collections import Counter, deque
from random import Random

from verify_permutation_cycle_splits import barbell_wedge


def compose(left, right):
    return {i: left[j] for i, j in right.items()}


def inverse(row):
    return {v: k for k, v in row.items()}


def restrict(row, remove):
    result = {}
    for i, j in row.items():
        if i not in remove:
            while j in remove:
                j = row[j]
            result[i] = j
    return result


def components(sites, edges):
    neighbours = {i: [] for i in sites}
    for i, j in edges:
        neighbours[i].append(j)
        neighbours[j].append(i)
    seen = set()
    groups = []
    for i in sorted(neighbours):
        if i not in seen:
            todo = [i]
            seen.add(i)
            group = []
            while todo:
                j = todo.pop()
                group.append(j)
                for h in neighbours[j]:
                    if h not in seen:
                        seen.add(h)
                        todo.append(h)
            groups.append(sorted(group))
    return groups


class Record:
    def __init__(self, symbols=None):
        self.encoding = symbols is None
        self.symbols = [] if self.encoding else symbols
        self.position = 0

    def read(self, kind, compute):
        if self.encoding:
            self.symbols.append((kind, compute()))
        actual_kind, value = self.symbols[self.position]
        assert actual_kind == kind
        self.position += 1
        return value


def round_trip(a, b, partition, record, witness=None):
    block_name = {i: min(part) for part in partition for i in part}
    stage_of = {min(part): len(part).bit_length() - 1 for part in partition}
    pending = deque(sorted(a))
    undo = []
    counts = Counter()
    for stage in range(max(stage_of.values()) + 1):
        while pending:
            i = pending.popleft()
            if i not in a:
                continue

            def leaf_kind():
                j = witness[i]
                return 1 if a[j] == i else 2 if b[j] == i else 0

            shore = record.read("leaf", leaf_kind)
            if not shore:
                continue
            counts["peeled"] += 1
            j = inverse(a if shore == 1 else b)[i]
            t = compose(a, inverse(b))
            other = inverse(t)[i] if shore == 1 else t[i]
            if other != i:
                pending.append(other)
            undo.append(("leaf", (i, j)))
            s = {v: v for v in a}
            s[i], s[j] = j, i
            a, b = (restrict(compose(row, s), {i}) for row in (a, b))
            if witness is not None:
                witness = restrict(witness, {i})
        if not a:
            break
        k = len({block_name[i] for i in a})
        t = compose(a, inverse(b))
        back_t = inverse(t)
        if witness is not None:
            U, V = compose(a, witness), compose(b, witness)
            assert all(U[i] != i and V[i] != i for i in a)
        assert len(components(a, t.items())) <= 4 * k
        cut = set(record.read("defects", lambda: tuple(
            i for i in sorted(a) if U[t[i]] != back_t[U[i]])))
        assert len(cut) <= 18 * k
        runs = components(a, ((i, j) for i, j in t.items() if i not in cut))
        assert len(runs) <= 22 * k
        small = {i for i in a if stage_of[block_name[i]] == stage}
        known = {}
        back_a = inverse(a)
        for run in runs:
            anchors = small.intersection(run)
            if not anchors:
                continue
            first = min(anchors)
            choices = sorted(i for i in a if block_name[i] == block_name[first])
            index = record.read("anchor", lambda: choices.index(witness[first]))
            images = {first: a[choices[index]]}
            todo = [first]
            while todo:
                i = todo.pop()
                if i not in cut and t[i] not in images:
                    images[t[i]] = back_t[images[i]]
                    todo.append(t[i])
                if back_t[i] not in cut and back_t[i] not in images:
                    images[back_t[i]] = t[images[i]]
                    todo.append(back_t[i])
            assert set(images) == set(run)
            known.update((i, back_a[images[i]]) for i in anchors)
        assert set(known) == set(known.values()) == small
        counts["nonempty_core_stages"] += bool(small)
        if not small:
            continue
        successors = {row[j] for j in known.values() for row in (a, b)} - small
        pending.extend(sorted(successors))
        undo.append(("whole", known))
        h = {i: known.get(i, i) for i in a}
        a, b = (restrict(compose(row, h), small) for row in (a, b))
        if witness is not None:
            assert all(witness[i] == j for i, j in known.items())
            witness = restrict(witness, small)
    assert not a
    result = {}
    for kind, data in reversed(undo):
        if kind == "whole":
            result.update(data)
        else:
            i, j = data
            if i != j:
                result[inverse(result)[j]] = i
            result[i] = j
    return result, counts


def tree_chart():
    # Prescribe the valences of a path, filling its unused capacity with leaves.
    degrees = [8, 4, 2, 4, 8, 16, 16]
    adjacency = [[] for _ in degrees]

    def join(i, j):
        adjacency[i].append(j)
        adjacency[j].append(i)

    for i in range(len(degrees) - 1):
        join(i, i + 1)
    for i, valence in enumerate(degrees):
        for _ in range(valence - len(adjacency[i])):
            adjacency.append([])
            join(i, len(adjacency) - 1)
    darts = {(i, j): h for h, (i, j) in enumerate(
        (i, j) for i, neighbours in enumerate(adjacency) for j in neighbours)}
    w = {}
    pairing = {}
    for i, neighbours in enumerate(adjacency):
        for pos, j in enumerate(neighbours):
            h = darts[i, j]
            w[h] = darts[i, neighbours[(pos+1) % len(neighbours)]]
            pairing[h] = darts[j, i]
    a = compose(pairing, inverse(w))
    assert len(components(a, a.items())) == 1
    return a, a.copy(), w


def test_chart(a, b, w):
    partition = components(w, w.items())
    stored = Record()
    expected, counts = round_trip(a, b, partition, stored, w)
    restored = Record(stored.symbols.copy())
    actual, replay_counts = round_trip(a, b, partition, restored)
    assert expected == actual == w and counts == replay_counts
    assert restored.position == len(restored.symbols)
    counts["defect_sites"] = sum(len(value) for kind, value in stored.symbols
                                 if kind == "defects")
    return counts


if __name__ == "__main__":
    first = {0: 1, 1: 0, 2: 2}
    second = {0: 0, 1: 2, 2: 1}
    forward = {0: 1, 1: 2, 2: 0}
    records = []
    for order in (forward, inverse(forward)):
        record = Record()
        round_trip(first, second, [[0, 1, 2]], record, order)
        decoded, _ = round_trip(first, second, [[0, 1, 2]], Record(record.symbols))
        assert decoded == order
        records.append(record.symbols)
    assert records[0] != records[1]
    a, b, w = tree_chart()
    stats = test_chart(a, b, w)
    assert stats["nonempty_core_stages"] >= 3 and stats["peeled"] > 0
    print("Mixed sizes and newly exposed leaves:", dict(stats))
    a, b, w = (dict(enumerate(row)) for row in barbell_wedge(4))
    stats = test_chart(a, b, w)
    assert stats["defect_sites"] > 0
    print("Proper normally generating image:", dict(stats))
    rng = Random(419)
    for rows in (tree_chart(), (a, b, w)):
        for _ in range(12):
            change = dict(zip(rows[0], rng.sample(list(rows[0]), len(rows[0]))))
            test_chart(*(compose(change, compose(row, inverse(change))) for row in rows))
    print("All records decoded with the registration hidden.")
