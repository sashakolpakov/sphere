"""Compare all surviving signed words after eliminating reflected triangles."""
from collections import Counter
from random import Random

from verify_reversing_cycle_registrations import (
    all_reversions,
    assemble,
    cycles,
    make_base,
    prism,
    signed_words,
)


def cyclic_word(word):
    word = tuple(word)
    if not word:
        return ()
    return min(word[k:] + word[:k] for k in range(len(word)))


def active_core(b, p, active):
    sites = sorted(active)
    name = {site: i for i, site in enumerate(sites)}
    edges = []
    for i in sites:
        j = b[i]
        while j not in active:
            j = b[p[j]]
        edges.append(name[j])
    assert all(edges[edges[i]] == i for i in range(len(edges)))
    return sites, tuple(edges)


def check(a, b, spec):
    p, labels, rank = assemble(a, spec)
    active = {i for i, x in enumerate(labels) if x}
    sites, core_b = active_core(b, p, active)
    if not sites:
        return 0
    names = {site: i for i, site in enumerate(sites)}
    core_a = tuple(names[a[i]] for i in sites)
    core_p = tuple(names[p[i]] for i in sites)
    core_labels = tuple(labels[i] for i in sites)
    before = Counter(cyclic_word(w) for w in signed_words(b, p, labels) if w)
    after = Counter(cyclic_word(w) for w in signed_words(core_b, core_p, core_labels) if w)
    assert before == after

    components = {}
    for i in range(len(sites)):
        if i in components:
            continue
        todo, part = [i], {i}
        while todo:
            v = todo.pop()
            for w in (core_a[v], core_b[v]):
                if w not in part:
                    part.add(w)
                    todo.append(w)
        for v in part:
            components[v] = i
        ab = tuple(core_b[core_a[v]] for v in range(len(sites)))
        chi = sum(sum(orbit[0] in part for orbit in cycles(perm)) for perm in (core_a, core_b, ab))
        assert chi == len(part) + 2
    weights = {}
    crossed = False
    for i, label in enumerate(core_labels):
        delta = components[i] - components[core_p[i]]
        key = abs(label)
        value = delta if label > 0 else -delta
        assert weights.setdefault(key, value) == value
        crossed |= bool(value)
    assert all(sum((1 if x > 0 else -1)*weights[abs(x)] for x in w) == 0 for w in after)
    assert sum(len(w)*count for w, count in after.items()) == 6*rank
    return int(crossed)


def main():
    boundary = [(1,2,3),(0,3,2),(0,1,3),(0,2,1)]
    a,b = make_base(boundary)
    specs = list(all_reversions(list(cycles(a))))
    across = sum(check(a,b,spec) for spec in specs)
    rng = Random(8401)
    larger = 0
    for q in (4,8,16):
        a,b = make_base(prism(q))
        for _ in range(200):
            faces = list(cycles(a))
            rng.shuffle(faces)
            active = 2*rng.randrange(1,q+1)
            spec = [(faces[i],faces[i+1],rng.randrange(3)) for i in range(0,active,2)]
            spec += [(face,face,rng.randrange(3)) for face in faces[active:]]
            across += check(a,b,spec)
            larger += 1
    print(f"Compared cyclic signed words and planar Euler counts in {len(specs)+larger} inputs.")
    print(f"A nonzero integral height character occurred in {across} inputs.")


if __name__ == '__main__':
    main()
