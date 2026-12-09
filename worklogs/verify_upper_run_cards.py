"""Compare the word-level upper-run populations with actual successor lookup nodes."""
from collections import Counter
from itertools import permutations
from random import Random

from forward_tree_model import Model
from visible_predecessor_routing import groups


def population_labels(history, q, survivors):
    # Sweep by upper query rank. The newest eligible upper stage determines the run.
    upper = []
    previous_upper = True
    run = 0  # virtual initial upper entry represents the original native gap
    for stage, key in enumerate(history):
        if key > q:
            if not previous_upper:
                run += 1
            upper.append((key, stage, run))
        previous_upper = key > q
    upper.sort()
    eligible = 0
    newest, label = -1, 0
    for key in sorted(k for k in survivors if k > q):
        while eligible < len(upper) and upper[eligible][0] < key:
            _, when, old_run = upper[eligible]
            if when > newest:
                newest, label = when, old_run
            eligible += 1
        yield key, label


def donor_stages(history, q):
    # Entries of the artificial first run use the terminal; at the other
    # end, entries of an unfinished upper run use the free root.
    best_value, best_stage = -1, None
    runs = []
    for stage in range(len(history)-1, -1, -1):
        key = history[stage]
        if key < q:
            if key > best_value:
                best_value, best_stage = key, stage
        elif stage and history[stage-1] < q:
            runs.append(best_stage)
    return [None, *reversed(runs)]


def check(word):
    tree, history = Model(len(word)), []
    survivors = set(word)
    for q in word:
        stages = {t for _, t in groups(history, q)}
        path = tree.path(q)
        anchors = [j for j, u in enumerate(path) if u.token[0] == 'owner-' and u.token[1] in stages]
        tree.write(q, depths=anchors, promote_depths=anchors, far_only=True)
        survivors.remove(q)
        forward, reverse = {}, {}
        for y, label in population_labels(history, q, survivors):
            path = tree.path(y)
            assert path[3] is tree.last_births[-1]
            card = path[4]
            assert forward.setdefault(label, card) is card
            assert reverse.setdefault(card, label) == label, (word, history, q, y, label, reverse[card])
        assert set(forward.values()) == set(tree.last_births[-1].children)
        donors = donor_stages(history, q)
        predicted = Counter(donors[label] for label in forward if donors[label] is not None)
        actual = Counter({token[1]: count for token, count in tree.last_promotions})
        assert actual == predicted, (word, history, q, actual, predicted)
        history.append(q)


if __name__ == '__main__':
    for n in range(1, 8):
        for word in permutations(range(n)):
            check(word)
    rng = Random(1729)
    for _ in range(15):
        word = list(range(40))
        rng.shuffle(word)
        check(word)
    print('Verified the card bijection and every donor weight through degree 7 and on 15 orders of degree 40.')
