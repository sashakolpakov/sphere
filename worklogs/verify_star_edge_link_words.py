"""Audit every physical edge-link word under a native star slit.

Includes one-spoke stars, multi-spoke stars, repeated true leaf names,
shared transverse edges, and arbitrarily long fixed-anchor receipt rows.

Run with a Python environment containing Regina, for example:
    PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python \
        worklogs/verify_star_edge_link_words.py \
        --output worklogs/star-edge-link-word-verification.json

The occurrence model permits parallel physical edges and repeated names
on different link directions, but has four distinct true vertices in each
tetrahedron. Native comparisons use the independently implemented slit
routine and Regina's sphere recognition. The fixture does not establish
an intrinsic chronological naming of receipts or a free column reset.
"""
import json
import random
from copy import deepcopy
from collections import defaultdict
from pathlib import Path

from measure_multipole_permutation_slits import Complex, EDGE, PAIRS


def cyclic(word):
    word = tuple(word)
    if not word:
        return word
    candidates = []
    for sequence in (word, word[::-1]):
        smallest = min(sequence)
        for i, value in enumerate(sequence):
            if value == smallest:
                candidates.append(sequence[i:]+sequence[:i])
    return min(candidates)


def flagged_cycle(cells, labels):
    """A sector and its entering page; reversal uses the exiting page."""
    forward = list(zip(cells, labels))
    backward = [(cells[i], labels[(i+1) % len(labels)])
                for i in reversed(range(len(cells)))]
    return min(tuple(word[j:]+word[:j])
               for word in (forward, backward)
               for j in range(len(word)) if word[j] == min(word))


def edge_words(c):
    roots = c.components()
    members = defaultdict(list)
    for i in range(len(c.cells)):
        for e, (a, b) in enumerate(PAIRS):
            members[roots[6*i+e]].append((i, a, b))
    words = {}
    for root, occurrences in members.items():
        i, a, b = occurrences[0]
        x, y = [j for j in range(4) if j not in (a, b)]
        first = i, a, b, x, y
        cells, labels, pages = [], [], []
        while True:
            cells.append(i)
            labels.append(c.cells[i][x])
            pages.append(min((i, y), c.mates[i][y]))
            j, omitted = c.mates[i][x]
            va, vb, vy = c.cells[i][a], c.cells[i][b], c.cells[i][y]
            a, b, x, y = (c.cells[j].index(va), c.cells[j].index(vb),
                          c.cells[j].index(vy), omitted)
            i = j
            if (i, a, b, x, y) == first:
                break
            assert len(cells) <= len(occurrences)
        assert len(cells) == len(occurrences)
        words[root] = dict(cells=cells, labels=labels, pages=pages,
                           occurrences=occurrences,
                           ends=frozenset((c.cells[i][a], c.cells[i][b])))
    return roots, words


def audit_star(c, pole, centre, leaves, native=False):
    """centre/leaves are actual link directions, possibly repeated names."""
    graph = c.atlas()[2][pole]
    tree = []
    for leaf in leaves:
        choices = [face for other, face in graph[centre] if other == leaf]
        assert choices
        tree.append((centre, leaf, choices[0]))
    assert len(set(leaves)) == len(leaves) and centre not in leaves
    k = len(tree)
    old_n = len(c.cells)
    old_roots, before = edge_words(c)
    assert centre in before
    frames = c.frames(pole, tree)
    names = c.names(pole)
    h = names[centre]
    selected = {}
    selected_by_edge = defaultdict(set)
    transverse = []
    for i, f, (a, b, p) in frames:
        assert c.cells[i][a] == h and c.cells[i][p] == pole
        mate = c.mates[i][f]
        page = min((i, f), mate)
        selected[page] = ((i, f), mate)
        for x, y in ((a, b), (a, p), (b, p)):
            selected_by_edge[old_roots[6*i+EDGE[tuple(sorted((x, y)))]]].add(page)
        transverse.append(old_roots[6*i+EDGE[tuple(sorted((a, b)))]] )
    if native:
        from verify_interleaved_two_hub_reset import occurrence_split
        tri = c.regina()
        at = next(i for i, vertices in enumerate(c.cells) if pole in vertices)
        pref = at, c.cells[at].index(pole)
    receipt = c.slit(pole, tree, 'star-word-audit')
    if native:
        occurrence_split(tri, [], pref, face_frames=frames)
        current = c.regina()
        assert current.isoSig() == tri.isoSig()
        assert current.isSphere() and current.countVertices() == c.next_vertex
    assert len(c.cells) == old_n+2*k
    new_roots, after = edge_words(c)
    cap = {}
    for page, banks in selected.items():
        for i, f in banks:
            cap[page, i] = c.mates[i][f][0]
    images = {}
    for root, old in before.items():
        images[root] = {new_roots[6*i+EDGE[a, b]] for i, a, b in old['occurrences']}
        if root == centre:
            continue
        assert len(images[root]) == 1
        new, = images[root]
        cells, labels = [], []
        for j, (old_cell, label, page) in enumerate(zip(old['cells'], old['labels'], old['pages'])):
            if page in selected_by_edge[root]:
                previous = old['cells'][j-1]
                cells.extend((cap[page, previous], cap[page, old_cell]))
                labels.extend((label, receipt))
            cells.append(old_cell)
            labels.append(label)
        assert cyclic(after[new]['cells']) == cyclic(cells)
        assert cyclic(after[new]['labels']) == cyclic(labels)
        assert flagged_cycle(after[new]['cells'], after[new]['labels']) == flagged_cycle(cells, labels)
    # Centre daughters: each old angular interval gets its own two caps.
    old = before[centre]
    positions = [j for j, page in enumerate(old['pages']) if page in selected]
    assert len(positions) == k and len(images[centre]) == k
    expected = {}
    for number, start in enumerate(positions):
        end = positions[(number+1) % k]
        if end <= start:
            end += len(old['cells'])
        arc = [j % len(old['cells']) for j in range(start, end)]
        old_cells = [old['cells'][j] for j in arc]
        first_page, last_page = old['pages'][start], old['pages'][end % len(old['cells'])]
        cells = old_cells+[cap[last_page, old_cells[-1]], cap[first_page, old_cells[0]]]
        labels = [old['labels'][j] for j in arc]
        labels += [old['labels'][end % len(old['labels'])], receipt]
        expected[frozenset(old_cells)] = cells, labels
    for daughter in images[centre]:
        old_cells = frozenset(i for i in after[daughter]['cells'] if i < old_n)
        cells, labels = expected.pop(old_cells)
        assert cyclic(after[daughter]['cells']) == cyclic(cells)
        assert cyclic(after[daughter]['labels']) == cyclic(labels)
        assert flagged_cycle(after[daughter]['cells'], after[daughter]['labels']) == flagged_cycle(cells, labels)
    assert not expected
    # New edges are one wp, one wh, and one physical wx per leaf direction.
    fresh = {root: word for root, word in after.items() if receipt in word['ends']}
    assert len(fresh) == k+2
    ordered_leaf_names = [old['labels'][j] for j in positions]
    wh = [w for w in fresh.values() if w['ends'] == {receipt, h}]
    wp = [w for w in fresh.values() if w['ends'] == {receipt, pole}]
    assert len(wh) == len(wp) == 1
    assert cyclic(wh[0]['labels']) == cyclic([v for x in ordered_leaf_names for v in (pole, x)])
    assert cyclic(wp[0]['labels']) == cyclic([v for x in ordered_leaf_names for v in (h, x)])
    for word in fresh.values():
        if word is wh[0] or word is wp[0]:
            continue
        assert cyclic(word['labels']) == cyclic((pole, h))
        assert len(word['cells']) == 2
    return receipt, dict(spokes=k, all_physical_edges_checked=len(before),
                         centre_daughters=k, fresh_edges=k+2,
                         distinct_transverse_edges=len(set(transverse)),
                         native=native)


def from_star(c, pole, helper, requested, native=False):
    tree = c.star(pole, helper, requested)
    assert tree is not None
    centre = tree[0][0]
    return audit_star(c, pole, centre, [leaf for _, leaf, _ in tree], native)


def shared_column_rows(columns=12, rows=80, seed=231):
    """Repeated fixed-anchor queries, with arbitrary targets and repeats."""
    c = Complex(columns)
    reference = c.link_table(c.V)
    working, initial = from_star(c, c.U, c.A, range(columns), native=True)
    original_pole_reference = c.link_table(c.U)
    anchor, receipts, choices = 0, [], []
    rng = random.Random(seed)
    for j in range(rows):
        target = rng.randrange(1, columns)
        choices.append(target)
        row, audit = from_star(c, working, c.A, (anchor, target),
                              native=j in (0, rows-1))
        receipts.append(row)
        assert c.source_sets[row] == frozenset((anchor, target))
        assert c.link_table(c.V) == reference
        assert c.link_table(c.U) == original_pole_reference
        # All h daughters still see the SAME unsplit anchor direction;
        # their actual source neighbours collectively cover all columns.
        roots, words = edge_words(c)
        wa = [root for root, word in words.items() if word['ends'] == {working, anchor}]
        assert len(wa) == 1
        graph, names = c.atlas()[2][working], c.names(working)
        centres = [v for v in graph if names[v] == c.A]
        assert len(centres) == j+2
        covered = set()
        for centre in centres:
            assert any(leaf == wa[0] for leaf, _ in graph[centre])
            covered.update(names[leaf] for leaf, _ in graph[centre]
                           if names[leaf] < columns)
        assert covered == set(range(columns))
    roots, words = edge_words(c)
    row_set = set(receipts)
    column_records = {}
    for column in range(columns):
        physical = [word for word in words.values() if word['ends'] == {c.A, column}]
        assert len(physical) == 1
        decoded = [v for v in physical[0]['labels'] if v in row_set]
        expected = {row for row, choice in zip(receipts, choices)
                    if column in (anchor, choice)}
        assert len(decoded) == len(expected) and set(decoded) == expected
        column_records[column] = decoded
    assert len(column_records[anchor]) == rows
    assert all(sum(row in vertices for vertices in c.cells) == 4 for row in receipts)
    # The opposite pole is a literal preserved directory, too: no query
    # tree contained the original U true name.
    assert len(c.cells) == 6*columns+4*rows
    row_order = column_records[anchor]
    chronology = cyclic(row_order) == cyclic(receipts)
    by_row = dict(zip(receipts, choices))
    result = dict(columns=columns, rows=rows, tetrahedra=len(c.cells),
                  target_choice_seed=seed, initial_star=initial,
                  common_anchor_column_physical_edges=1,
                  all_column_supports_exact=True, repeated_targets=True,
                  fixed_anchor_direction_unsplit=True,
                  all_H_daughters_anchor_adjacent=True,
                  original_pole_link_literal=True,
                  row_vertices_each_four_tetrahedra=True,
                  sparse_columns={str(column): len(column_records[column])
                                  for column in (2, 5, 9)},
                  birth_chronology_retained=chronology,
                  first_20_input_targets=choices[:20],
                  first_20_targets_in_column_order=[by_row[row] for row in row_order[:20]])
    return c, working, receipts, result


def sparse_readout(c, working, receipts):
    """Read selected ROW roles by a real star; do not assert a free reset."""
    c = deepcopy(c)
    reference = c.link_table(c.V)
    working_reference = c.link_table(working)
    names = c.names(c.A)
    centre, = [edge for edge, name in names.items() if name == 0]
    chosen_rows = [receipts[i] for i in (0, 7, 19, 61)]
    leaves = []
    for row in chosen_rows:
        leaf, = [edge for edge, name in names.items() if name == row]
        leaves.append(leaf)
    readout, result = audit_star(c, c.A, centre, leaves, native=True)
    assert c.link_table(c.V) == reference
    assert c.link_table(working) == working_reference
    neighbours = {vertex for cell in c.cells if readout in cell for vertex in cell}
    assert neighbours & set(receipts) == set(chosen_rows)
    _, words = edge_words(c)
    for column in range(1, c.sites):
        physical = [word for word in words.values() if word['ends'] == {c.A, column}]
        assert len(physical) == 1
        actual = set(physical[0]['labels']) & set(receipts)
        expected = {row for row in receipts if column in c.source_sets[row]}
        assert actual == expected
    result.update(selected_row_positions=[0, 7, 19, 61],
                  decoded_row_subset_exact=True,
                  other_columns_still_unique_and_exact=True,
                  working_cache_link_literal=True,
                  extra_tetrahedra=8,
                  note='Readout splits the common column into four daughters; no reset is claimed.')
    return result


def check():
    basic = []
    for selected in ((3,), (0, 3, 7, 10)):
        c = Complex(12)
        _, result = from_star(c, c.U, c.A, selected, native=True)
        basic.append(result)
    c, working, receipts, columns = shared_column_rows()
    readout = sparse_readout(c, working, receipts)
    # Reverse the roles to expose genuine twins: H-w has many physical
    # daughters, all adjacent in lk(H) to the one physical H-anchor edge.
    # Three selected leaves have the SAME true name w and the SAME
    # transverse edge anchor-w, yet are distinct link vertices.
    graph, names = c.atlas()[2][c.A], c.names(c.A)
    centre, = [v for v in graph if names[v] == 0]
    leaves = sorted({v for v, _ in graph[centre] if names[v] == working})[:3]
    assert len(leaves) == 3
    _, twins = audit_star(c, c.A, centre, leaves, native=True)
    assert twins['distinct_transverse_edges'] == 1
    twins['same_true_leaf_name'] = True
    twins['shared_transverse_occurrences_updated'] = 3
    twins['former_common_column_now_has_daughters'] = 3
    return dict(all_word_rules_pass=True, basic=basic,
                repeated_shared_column=columns, sparse_native_readout=readout,
                twin_leaf_star=twins)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = json.dumps(check(), indent=2)+'\n'
    if args.output:
        args.output.write_text(result)
    print(result, end='')
