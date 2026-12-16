"""Recover arbitrary input words from sibling lists and ordered plateau-split scripts."""
from dataclasses import dataclass
from itertools import groupby, product
from random import Random

from verify_uncut_register_record_cost import run_step, tree_layout


@dataclass
class Plateau:
    key: int
    atoms: tuple
    gaps: tuple


def cartesian(values, lo, hi):
    if lo == hi:
        return None
    peak = max(values[lo:hi])
    atoms = tuple(t for t in range(lo, hi) if values[t] == peak)
    borders = (lo-1, *atoms, hi)
    gaps = tuple(cartesian(values, u+1, v) for u, v in zip(borders, borders[1:]))
    return Plateau(peak, atoms, gaps)


@dataclass
class Plan:
    # At a terminal fragment send all its surviving tokens in unary.
    surviving: int
    entries: list | None = None


def size(plan):
    if plan.entries is None:
        return plan.surviving
    return sum(size(item) if isinstance(item, Plan) else 1 for item in plan.entries)


def key(node):
    return node.key, node.atoms


def install(node, known, fresh):
    if node is None:
        return
    if key(node) not in known:
        known[key(node)] = fresh(node)
    for gap in node.gaps:
        install(gap, known, fresh)


def traverse(node, known, io, selected):
    """Encode with a selected set; when it is absent read the same traversal."""
    plan = known[key(node)]
    r = len(node.atoms)
    assert selected is not None or size(plan) == 2*r-1
    nodes = 1
    if selected is not None:
        atoms = {i for i, t in enumerate(node.atoms) if t in selected}
        gaps = set()
        for i, gap in enumerate(node.gaps):
            if gap is not None:
                lo = node.atoms[i-1]+1 if i else 0
                hi = node.atoms[i] if i < r else max(selected)+1
                if any(lo <= s < hi for s in selected):
                    gaps.add(i)
        # selected is restricted to the currently visited supporting interval.
        retired = {2*i for i in atoms}
        retired.update(2*i-1 for i in range(1, r)
                       if i in gaps or i-1 in atoms or i in atoms)
        io.append((0 in gaps, r in gaps, bool(retired)))
        if retired:
            assert plan.entries is None
            entries = []
            for consumed, run in groupby(range(2*r-1), key=retired.__contains__):
                pos = list(run)
                if consumed:
                    entries.extend('yes' if t%2 == 0 or (t+1)//2 in gaps else 'no' for t in pos)
                else:
                    frag = tuple(node.atoms[t//2] for t in pos if t%2 == 0)
                    daughter = Plan(len(pos))
                    assert frag and 2*len(frag)-1 == len(pos)
                    known[node.key, frag] = daughter
                    entries.append(daughter)
            plan.entries = entries
            plan.surviving = 0
    else:
        left, right, split = next(io)
        gaps = ({0} if left else set()) | ({r} if right else set())
        atoms = set()
        if split:
            offset = 0
            for item in plan.entries:
                if isinstance(item, Plan):
                    n = size(item)
                    known[node.key, node.atoms[offset//2:(offset+n+1)//2]] = item
                    offset += n
                else:
                    if offset%2 == 0:
                        assert item == 'yes'
                        atoms.add(offset//2)
                    elif item == 'yes':
                        gaps.add((offset+1)//2)
                    offset += 1
            assert offset == 2*r-1
    result = {node.atoms[i] for i in atoms}
    for i in sorted(gaps):
        if selected is None:
            sub = None
        else:
            lo = node.atoms[i-1]+1 if i else 0
            hi = node.atoms[i] if i < r else max(selected)+1
            sub = {s for s in selected if lo <= s < hi}
        found, visited = traverse(node.gaps[i], known, io, sub)
        result.update(found)
        nodes += visited
    assert selected is None or result == selected
    return result, nodes


def words(slots):
    return tuple(k for slot in slots for k in slot)


def forward(tree, word, anchor):
    _, node = tree_layout(tree)
    slots = [[k] for k in word]
    stages = []
    while node is not None:
        split, left, right = node
        sibling_sign = 1 if anchor < split else -1
        letters = words(slots)
        data = run_step(letters, split)
        owner = [i for i, slot in enumerate(slots) for _ in slot]
        enriched = [[] for _ in slots]
        tags = [[] for _ in slots]
        for t, k in enumerate(letters):
            i = owner[t]
            enriched[i].append(k)
            tags[i].append(False)
            if t < len(data.indicators):
                mark = data.indicators[t]
                if mark and mark.insert:
                    d = mark.previous_record
                    if d == anchor:
                        j = owner[t]
                    elif d > anchor:
                        j = owner[t if k > letters[t+1] else t+1]
                    else:
                        j = owner[t if k < letters[t+1] else t+1]
                    enriched[j].append(mark.previous_record)
                    tags[j].append(True)
        stages.append((split, sibling_sign, enriched, tags, data))
        slots = [[v for v in slot if (v < split) == (anchor < split)] for slot in enriched]
        node = left if anchor < split else right
    assert all(slot in ([], [anchor]) for slot in slots)
    return slots, stages


def parse_stage(split, sign, lower, sibling, targets, install_bits, group_sizes, removal):
    it = iter(sibling)
    enriched = [list(a) for a in lower]
    for t, length, offset in zip(sorted(targets), group_sizes, install_bits, strict=True):
        old = lower[t]
        positions = [u for u in range(len(old)+1)
                     if all(sign*a < sign*b for a, b in zip(old[:u], old[1:u]))
                     and all(sign*a > sign*b for a, b in zip(old[u:], old[u+1:]))]
        assert 1 <= len(positions) <= 2
        k = positions[offset]
        enriched[t] = old[:k] + [next(it) for _ in range(length)] + old[k:]
    assert next(it, None) is None
    visible = run_step(words(enriched), split).indicators
    marks = (int(x) for x in removal)
    erased = set()
    for t, event in enumerate(visible):
        if event and next(marks):
            erased.add(t if event.direction == 'prefix' else t+1)
    assert next(marks, None) is None
    counter = iter(range(sum(map(len, enriched))))
    return [[v for v in slot if next(counter) not in erased] for slot in enriched]


def check(tree, word, anchor=0):
    bottom, stages = forward(tree, word, anchor)
    n = len(word)
    forests = {1: {}, -1: {}}
    birth = []
    packets = []
    lower = bottom
    carts = {sign: cartesian([sign*anchor]*n, 0, n) for sign in (1,-1)}
    def create(p):
        plan = Plan(2*len(p.atoms)-1)
        birth.append(plan)
        return plan
    for sign in (1,-1):
        install(carts[sign], forests[sign], create)
    for split, sign, enriched, tags, data in reversed(stages):
        cart, forest = carts[sign], forests[sign]
        upper = [[v for v in slot if (v >= split) == (sign == 1)] for slot in enriched]
        targets = {t for t, slot in enumerate(upper) if slot}
        script = []
        if targets:
            _, count = traverse(cart, forest, script, targets)
            assert count <= 5*len(targets)+2*max(word)+4+data.totals.records
        offsets, sizes = [], []
        for t in sorted(targets):
            old = lower[t]
            possible = [u for u in range(len(old)+1)
                        if all(sign*a < sign*b for a, b in zip(old[:u], old[1:u]))
                        and all(sign*a > sign*b for a, b in zip(old[u:], old[u+1:]))]
            offsets.append(possible.index(enriched[t].index(upper[t][0])))
            sizes.append(len(upper[t]))
        flags = [x for slot in tags for x in slot]
        visible = run_step(words(enriched), split).indicators
        removal = [flags[t if m.direction == 'prefix' else t+1]
                   for t, m in enumerate(visible) if m]
        assert sum(removal) == data.totals.inserted and len(removal) == data.totals.records
        lower = parse_stage(split, sign, lower, words(upper), targets, offsets, sizes, removal)
        cart = cartesian([max([sign*anchor]+[sign*v for v in slot]) for slot in lower], 0, n)
        carts[sign] = cart
        install(cart, forest, create)
        packets.append((split, sign, words(upper), script, offsets, sizes, removal))
    # A separate decoder receives birth plans, finite search signals, sibling
    # words, their slot delimiters, peak phase and one bit per charged record.
    lower = bottom
    forests = {1: {}, -1: {}}
    plans = iter(birth)
    carts = {sign: cartesian([sign*anchor]*n, 0, n) for sign in (1,-1)}
    for sign in (1,-1):
        install(carts[sign], forests[sign], lambda p: next(plans))
    for split, sign, sibling, script, offsets, sizes, removal in packets:
        cart, forest = carts[sign], forests[sign]
        it = iter(script)
        targets = traverse(cart, forest, it, None)[0] if sibling else set()
        assert next(it, None) is None
        lower = parse_stage(split, sign, lower, sibling, targets, offsets, sizes, removal)
        cart = cartesian([max([sign*anchor]+[sign*v for v in slot]) for slot in lower], 0, n)
        carts[sign] = cart
        install(cart, forest, lambda p: next(plans))
    assert next(plans, None) is None and lower == [[v] for v in word]
    return sum(sum(p[6]) for p in packets)


if __name__ == '__main__':
    rng = Random(14)
    trees = [(0,1), ((0,1),2), (((0,1),2),3), (((0,1),(2,3)),(4,(5,6)))]
    checked = markers = 0
    for tree in trees:
        g, _ = tree_layout(tree)
        for word in product(range(g), repeat=4):
            markers += check(tree, word, rng.randrange(g))
            checked += 1
        for _ in range(24):
            word = [rng.randrange(g) for _ in range(35)]
            markers += check(tree, word, rng.randrange(g))
            checked += 1
    comb = 0
    for j in range(1, 16):
        comb = (comb, j)
    for _ in range(20):
        markers += check(comb, [rng.randrange(16) for _ in range(80)], rng.randrange(16))
        checked += 1
    assert markers > 0
    print(f'{checked} complete spine decodings with {markers} deleted virtual occurrences')
