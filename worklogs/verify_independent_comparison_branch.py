"""Independent-anchor extensions, checked on the raw rotation permutations."""

from itertools import permutations

from verify_positive_tree_branch_extension import cycles, inverse, product, word_rows


def extension(p, s, r, source, t, u):
    e, f = len(p), len(p) + 1
    orig_face = product(s, p)
    pnew = list(p) + [e, f]
    pnew[source], pnew[f], pnew[e] = f, e, p[source]
    face = list(orig_face) + [e, f]
    face[t], face[f], face[u], face[e] = f, orig_face[u], e, orig_face[t]
    rnew = r + (f, e)
    return tuple(pnew), product(face, inverse(pnew)), rnew


def system_rows(p, s, r):
    face = product(s, p)
    return p, product(r, face), face, product(r, p)


def arc(perm, t, u):
    out = [perm[t]]
    while out[-1] != u:
        assert out[-1] != t
        out.append(perm[out[-1]])
    return out


def check_extension(p, s, r, source, t, u, killed):
    e = len(p)
    pn, sn, rn = extension(p, s, r, source, t, u)
    assert len(cycles(product(rn, sn))) == 1
    assert len(cycles(sn)) + len(cycles(rn)) == len(pn) + 1
    old_words = [() if i in killed else (i + 1,) for i in range(e)]
    new_words = old_words + [(), ()]
    for before, after in zip(system_rows(p, s, r), system_rows(pn, sn, rn)):
        assert word_rows(before, old_words) == word_rows(after, new_words)


def check_pivot_gates():
    local = remote = 0
    for n in range(3, 6):
        clock = tuple((i + 1) % n for i in range(n))
        perms = list(permutations(range(n)))
        for s in perms:
            r = product(clock, inverse(s))
            if len(cycles(s)) + len(cycles(r)) != n + 1:
                continue
            for p in perms:
                pinv = inverse(p)
                face = product(s, p)
                for row in cycles(s):
                    for a, b in permutations(row, 2):
                        source, t = pinv[a], pinv[b]
                        u = face[t]
                        if p[u] == u and len({source, t, u}) == 3:
                            check_extension(p, s, r, source, t, u, {u})
                            local += 1
                        if p == inverse(r):
                            for u in arc(face, t, source)[:-1]:
                                check_extension(p, s, r, source, t, u, set(arc(face, t, u)))
                                remote += 1
    return local, remote


if __name__ == "__main__":
    print("Verified local and contour pivot gates:", *check_pivot_gates())
