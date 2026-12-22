"""Independent finite checks for the packet substitutions."""

from collections import Counter
from random import Random


def cycles(p):
    unseen = set(p)
    while unseen:
        v = min(unseen)
        vertices = []
        while v in unseen:
            vertices.append(v)
            unseen.remove(v)
            v = p[v]
        yield vertices


def step(lst):
    return dict(zip(lst, list(lst[1:]) + list(lst[:1])))


def inv(w):
    return tuple(-x for x in w[::-1])


def words(lst, label):
    s = step(lst)
    return Counter(
        canonical(tuple(x for i in c for x in label[i]))
        for c in cycles({i: s[-i] for i in lst})
    )


def canonical(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def reduce_words(rows):
    ans = Counter()
    for w in rows.elements():
        stack = []
        for t in w:
            if stack and stack[-1] == -t:
                stack.pop()
            else:
                stack.append(t)
        while stack and stack[0] == -stack[-1]:
            stack.pop(0)
            stack.pop()
        ans[canonical(tuple(stack)) if stack else ()] += 1
    return ans


def count_cycles(lst):
    s = step(lst)
    return sum(1 for _ in cycles({i: s[-i] for i in lst}))


def check_plane(orders):
    pole = {}
    matching = {}
    for j, lst in enumerate(orders):
        s = step(lst)
        for i in lst:
            x = (j, i, 1)
            y = (j, s[i], 0)
            matching[x] = y
            matching[y] = x
            pole.setdefault(i, []).append(j)
    rot = {}
    for i, (a, b) in pole.items():
        assert b == a + 1
        assert pole[-i] == pole[i]
        rot.update(step([(a, i, 0), (a, i, 1), (b, i, 1), (b, i, 0)]))
    for x in rot:

        def mate(w):
            j, i, b = w
            return j, -i, 1 - b

        assert rot[mate(rot[x])] == mate(x)
    assert sum(1 for _ in cycles({x: rot[matching[x]] for x in rot})) == len(pole) + 2


def check(q, r, u, selected):
    n = len(q)
    raw = []
    middle = []
    future = []
    probes = []
    end = []
    label = {}
    a, b = range(1, n + 1), range(n + 1, 2 * n + 1)
    c, d = range(2 * n + 1, 3 * n + 1), range(3 * n + 1, 4 * n + 1)
    y = range(4 * n + 1, 5 * n + 1)
    for i in range(n):
        label[a[i]] = (a[i],)
        label[b[i]] = (b[i],)
        label[d[i]] = (d[i],)
        label[c[i]] = (c[i],)
        label[y[i]] = (y[i],)
        raw.extend([a[i], b[i], -a[q[i]], -b[r[i]]])
        j = r.index(i) if i in u else i
        mate_posts = [-c[q[j]], -a[q[i]]]
        if i not in u:
            mate_posts.reverse()
        middle.extend([c[i], a[i], d[i], b[i]] + mate_posts + [-b[r[i]], -d[r[i]]])
        future.extend([c[i], d[i], -c[q[j]], -d[r[i]]])
        if i in selected:
            probes.append(y[i])
            end.append(y[i])
        end.extend([a[i], b[i], -a[q[i]]])
        if q[i] in selected:
            probes.append(-y[q[i]])
            end.append(-y[q[i]])
        end.append(-b[r[i]])
    label.update({-x: inv(w) for x, w in label.items()})
    both = words(middle, label)
    new = {}
    for i in range(n):
        j = q.index(i)
        expr = (a[i], -b[r[j]]) if j in u else (a[i],)
        new[d[i]] = (b[i],)
        new[c[i]] = expr
        for z in (c[i], d[i]):
            k = canonical(new[z] + (-z,))
            assert both[k] == 1
            del both[k]
    new.update({-x: inv(w) for x, w in new.items()})
    sub = dict(label)
    sub.update(new)
    result = Counter()
    for w in both.elements():
        result[canonical(tuple(t for i in w for t in sub[i]))] += 1
    assert result == words(raw, label)
    assert reduce_words(result) == reduce_words(words(future, sub))
    if selected:
        assert count_cycles(probes) == 1 + len(selected)
        cap = words(end, label)
        for i in selected:
            k = canonical((a[i], -y[i]))
            assert cap[k] == 1
            del cap[k]
        relabel = dict(label)
        for i in selected:
            relabel[y[i]] = (a[i],)
        result = Counter()
        for w in cap.elements():
            result[canonical(tuple(t for i in w for t in relabel[i]))] += 1
        assert result == words(raw, label)
    check_plane(([probes, end] if selected else [raw]) + [middle, future])


def main():
    rng = Random(11902)
    trials = 0
    for n in range(1, 31):
        for _ in range(50):
            q, r = [rng.sample(range(n), n) for _ in range(2)]
            u = {i for c in cycles(dict(enumerate(r))) if rng.randrange(2) for i in c}
            selected = set()
            for v in rng.sample(range(n), n):
                trial = selected | {v}
                probes = [
                    x
                    for i in range(n)
                    for x in (i + 1, -q[i] - 1)
                    if abs(x) - 1 in trial
                ]
                if count_cycles(probes) == len(trial) + 1:
                    selected = trial
            check(q, r, u, selected)
            trials += 1
    print(
        "Packet interleavings, probe words, residual words and rotations checked",
        trials,
    )


if __name__ == "__main__":
    main()
