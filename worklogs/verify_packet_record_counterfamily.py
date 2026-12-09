"""Check the marked cap of the two-large-donor construction."""
from collections import Counter

from single_ancestral_cut_family import generate_balanced, owner_audit
from verify_upper_run_cards import donor_stages, population_labels


def weak_suffix_minima(values):
    minimum = float("inf")
    count = 0
    for value in reversed(values):
        if value <= minimum:
            minimum = value
            count += 1
    return count


def check(height, replay=False, *, cycle=False):
    levels = height + 2
    superleaves = 1 << levels
    right_size = 1 << (height - 1)
    start = superleaves - 2 * right_size
    middle = start + right_size
    division = right_size // 2
    record_ends = {0, division - 1, division + 1, right_size - 1}
    choices = []
    for index in range(superleaves):
        offset = index - middle
        first = height
        if 0 <= offset < right_size and offset != division:
            first = height + (1 if offset in record_ends else 2)
        if cycle and start <= index < middle:
            block = [height + 1, 1, *range(height, 1, -1), height + 2]
            choices.extend(block)
            continue
        block = [first, 1]
        block.extend(label for label in range(2, levels + 1) if label != first)
        choices.extend(block)

    records = {}
    left_packets = []

    def observe(node_start, level, side, packets, labels, per_superleaf):
        if (node_start, level) != (start, height):
            return
        if side == 0:
            left_packets.extend(packets[:3])
        for i, packet in enumerate(packets[:3], start=1):
            future = [labels[t[1]] for t in packet
                      if t[0] == "D" and t[2] == 1 and labels[t[1]] > height]
            records[side, i] = (weak_suffix_minima(future),
                                weak_suffix_minima(future[::-1]))

    word, roles, _ = generate_balanced(levels, choices=choices,
                                       packet_observer=observe)
    # P's cap band has exactly the data of all superleaves below its centre.
    data_seen = 0
    caps = []
    for rank, role in enumerate(roles):
        if role == "D":
            data_seen += 1
        elif data_seen == 4 * levels * middle:
            caps.append(rank)
    query = caps[2]
    stage = word.index(query)
    prefix = word[:stage]
    occupied = {label for _, label in population_labels(
        prefix, query, word[stage + 1:])}
    donors = donor_stages(prefix, query)
    weights = Counter(prefix[donors[label]] for label in occupied
                      if donors[label] is not None)
    assert set(weights) == {query - 1, prefix[-1]}
    assert min(weights.values()) >= right_size // 4 - 1
    if not cycle:
        assert records[0, 1] == records[0, 2] == records[0, 3] == (0, 0)
    assert records[1, 1] == records[1, 2] == (2, 2)
    cycle_edges = []
    if cycle:
        def tokens(lo, level):
            if level == 0:
                return [('D', leaf, entry) for leaf in range(lo*levels, (lo+1)*levels)
                        for entry in range(4)]
            size = 1 << (level - 1)
            middle_caps = [('C', lo, level, i) for i in range(2*size)]
            return tokens(lo, level-1) + middle_caps + tokens(lo+size, level-1)

        ranks = {token: i for i, token in enumerate(tokens(0, levels))}
        p2 = ranks[left_packets[1][-1]]
        route = [p2, *(ranks[token] for token in left_packets[2]), query]
        cycle_edges = [*zip(route, route[1:]), (p2, query-1), (query-1, query)]
        assert len(set(route)) == len(route) and query-1 not in route
        stage_of = {v: i for i, v in enumerate(word)}
        cycle_weights = {}
        for target in {v for _, v in cycle_edges}:
            stop = stage_of[target]
            past = word[:stop]
            labels = {label for _, label in population_labels(past, target, word[stop+1:])}
            collector = donor_stages(past, target)
            counts = Counter(past[collector[label]] for label in labels
                             if collector[label] is not None)
            cycle_weights.update({(source, target): w for source, w in counts.items()})
        minimum_cycle_weight = min(cycle_weights.get(edge, 0) for edge in cycle_edges)
        assert minimum_cycle_weight >= right_size // 8
    if replay:
        result = owner_audit(word, include_edges=True)
        actual = {word[source]: width for width, source, target in result["edges"]
                  if target == stage}
        assert actual == weights
        if cycle:
            table = {(word[a], word[b]): w for w, a, b in result["edges"]}
            assert all(table[edge] == cycle_weights[edge] for edge in cycle_edges)
    result = dict(height=height, n=len(word), query=query, stage=stage,
                  rank_donor=weights[query - 1], time_donor=weights[prefix[-1]])
    if cycle:
        result.update(cycle_edges=len(cycle_edges), minimum_cycle_weight=minimum_cycle_weight)
    return result


if __name__ == "__main__":
    for height in (4, 5, 7):
        print(check(height, replay=height == 4))
        print(check(height, replay=height == 4, cycle=True))
