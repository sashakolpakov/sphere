"""Check radix helper words against the unpadded native donor, and both ticket orders."""

from collections import Counter
from itertools import product

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_single_use_donor_prefixes import donor_words
from verify_two_face_portal_word_certificates import compile_certificate


def address_value(digits, radix):
    value = 0
    for digit in digits:
        value = value * radix + digit
    return value


def prefix_nodes(digits, radix):
    """Canonical subtrees strictly before the leftmost leaf of this address."""
    return [
        (*digits[:level], i)
        for level, digit in enumerate(digits)
        for i in range(digit)
    ]


def register_chart(schedule, radix, rolled=False):
    depth = len(schedule[0])
    states, drifts, records = {}, {}, []
    for leaf in schedule:
        assert len(leaf) == depth and all(0 <= d < radix - 1 for d in leaf)
        snapshots = dict(states)
        previous = ()
        previous_median = None
        previous_node = None
        for level in range(depth, 0, -1):
            node = leaf[:level]
            key = (address_value(node, radix) + 1) * radix ** (depth - level)
            stem = multiply(*(snapshots.get(w, ()) for w in prefix_nodes(node, radix)))
            old = snapshots.get(node, ())
            new_marker = (len(records) + 1,)
            children = multiply(*(states.get((*node, i), ()) for i in range(radix)))
            new = multiply(children, new_marker) if rolled else new_marker
            innovation = multiply(stem, new, inverse(old), inverse(stem))
            y = multiply(innovation, inverse(previous))
            before = multiply(previous, stem, old)
            after = multiply(innovation, stem, old)
            native = tuple(reversed(y))
            assert native.count(new_marker[0]) == 1
            assert -new_marker[0] not in native
            assert max(map(abs, native)) == new_marker[0]
            if not rolled:
                strict = tuple(reversed(before))
                inclusive = tuple(reversed(after))
                assert not strict or strict[0] != inclusive[0]
                assert inverse(strict) + inclusive == native
                median = multiply(tuple(reversed(previous)), inverse(strict))
                assert median == inverse(tuple(reversed(multiply(stem, old))))
                if previous_node is not None:
                    siblings = multiply(*(snapshots.get((*node, i), ()) for i in range(previous_node[-1])))
                    assert len(multiply(inverse(previous_median), median)) <= 2 + len(siblings)
                    child_old = snapshots.get(previous_node, ())
                    child_new = states[previous_node]
                    inner = multiply(siblings, child_new, inverse(child_old), inverse(siblings))
                else:
                    inner = ()
                packet = multiply(strict, inverse(inclusive))
                assert packet == multiply(tuple(reversed(old)), tuple(reversed(inner)), inverse(tuple(reversed(new))))
                previous_node, previous_median = node, median
            if rolled:
                arm = tuple(reversed(multiply(stem, children)))
                p_old = drifts.get(node, ())
                assert tuple(reversed(before)) == multiply(p_old, arm)
                assert tuple(reversed(after)) == multiply(new_marker, arm)
                assert native == multiply(inverse(arm), inverse(p_old), new_marker, arm)
                drifts[node] = new_marker
            records.append((node, key, native, tuple(reversed(before)), tuple(reversed(after))))
            states[node] = new
            previous = innovation
        assert multiply(*(rec[2] for rec in records[-depth:])) == tuple(reversed(previous))
        if not rolled:
            assert len(previous) <= 2 * (radix - 2) + 2
    return records, states


def check(schedule, radix, physical=False):
    depth = len(schedule[0])
    for rolled in (False, True):
        table, states = register_chart(schedule, radix, rolled)
        chronology = range(len(table))
        bank = sorted(chronology, key=lambda t: (table[t][1], t))
        ranks = {t: p for p, t in enumerate(bank)}
        histogram = Counter(row[1] for row in table)
        named_ranks = sorted(histogram.elements())
        decoded = [named_ranks[ranks[t]] - 1 for t in chronology if t % depth == 0]
        assert decoded == [address_value(leaf, radix) for leaf in schedule]
        for i, (_, _, y, before, after) in enumerate(table):
            native_before = multiply(*(table[j][2] for j in range(i) if ranks[j] < ranks[i]))
            assert before == native_before
            assert after == multiply(native_before, y)
        for node, final in states.items():
            inside = [i for i in bank if table[i][0][:len(node)] == node]
            indices = [ranks[i] for i in inside]
            assert indices == list(range(min(indices), max(indices) + 1))
            assert multiply(*(multiply(table[i][3], inverse(table[i][4])) for i in inside)) == inverse(tuple(reversed(final)))
        if physical:
            order, words, native_names, _ = donor_words(len(table), [ranks[t] for t in chronology])
            images = {i: (i,) for i in range(1, len(order) + 1)}
            for name, rec in zip(native_names, table, strict=True):
                images[name] = tuple(native_names[abs(x) - 1] * (1 if x > 0 else -1) for x in rec[2])
            word_table = {b: evaluate(word, images) for b, word in words.items()}
            compile_certificate(tuple(i + 1 for i in order), word_table)
            if not rolled:
                for t, name in enumerate(native_names):
                    def renamed(w):
                        return tuple(native_names[abs(x)-1] * (1 if x > 0 else -1) for x in w)
                    following = renamed(table[t+1][3]) if t+1 < len(table) else ()
                    images[name+1] = multiply(inverse(renamed(table[t][4])), (name+1,), following)
                word_table = {b: evaluate(word, images) for b, word in words.items()}
                assert len(word_table[0]) == 3 * len(table)
                compile_certificate(tuple(i + 1 for i in order), word_table)


if __name__ == '__main__':
    cases = physical_cases = 0
    for radix, depth, max_length in ((3, 2, 4), (4, 2, 3), (3, 3, 2)):
        leaves = list(product(range(radix - 1), repeat=depth))
        for length in range(1, max_length + 1):
            for seq in product(leaves, repeat=length):
                physical = seq == tuple(leaves[-1-i % len(leaves)] for i in range(length)) and length <= 2
                check(seq, radix, physical)
                cases += 1
                physical_cases += physical
    print(f'{cases} schedules in both charts; {3 * physical_cases} native disk compilations')
