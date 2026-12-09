"""Single ancestral cut per leaf: finite-role generator and decoder.

The optional exact owner audit provides diagnostics, not asymptotic evidence.
"""
from bisect import bisect_right
from collections import Counter
from math import log1p
from random import Random
from forward_tree_model import Model


def generate(height, seed=1729, choices=None):
    assert height >= 1
    leaves, rng = 1 << height, Random(seed)
    choices = list(choices) if choices is not None else [
        rng.randrange(1, height + 1) for _ in range(leaves)]
    assert len(choices) == leaves and all(1 <= j <= height for j in choices)
    cap_total = dummy_cuts = 0

    def build(lo, level):
        nonlocal cap_total, dummy_cuts
        if level == 0:
            data = [('D', lo, k) for k in range(4)]
            return data, data[:], 1
        middle, end = lo + (1 << (level - 1)), lo + (1 << level)
        left, right = build(lo, level - 1), build(middle, level - 1)
        cuts = [sum(choices[i] == level for i in range(a, b))
                for a, b in ((lo, middle), (middle, end))]
        target = max(left[2] + cuts[0], right[2] + cuts[1])
        cap_total += target

        def packets(piece, count, side):
            nonlocal dummy_cuts
            deficit = target - piece[2] - count
            assert deficit >= 0
            dummy_cuts += deficit
            prefix = [('P', lo, level, side, k) for k in range(2 * deficit)]
            ranks, word = prefix + piece[0], prefix + piece[1]
            rank = {x: i for i, x in enumerate(ranks)}
            forced = {prefix[2 * i + 1] for i in range(deficit)}
            forced.update(x for x in word if x[0] == 'D' and x[2] == 1
                          and choices[x[1]] == level)
            result, start = [], 0
            for i in range(len(word) - 1):
                if word[i] in forced:
                    if word[i][0] == 'D':
                        assert word[i + 1] == ('D', word[i][1], 2)
                    assert rank[word[i]] < rank[word[i + 1]]
                if word[i] in forced or rank[word[i]] > rank[word[i + 1]]:
                    result.append(word[start:i + 1])
                    start = i + 1
            result.append(word[start:])
            assert len(result) == target and all(result)
            assert all(all(rank[a] < rank[b] for a, b in zip(p, p[1:]))
                       for p in result)
            return ranks, result

        lr, lp = packets(left, cuts[0], 0)
        rr, rp = packets(right, cuts[1], 1)
        caps = [('C', lo, level, i) for i in range(target)]
        word = []
        for a, cap, b in zip(lp, caps, rp):
            word.extend(a)
            word.append(cap)
            word.extend(b)
        return lr + caps + rr, word, target

    ranks, tokens, runs = build(0, height)
    rank = {x: i for i, x in enumerate(ranks)}
    word, roles = [rank[x] for x in tokens], [x[0] for x in ranks]
    metadata = dict(height=height, leaves=leaves, caps=cap_total,
                    dummy_cuts=dummy_cuts, root_runs=runs, n=len(word),
                    visibility=5 * cap_total + 2 * runs - 2 * leaves + 1)
    assert dummy_cuts == cap_total + runs - 2 * leaves
    assert len(word) == 3 * cap_total + 2 * runs
    assert sum(a > b for a, b in zip(word, word[1:])) + 1 == runs
    assert decode(word, roles) == choices
    endpoints = set()
    for i, x in enumerate(tokens):
        if x[0] == 'C':
            a, b = tokens[i - 1], tokens[i + 1]
            assert a[0] != 'C' and b[0] != 'C'
            assert a not in endpoints and b not in endpoints
            endpoints.update((a, b))
    assert len(endpoints) == 2 * cap_total
    return word, roles, metadata


def decode(word, roles):
    """Read only rank/time order and the three roles D/C/P, not token IDs."""
    assert sorted(word) == list(range(len(word))) and len(roles) == len(word)
    data = [i for i, role in enumerate(roles) if role == 'D']
    assert len(data) % 4 == 0
    leaves = len(data) // 4
    assert leaves > 1 and leaves & (leaves - 1) == 0
    height = leaves.bit_length() - 1
    times = [0] * len(word)
    for time, rank in enumerate(word):
        times[rank] = time
    bands, data_before = {}, 0
    for rank, role in enumerate(roles):
        if role == 'D':
            data_before += 1
        elif role == 'C':
            assert data_before % 4 == 0
            boundary = data_before // 4
            assert 0 < boundary < leaves
            bands.setdefault(boundary, []).append(times[rank])
        else:
            assert role == 'P'
    assert all(a == sorted(a) for a in bands.values())
    answer = []
    for leaf in range(leaves):
        before, after = times[data[4 * leaf + 1]], times[data[4 * leaf + 2]]
        assert before < after
        for level in range(1, height + 1):
            boundary = (leaf >> level << level) + (1 << (level - 1))
            values = bands[boundary]
            index = bisect_right(values, before)
            if index < len(values) and values[index] < after:
                answer.append(level)
                break
        else:
            raise AssertionError('No ancestral cap separates the data pair')
    return answer


def strip_padding(word, roles):
    """Delete padding and retain a finite-role decodable subsequence."""
    kept = [i for i, role in enumerate(roles) if role != 'P']
    rank = {old: new for new, old in enumerate(kept)}
    result = [rank[old] for old in word if old in rank]
    new_roles = [roles[old] for old in kept]
    assert decode(result, new_roles) == decode(word, roles)
    return result, new_roles


def data_readout(word, roles):
    """Discard all auxiliary entries, retaining the ordinary data permutation."""
    data = [i for i, role in enumerate(roles) if role == 'D']
    rank = {old: new for new, old in enumerate(data)}
    return [rank[old] for old in word if old in rank]


def generate_balanced(levels, groups_per_superleaf=1, seed=1729, choices=None,
                      packet_observer=None):
    """Padding-free balanced cuts, with no passive caps or cap-dependent decoder."""
    assert levels >= 1 and groups_per_superleaf >= 1
    superleaves = 1 << levels
    per_superleaf = levels * groups_per_superleaf
    leaves = superleaves * per_superleaf
    rng = Random(seed)
    if choices is None:
        choices = []
        for _ in range(leaves // levels):
            block = list(range(1, levels + 1))
            rng.shuffle(block)
            choices.extend(block)
    else:
        choices = list(choices)
    assert len(choices) == leaves
    assert all(sorted(choices[i:i + levels]) == list(range(1, levels + 1))
               for i in range(0, leaves, levels))
    cap_total = 0

    def build(lo, level):
        nonlocal cap_total
        if level == 0:
            data = [('D', leaf, k)
                    for leaf in range(lo * per_superleaf, (lo + 1) * per_superleaf)
                    for k in range(4)]
            return data, data[:]
        left = build(lo, level - 1)
        right = build(lo + (1 << (level - 1)), level - 1)

        def packets(piece):
            ranks, word = piece
            rank = {x: i for i, x in enumerate(ranks)}
            result, start = [], 0
            for i in range(len(word) - 1):
                x = word[i]
                cut = x[0] == 'D' and x[2] == 1 and choices[x[1]] == level
                if cut:
                    assert word[i + 1] == ('D', x[1], 2)
                if cut or rank[x] > rank[word[i + 1]]:
                    result.append(word[start:i + 1])
                    start = i + 1
            result.append(word[start:])
            assert all(p[0][0] == p[-1][0] == 'D' for p in result)
            return result

        lp, rp = packets(left), packets(right)
        runs = 1 + groups_per_superleaf * ((1 << level) - 1)
        assert len(lp) == len(rp) == runs
        if packet_observer is not None:
            packet_observer(lo, level, 0, lp, choices, per_superleaf)
            packet_observer(lo, level, 1, rp, choices, per_superleaf)
        caps = [('C', lo, level, i) for i in range(runs)]
        cap_total += runs
        word = []
        for a, cap, b in zip(lp, caps, rp):
            word.extend(a)
            word.append(cap)
            word.extend(b)
        return left[0] + caps + right[0], word

    ranks, tokens = build(0, levels)
    rank = {x: i for i, x in enumerate(ranks)}
    word, roles = [rank[x] for x in tokens], [x[0] for x in ranks]
    assert cap_total == leaves + (1 - groups_per_superleaf) * (superleaves - 1)
    assert decode_data_word(data_readout(word, roles), per_superleaf) == choices
    endpoints = set()
    for i, x in enumerate(tokens):
        if x[0] == 'C':
            a, b = tokens[i - 1], tokens[i + 1]
            assert a[0] == b[0] == 'D'
            assert a not in endpoints and b not in endpoints
            endpoints.update((a, b))
    metadata = dict(levels=levels, groups_per_superleaf=groups_per_superleaf,
                    leaves=leaves, superleaves=superleaves, caps=cap_total,
                    dummy_cuts=0, n=len(word),
                    visibility=4 * leaves + 3 * cap_total - 2 * superleaves + 1)
    return word, roles, metadata


def decode_data_word(word, leaves_per_superleaf=1):
    """Least separating LCA from data alone; valid only with data in opposite packets.

    An unseparated data pair returns zero. A general padded family need not
    recover its assigned levels by this rule; use decode() for that family.
    """
    assert sorted(word) == list(range(len(word))) and len(word) % 4 == 0
    leaves = len(word) // 4
    assert leaves_per_superleaf >= 1 and leaves % leaves_per_superleaf == 0
    superleaves = leaves // leaves_per_superleaf
    assert superleaves > 1 and superleaves & (superleaves - 1) == 0
    height = superleaves.bit_length() - 1
    times = [0] * len(word)
    layers = [[[] for _ in range(superleaves >> j)] for j in range(height)]
    for time, rank in enumerate(word):
        times[rank] = time
        leaf = rank // (4 * leaves_per_superleaf)
        for j in range(height):
            layers[j][leaf >> j].append(time)
    result = []
    for leaf in range(leaves):
        superleaf = leaf // leaves_per_superleaf
        before, after = times[4 * leaf + 1], times[4 * leaf + 2]
        assert before < after
        for j in range(height):
            values = layers[j][(superleaf >> j) ^ 1]
            i = bisect_right(values, before)
            if i < len(values) and values[i] < after:
                result.append(j + 1)
                break
        else:
            result.append(0)
    return result


class SeenRanks:
    """Rank segment tree of query times, for visibility and upper blockers."""
    def __init__(self, n):
        self.size = 1 << (n - 1).bit_length()
        self.tree = [-1] * (2 * self.size)
        self.history = []

    def add(self, rank):
        i = self.size + rank
        self.tree[i] = len(self.history)
        self.history.append(rank)
        while i > 1:
            i //= 2
            self.tree[i] = max(self.tree[2 * i], self.tree[2 * i + 1])

    def latest(self, lo, hi):
        lo, hi, result = lo + self.size, hi + self.size, -1
        while lo < hi:
            if lo & 1:
                result = max(result, self.tree[lo])
                lo += 1
            if hi & 1:
                hi -= 1
                result = max(result, self.tree[hi])
            lo //= 2
            hi //= 2
        return result

    def first_after(self, lo, time):
        def search(node, a, b):
            if b <= lo or self.tree[node] <= time:
                return self.size
            if b - a == 1:
                return a
            middle = (a + b) // 2
            left = search(2 * node, a, middle)
            return left if left < self.size else search(2 * node + 1, middle, b)
        return search(1, 0, self.size)

    def incoming(self, query):
        result, lower = [], 0
        while lower < query:
            time = self.latest(lower, query)
            if time < 0:
                break
            result.append(time)
            lower = self.history[time] + 1
        return result

    def groups(self, query, incoming):
        result = []
        for time in incoming:
            blocker = self.first_after(query + 1, time)
            if result and result[-1][0] == blocker:
                result[-1] = blocker, time
            else:
                result.append((blocker, time))
        return result


def owner_audit(word, *, crosscheck=False, include_edges=False):
    model, seen = Model(len(word)), SeenRanks(len(word))
    edges, visibility, traffic, maximum, local_log = [], 0, 0, 0, 0.0
    max_incoming = 0
    if crosscheck:
        from visible_predecessor_routing import groups
    for stage, query in enumerate(word):
        incoming = seen.incoming(query)
        max_incoming = max(max_incoming, len(incoming))
        selected_groups = seen.groups(query, incoming)
        if crosscheck:
            actual = [(float('inf') if b == seen.size else b, p)
                      for b, p in selected_groups]
            assert actual == groups(seen.history, query)
        selected = {p for _, p in selected_groups}
        depths = [i for i, node in enumerate(model.path(query))
                  if node.token[0] == 'owner-' and node.token[1] in selected]
        assert len(depths) == len(selected)
        cost, _ = model.write(query, depths=depths, far_only=True, promote_depths=depths)
        assert cost == 2 + 4 * len(incoming)
        weights = []
        for (_, source), width in model.last_promotions:
            assert width > 0
            edges.append((width, source, stage))
            weights.append(width)
            maximum = max(maximum, width)
        if weights:
            local_log += sum(log1p(w) for w in weights) - log1p(max(weights))
        traffic += cost
        visibility += len(incoming)
        seen.add(query)
    parents = list(range(len(word)))

    def root(v):
        while parents[v] != v:
            parents[v] = parents[parents[v]]
            v = parents[v]
        return v

    rejected = []
    for width, source, target in sorted(edges, reverse=True):
        a, b = root(source), root(target)
        if a == b:
            rejected.append(width)
        else:
            parents[a] = b
    result = dict(n=len(word), visibility=visibility, traffic=traffic,
                occupied=len(edges), rejected=len(rejected), residual=sum(rejected),
                logarithmic_residual=sum(log1p(w) for w in rejected),
                local_log_upper_bound=local_log, max_gate=maximum,
                  max_visibility_indegree=max_incoming,
                rejected_widths=dict(sorted(Counter(rejected).items())))
    if include_edges:
        result['edges'] = edges
    return result


if __name__ == '__main__':
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--height', type=int, default=4)
    parser.add_argument('--seed', type=int, default=1729)
    parser.add_argument('--owners', action='store_true')
    parser.add_argument('--crosscheck', action='store_true')
    parser.add_argument('--strip-padding', action='store_true')
    args = parser.parse_args()
    word, roles, metadata = generate(args.height, args.seed)
    result = {'family': metadata}
    if args.strip_padding:
        word, roles = strip_padding(word, roles)
        result['stripped_n'] = len(word)
    if args.owners:
        audit = owner_audit(word, crosscheck=args.crosscheck)
        if args.strip_padding:
            assert audit['visibility'] <= 2 * metadata['leaves'] + 3 * metadata['caps'] + 1
        else:
            assert audit['visibility'] == metadata['visibility']
            assert audit['max_visibility_indegree'] <= 2
        result['owner_graph'] = audit
    print(json.dumps(result, sort_keys=True))
