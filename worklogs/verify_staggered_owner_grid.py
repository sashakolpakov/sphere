"""Construct the staggered square grid of occupied owner transfers."""
from collections import Counter

from verify_upper_run_cards import check, donor_stages, population_labels
from visible_predecessor_routing import stack


def grid(d, probes=None):
    probes = d if probes is None else probes
    assert d >= 2 and probes >= 1
    low = [('low', t) for t in range(2*d*probes)]
    order = list(low)
    for i in range(d):
        order.extend(('query', j, i) for j in range(d))
        for k in range(probes):
            order.extend([('old', i, k), ('old-tail', i, k)])
        order.extend(('split', j, i) for j in range(d))
    for j in range(d):
        for k in range(probes):
            order.extend([('fresh', j, k), ('fresh-tail', j, k)])
    index = {symbol: k for k, symbol in enumerate(order)}
    sequence = []
    next_low = iter(low)
    for i in range(d):
        for k in range(probes):
            sequence.extend([next(next_low), ('old', i, k)])
    for j in range(d):
        for k in range(probes):
            sequence.extend([next(next_low), ('fresh', j, k)])
        for i in range(d):
            sequence.extend([('query', j, i), ('split', j, i)])
    sequence.extend(symbol for symbol in order if symbol[0] in ('old-tail', 'fresh-tail'))
    assert len(sequence) == len(set(sequence)) == len(order) == 2*d*d+6*d*probes
    return [index[s] for s in sequence], index


def audit(d, probes=None, *, compare_model=False):
    probes = d if probes is None else probes
    word, ranks = grid(d, probes)
    history, weights = [], {}
    pending = set(word)
    visibility = 0
    for q in word:
        pending.remove(q)
        visibility += len(stack(history, q))
        populations = {label for _, label in population_labels(history, q, pending)}
        donors = donor_stages(history, q)
        for p, count in Counter(history[donors[g]] for g in populations if donors[g] is not None).items():
            weights[p, q] = count
        history.append(q)
    heavy = []
    for j in range(d):
        for i in range(d):
            q = ranks['query', j, i]
            if i < d-1:
                split = ranks['split', j, i]
                heavy.extend([(q, split), (split, ranks['query', j, i+1])])
            if j < d-1:
                heavy.append((q, ranks['query', j+1, i]))
    assert min(weights[e] for e in heavy) >= probes
    assert len(heavy)-len({v for e in heavy for v in e})+1 == (d-1)**2
    assert visibility == 4*d*d+10*d*probes+d-3
    assert sum(a > b for a, b in zip(word, word[1:])) == 2*d*probes+d
    if compare_model:
        check(word)
    return len(word), visibility, len(heavy), min(weights[e] for e in heavy)


if __name__ == '__main__':
    for d in range(2, 8):
        print(d, audit(d, compare_model=d <= 4))
    for d in (3, 5):
        for probes in (1, 2, 4):
            print(d, probes, audit(d, probes, compare_model=d == 3))
