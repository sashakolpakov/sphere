"""Check the one-use stock inverse, private gauges and transformed costs."""

from dataclasses import dataclass
from itertools import permutations
from math import comb, perm

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_sparse_switch_portal_merge import interleave_runs
from verify_stable_portal_word_shuffles import make_words, price
from verify_two_bank_portal_cohorts import trace
from verify_two_face_portal_word_certificates import compile_certificate


@dataclass
class Register:
    ids: list
    act: list
    suf: list

    def order(self):
        return sorted(range(len(self.ids)), key=self.ids.__getitem__)

    def prefixes(self):
        return trace(self.act, self.suf, self.order())[1]


def leaf(index):
    y, x = 2 * index + 1, 2 * index + 2
    a = (-y, x)
    return Register([y, x], [(y,), a], [(), a])


def merge(low, high, left, right, requests):
    bounds = []
    for child, slots, high_side in ((low, left, False), (high, right, True)):
        prefix = child.prefixes()
        gaps = sorted(child.ids.index(2 * label + 1) + 1 for label in slots)
        for gap in gaps:
            y = child.ids[gap - 1]
            assert child.ids[gap] == y + 1 and y not in requests
            wanted = (
                multiply(child.suf[gap - 1], inverse(prefix[gap]))
                if high_side else child.suf[gap]
            )
            assert sum(abs(a) == y for a in wanted) == 1
            assert all(abs(a) % 2 == 0 or abs(a) == y or abs(a) in requests for a in wanted)
            requests[y] = wanted
        bounds.append(gaps)
    natural = interleave_runs(low.ids, high.ids, *bounds)
    low_idx = set(low.ids)
    hi_prefix = high.prefixes()
    i = j = 0
    act, suf = [], []
    for ident in natural:
        if ident in low_idx:
            act.append(low.act[i])
            suf.append(multiply(low.suf[i], hi_prefix[j]))
            i += 1
        else:
            act.append(high.act[j])
            suf.append(high.suf[j])
            j += 1
    node = Register(natural, act, suf)
    assert node.suf[0] == ()
    assert node.prefixes()[-1] == multiply(*(act[t] for t in node.order()))
    return node


def check_basis(node, requests, *, compile_root=False):
    images = {t: (t,) for t in range(1, len(node.ids) + 1)}
    for y, wanted in requests.items():
        j = next(j for j, a in enumerate(wanted) if abs(a) == y)
        l, r = evaluate(wanted[:j], images), evaluate(wanted[j + 1:], images)
        if wanted[j] > 0:
            images[y] = multiply(inverse(l), (y,), inverse(r))
        else:
            images[y] = multiply(r, (-y,), l)
        assert evaluate(wanted, images) == (y,)
    act = [evaluate(a, images) for a in node.act]
    suf = [evaluate(q, images) for q in node.suf]
    words = make_words(act, suf)
    words[0] = inverse(multiply(suf[0], *(act[j] for j in node.order())))
    leaves = 0
    for y in range(1, len(node.ids), 2):
        a = evaluate((-y, y + 1), images)
        leaves += 2 * len(images[y]) + 4 * len(a) + len(images[y + 1])
    assert price(words) <= leaves + 2 * len(requests)
    if compile_root:
        compile_certificate(tuple(j + 1 for j in node.order()), words)


def check_counts(d):
    m = 2 ** d
    spent, total, count = 0, 0, 1
    for h in range(1, d + 1):
        s = 2 ** (h - 1)
        k = s // (2 * d)
        available = s - spent
        assert 2 * available >= s
        ways = comb(available, k)
        assert ways >= d ** k
        count *= ways ** (m // s)
        total += k * (m // s)
        spent = 2 * (spent + k)
    assert count >= d ** total and total <= m // 2


def check_balanced(reverse):
    level = [leaf(i) for i in range(8)]
    requests = {}
    while len(level) > 1:
        new = []
        for low, high in zip(level[::2], level[1::2], strict=True):
            options = [
                [v // 2 for v in child.ids if v % 2 and v not in requests]
                for child in (low, high)
            ]
            cuts = [(), ()]
            if len(low.ids) >= 4:
                cuts = [(group[-1 if reverse else 0],) for group in options]
            new.append(merge(low, high, *cuts, requests))
        level = new
    check_basis(level[0], requests, compile_root=True)


def check_caterpillar(n, picks, compile_root):
    requests = {}
    old = leaf(0)
    for i in range(1, n):
        old = merge(old, leaf(i), (), (), requests)
    for t, chosen in enumerate(picks, n):
        old = merge(old, leaf(t), (chosen,), (t,), requests)
    recovered = [None] * len(picks)
    for i in range(n):
        at = old.ids.index(2 * i + 1)
        if old.ids[at + 1] != 2 * i + 2:
            donor = old.ids[at + 1]
            assert old.ids[at + 2] == 2 * i + 2
            recovered[(donor - 1) // 2 - n] = i
    assert tuple(recovered) == picks
    assert old.ids[-len(picks):] == list(range(2 * n + 2, 2 * (n + len(picks)) + 1, 2))
    check_basis(old, requests, compile_root=compile_root)
    return tuple(old.ids)


if __name__ == "__main__":
    for d in range(2, 15):
        check_counts(d)
    for reverse in (False, True):
        check_balanced(reverse)
    roots = {
        check_caterpillar(4, picks, compile_root=(picks == (2, 1, 3)))
        for picks in permutations(range(4), 3)
    }
    assert len(roots) == perm(4, 3)
    print("Checked the balanced counts through depth 14 and all 24 caterpillar inverses.")
    print("Checked both donor roles, the transformed costs, and three physical sphere roots.")
