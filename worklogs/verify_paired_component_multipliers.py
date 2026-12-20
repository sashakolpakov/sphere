"""Check several-component tree switches with two noncommuting group images."""

from verify_asynchronous_activations import permutation
from verify_letter_choices import Symmetric, chart, valid
from verify_paired_activations import components, compose, cycles, det


def rotate(row, k):
    if not row:
        return []
    k %= len(row)
    return row[k:] + row[:k]


def build(half, q, shift, extra):
    # A 2*half cycle of symbols, with the whole cycle read q times.
    # Only the last old symbol is off the original tree.
    old = 2 * half
    a = [2 * j for j in range(half)] * q
    b = [2 * j + 1 for j in range(half)] * q
    words = [list(range(len(a)))]
    out = [
        rotate([i for i, x in enumerate(a) if x == j], shift * j) for j in range(old)
    ]
    ins = [
        rotate([i for i, x in enumerate(b) if x == j], shift * j) for j in range(old)
    ]
    for j in range(old - 1):
        r, k = old + j, len(a)
        out.append([k, k + 1])
        ins.append([k + 1])
        ins[j].append(k)
        words.append([k, k + 1])
        a.extend([r, r])
        b.extend([j, r])
    # Each extra word inserts a local loop in both charts.
    for j in range(extra):
        r, k = (old - 1 - j) % old, len(a)
        out[r].append(k)
        ins[r].append(k)
        words.append([k])
        a.append(r)
        b.append(r)
    return old, a, b, permutation(len(a), words), out, ins


def geometry(old, a, b, s, out, ins):
    n, m = len(out), len(s)
    rotation = permutation(
        2 * m,
        [[2 * i for i in x] + [2 * i + 1 for i in y[::-1]] for x, y in zip(out, ins)],
    )
    vertices, faces = [], []
    for rev in (False, True):
        flip = permutation(
            2 * m, [[2 * (s[i] if rev else i), 2 * i + 1] for i in range(m)]
        )
        sheets = components(rotation, flip)
        regions = cycles(compose(rotation, flip))
        assert 2 * len(sheets) == n - m + len(regions)
        vertices.append({i: (rev, j) for j, c in enumerate(sheets) for i in c})
        faces.append({i: (rev, j) for j, c in enumerate(regions) for i in c})
    nodes, pairs = [], []
    for z in range(n):
        nodes.append([2 * (m + z)] + [2 * i for i in out[z]])
        nodes.append([2 * (m + z) + 1] + [2 * i + 1 for i in ins[z][::-1]])
        if z >= old:
            pairs.extend([[2 * (m + z)], [2 * (m + z) + 1]])
        else:
            pairs.append([2 * (m + z), 2 * (m + z) + 1])
    for word in cycles(s):
        pairs.append([i for j in word for i in (2 * j, 2 * j + 1)])
    size = 2 * (n + m)
    r, p = permutation(size, nodes), permutation(size, pairs)
    assert chart(r, p) == (1, 2)
    roots = [2 * out[z][0] for z in range(old, n)]
    return vertices, faces, roots, r, p, rotation


def solve(group, data, first, second, extra):
    old, a, b, s, out, ins = data
    (va, vc), (fa, fc), roots, r, p, rotation = geometry(*data)
    n, m = len(out), len(a)
    rootslots = set(roots)
    g, k = [0] * n, [0] * n
    g[old - 1], k[old - 1] = first, second
    small = [
        [sum((a[i] == j) - (b[i] == j) for i in block) for j in range(old)]
        for block in cycles(s)
    ]
    assert abs(det(small[:old])) == len(cycles(s)[0]) // (old // 2)
    assert len(small) == old + len(extra)
    assert all(not any(row) for row in small[old:])
    for z in (g, k):
        for word in cycles(s):
            assert not group(*(u for i in word for u in (z[a[i]], group.back[z[b[i]]])))
    # First transport uses left multiplication, the second right.
    values, anchors = {}, []
    for anchor in [roots[0], *range(2 * m)]:
        if fa[anchor] in values:
            continue
        label = b[anchor // 2] if anchor % 2 else a[anchor // 2]
        middle = extra[len(anchors) - 1] if anchors else 0
        anchors.append(anchor)
        values[fa[anchor]] = group.back[g[label]], 0, middle
        while True:
            previous = len(values)
            for c in range(2 * m):
                label = b[c // 2] if c % 2 else a[c // 2]
                if fa[c] in values:
                    x, y, w = values[fa[c]]
                    v = group(g[label], x), group(y, group.back[k[label]]), w
                    assert values.setdefault(fc[c], v) == v
                if fc[c] in values:
                    x, y, w = values[fc[c]]
                    v = group(group.back[g[label]], x), group(y, k[label]), w
                    assert values.setdefault(fa[c], v) == v
            if len(values) == previous:
                break
    barred = [
        group(values[fc[c]][0], values[fc[c]][2], values[fa[c]][1])
        for c in range(2 * m)
    ]
    assert [barred[i] for i in anchors] == [0, *extra]
    left, right = {vc[roots[0]]: 0}, {}
    for _ in roots:
        for i in roots:
            if vc[i] in left:
                v = group.back[group(left[vc[i]], barred[i])]
                assert right.setdefault(va[i], v) == v
            if va[i] in right:
                v = group.back[group(barred[i], right[va[i]])]
                assert left.setdefault(vc[i], v) == v
    corners = [group(left[vc[i]], barred[i], right[va[i]]) for i in range(2 * m)]
    assert all(not corners[i] for i in rootslots)
    x = [None] * len(r)
    for i in range(2 * m):
        x[i] = group.back[corners[i]] if i % 2 else corners[i]
    for z in range(n):
        start = 2 * out[z][0] if out[z] else rotation[2 * ins[z][0] + 1]
        end = rotation[2 * out[z][-1]] if out[z] else 2 * ins[z][-1] + 1
        x[2 * (m + z)], x[2 * (m + z) + 1] = corners[end], group.back[corners[start]]
    powers = [0] * len(r)
    for orbit in cycles(p):
        j = orbit[0]
        powers[j] = len(orbit) // 2 if len(orbit) > 1 else int(j % 2 == 0)
    assert valid(group, r, p, x, powers)
    for i in range(m):
        j, l = 2 * i, 2 * i + 1
        la, lb = left[vc[j]], left[vc[l]]
        ra, rb = right[va[2 * s[i]]], right[va[l]]
        assert group(x[j], x[r[l]]) == group(
            la, g[a[i]], group.back[g[b[i]]], group.back[lb]
        )
        assert group(x[l], x[r[2 * s[i]]]) == group(
            group.back[rb], group.back[k[b[i]]], k[a[s[i]]], ra
        )
    return any(left.values()), any(right.values())


def main():
    group = Symmetric(5)
    traits = [False, False]
    for q in (1, 2, 3, 4, 5):
        choices = [(0, 0)]
        if q > 1:
            good = [i for i in range(120) if not group.power(i, q)]
            first, second = next(
                (i, j) for i in good for j in good if group(i, j) != group(j, i)
            )
            choices.extend([(first, 0), (0, second), (first, second)])
        for half in (1, 2, 3, 5):
            for shift in range(q):
                for extra in ([], [23], [31, 7, 45]):
                    data = build(half, q, shift, len(extra))
                    for first, second in choices:
                        test = solve(group, data, first, second, extra)
                        traits = [a or b for a, b in zip(traits, test)]
    assert all(traits)
    print(
        "Checked plane tree switches, multipliers on both sides and surplus free letters."
    )


if __name__ == "__main__":
    main()
