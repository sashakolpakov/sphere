"""Trace the two-level words and build the literal tetrahedra and cyclic lifts."""

from regina import engine as regina

from verify_full_wreath_native_doubling import cycles


def terminal_paths(pairs, phases):
    sites = 2*len(pairs)
    cross = [None]*(3*sites)
    letter = [None]*sites
    for g, ((i,j),p) in enumerate(zip(pairs, phases),1):
        letter[i], letter[j] = g, -g
        for k in range(3):
            s, t = 3*i+k, 3*j+(p-k)%3
            cross[s], cross[t] = t, s

    def rail(t):
        j, s = divmod(t,3)
        assert s
        return 3*((j+(1 if s == 1 else -1)) % sites) + 3-s

    seen = set()
    matching = [None]*sites
    words = [None]*sites
    for i in range(sites):
        t = 3*i
        if t in seen:
            continue
        word = []
        while True:
            seen.update((t,cross[t]))
            word.append(letter[t//3])
            t = cross[t]
            if t % 3 == 0:
                break
            t = rail(t)
        j = t//3
        matching[i], matching[j] = j, i
        words[i], words[j] = word, [-k for k in reversed(word)]
    internal = []
    for s in range(3*sites):
        if s in seen:
            continue
        t = s
        word = []
        while t not in seen:
            seen.update((t,cross[t]))
            word.append(letter[t//3])
            t = rail(cross[t])
        assert t == s
        internal.append(word)
    return matching, words, internal


def triangulation(pairs, phases, matching, terminal, degree=1):
    sites = len(matching)
    t = regina.Triangulation3()
    tetra = t.newTetrahedra(sites*degree)
    for i in range(sites):
        for k in range(degree):
            tetra[sites*k+i].join(1, tetra[sites*k+(i+1)%sites], regina.Perm4(0,1))

    def glue(face, i, j, phase, jump):
        slots = (5-face,1,0)
        perm = list(range(4))
        for k, v in enumerate(slots):
            perm[v] = slots[(phase-k)%3]
        for k in range(degree):
            tetra[sites*k+i].join(face, tetra[sites*((k+jump)%degree)+j], regina.Perm4(*perm))

    for (i,j),phase in zip(pairs,phases):
        glue(2,i,j,phase,1)
    for i,j in enumerate(matching):
        if i < j:
            glue(3,i,j,0,sum(1 if a > 0 else -1 for a in terminal[i]))
    return t


if __name__ == '__main__':
    for n in range(2,21):
        pairs = [(i,i+n) for i in range(n)]
        phases = [1+i%2 for i in range(n)]
        matching, terminal, internal = terminal_paths(pairs,phases)
        assert sum(1 for _ in cycles([(i+1)%(2*n) for i in matching])) == n+1
        degree = 2+n%2
        base = triangulation(pairs,phases,matching,terminal)
        assert base.isConnected() and base.isValid() and base.isClosed() and base.isOrientable()
        group = base.group()
        group.simplify()
        assert group.countGenerators() == 1 and str(group.abelianisation()) == f'Z_{degree}'
        if n <= 10:
            lift = triangulation(pairs,phases,matching,terminal,degree)
            assert lift.size() == 2*n*degree and lift.isSphere()
        print(n, base.size(), degree)
    h,w,b = terminal_paths([(0,3),(1,4),(2,5)],(1,1,2))
    assert h == [3,2,1,0,5,4] and b == [[1,3]]
    assert (w[0],w[1],w[4]) == ([1,-2,1],[2,-3],[-2,3])
