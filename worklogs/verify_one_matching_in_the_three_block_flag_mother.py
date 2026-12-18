"""Trace the three coarse grades and both return words on subdivided native flags."""
from collections import Counter

from regina import engine as regina

from verify_flag_origami_realization import flag_matchings
from verify_wheel_registration_counts import compose, cycles, inverse


def restrict(row, support):
    sites = {v: i for i, v in enumerate(support)}
    return tuple(sites[row[v]] for v in support)


def verify(tri):
    n = tri.size()
    fine = regina.Triangulation3(tri)
    fine.subdivide()
    x, y, z = flag_matchings(fine)
    passed = 0
    for root in range(3):
        grades = {0: root}
        queue = [0]
        for i in queue:
            q = grades[i]
            for dest, new in ((x[i], (q+1) % 3), (y[i], q), (z[i], -q % 3)):
                if dest not in grades:
                    grades[dest] = new
                    queue.append(dest)
                assert grades[dest] == new
        assert len(queue) == 288*n
        support = sorted(i for i in queue if grades[i] == 0)
        assert len(support) == 96*n
        a = restrict(y, support)
        b = restrict(compose(inverse(x), compose(y,x)), support)
        t = restrict(z, support)
        x2 = compose(x, x)
        ab = restrict(compose(inverse(x2), compose(y, x2)), support)
        assert tuple(compose(a,b)) == tuple(compose(b,a)) == ab
        assert all(all(i != j for i,j in enumerate(row)) for row in (a,b,ab,t))
        u = compose(a,t)
        if set(map(len, cycles(u))) != {4}:
            continue
        v = compose(compose(b,t), compose(ab,t))
        expected = Counter({2: 12*n, 3: 16*n})
        for edge in tri.edges():
            expected[edge.degree()] += 4
        if Counter(map(len, cycles(v))) == expected:
            passed += 1
    assert passed
    print(f'Native input of size {n}: an octagonal model on {96*n} sites has the required peripheral cycles.')


if __name__ == '__main__':
    for t in (regina.Example3.threeSphere(), regina.Example3.lens(5,2),
              regina.Example3.simplicialSphere(), regina.Example3.threeTorus()):
        verify(t)
