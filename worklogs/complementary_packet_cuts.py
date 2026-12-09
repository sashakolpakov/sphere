"""Complementary pivots with a data-only inverse and optional actual gate audit."""
from random import Random

from single_ancestral_cut_family import data_readout, decode_data_word, owner_audit


def generate(height, seed=1729, choose=None, *, siblings='free'):
    if height < 1:
        raise ValueError("height must be positive")
    if siblings not in ('free', 'equal', 'opposite'):
        raise ValueError("unknown sibling convention")
    rng = Random(seed)
    levels = [0] * (height << height)
    decisions = []
    sibling_pivots = {}

    def build(lo, depth):
        if depth == 0:
            data = [('D', leaf, endpoint)
                    for leaf in range(lo * height, (lo + 1) * height)
                    for endpoint in range(4)]
            return data, [data]
        left, left_runs = build(lo, depth - 1)
        right, right_runs = build(lo + (1 << (depth - 1)), depth - 1)
        available = height - depth + 1
        caps = [('C', lo, depth, i) for i in range(1 << depth)]
        new_runs = []
        for index, (a, b) in enumerate(zip(left_runs, right_runs)):
            if siblings != 'free' and lo & (1 << depth):
                first = sibling_pivots[lo - (1 << depth), depth, index]
                k = first if siblings == 'equal' else available + 1 - first
            else:
                k = (rng.randrange(available) + 1 if choose is None
                     else choose(lo, depth, index, available))
                if siblings != 'free' and depth < height:
                    sibling_pivots[lo, depth, index] = k
            assert 1 <= k <= available
            decisions.append((lo, depth, index, k))

            def cut(run, order):
                gaps = [i for i, token in enumerate(run)
                        if token[0] == 'D' and token[2] == 1 and not levels[token[1]]]
                assert len(gaps) == available
                i = gaps[order - 1]
                leaf = run[i][1]
                assert run[i + 1] == ('D', leaf, 2)
                levels[leaf] = depth
                return run[:i + 1], run[i + 1:]

            ap, aq = cut(a, k)
            bp, bq = cut(b, available + 1 - k)
            new_runs.extend((ap + [caps[2 * index]] + bp,
                             aq + [caps[2 * index + 1]] + bq))
        return left + caps + right, new_runs

    ranks, rows = build(0, height)
    rank = {token: index for index, token in enumerate(ranks)}
    word = [rank[token] for row in rows for token in row]
    roles = [token[0] for token in ranks]
    assert len(word) == 5 * (height << height)
    assert decode_data_word(data_readout(word, roles), height) == levels
    assert all(roles[word[i - 1]] == roles[word[i + 1]] == 'D'
               for i, q in enumerate(word) if roles[q] == 'C')
    return word, levels, decisions


if __name__ == '__main__':
    import argparse
    from collections import Counter

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('height', type=int)
    parser.add_argument('--seed', default=1729, type=int)
    parser.add_argument('--siblings', choices=('free', 'equal', 'opposite'), default='free')
    parser.add_argument('--owners', action='store_true')
    args = parser.parse_args()
    word, levels, _ = generate(args.height, seed=args.seed, siblings=args.siblings)
    print('native gap assignments per height', sorted(Counter(levels).items()))
    if args.owners:
        audit = owner_audit(word)
        assert audit['visibility'] == 7 * (args.height << args.height) - (2 << args.height) + 1
        print('occupied edges', audit['occupied'], 'rejected', audit['rejected_widths'],
              'logarithmic cost', audit['logarithmic_residual'])
