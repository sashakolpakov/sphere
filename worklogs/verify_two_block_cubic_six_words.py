"""Check the six parity-kernel returns against the degree-24 parent."""

from itertools import permutations, product
from random import Random

from regina import engine as regina
from verify_cubic_prism_sphere_actions import components, original_group
from verify_fourth_involution_rank_repair import ACTIVE, parent_drill
from verify_mixed_face_port_maps import inverse
from verify_six_sheet_three_page_returns import cycles, path

SIX = ("x", "y", "xzXZ", "yzYZ", "xYz", "XyZ")


def filled_group(images, words):
    n = len(next(iter(images.values())))
    forest = list(range(n))
    labels = {}

    def root(i):
        while forest[i] != i:
            i = forest[i]
        return i

    count = 0
    for symbol, p in images.items():
        names = []
        for i, j in enumerate(p):
            u, v = root(i), root(j)
            if u == v:
                count += 1
                names.append(count)
            else:
                forest[u] = v
                names.append(0)
        labels[symbol] = names
    group = regina.GroupPresentation(count)
    steps = {**images, **{s.upper(): inverse(p) for s, p in images.items()}}
    for word in words:
        for orbit in cycles(path(*(steps[s] for s in word))):
            relation = regina.GroupExpression()
            for i in orbit:
                for s in word:
                    j = steps[s][i]
                    name = labels[s.lower()][i if s.islower() else j]
                    if name:
                        relation.addTermLast(name-1, 1 if s.islower() else -1)
                    i = j
            group.addRelation(relation)
    return group


def cubic_action(columns, setup):
    p, q, edge_words = setup
    n = len(columns[0])
    ops = dict(zip(ACTIVE, columns))
    images = []
    for k in range(len(p)):
        voltage = tuple(range(n))
        for s in edge_words[k+1]:
            if abs(s) in ops:
                voltage = path(voltage, ops[abs(s)])
        images.extend(n*q[k]+j for j in voltage)
    return tuple(n*p[k]+j for k in range(len(p)) for j in range(n)), tuple(images)


def cross(p):
    n = len(p)
    return tuple(n+j for j in p) + tuple(inverse(p))


def compare(first, second):
    assert first.abelianisation() == second.abelianisation()
    first.simplify()
    second.simplify()
    assert (first.countGenerators() == 0) == (second.countGenerators() == 0)


def clock_test():
    checked = nontrivial = 0
    for n in range(1, 5):
        unit = tuple(range(n))
        stock = tuple(permutations(range(n)))
        involutions = [p for p in stock if path(p, p) == unit]
        for x, y in product(involutions, repeat=2):
            p = path(x, y)
            for z in stock:
                t = path(p, z)
                other = path(p, inverse(z))
                if (path(t, t) != unit or path(other, other) != unit or
                        not components((x, y, z))):
                    continue
                phi = path(p, p)
                blocks = list(cycles(phi))
                assert len({len(part) for part in blocks}) == 1
                number = {i: j for j, part in enumerate(blocks) for i in part}
                induced = {}
                for key, perm in {"x": x, "y": y, "t": t}.items():
                    assert path(perm, phi, perm) == inverse(phi)
                    induced[key] = tuple(number[perm[part[0]]] for part in blocks)
                for key, perm in (("x", x), ("y", y)):
                    downstairs = path(induced[key], induced["t"], induced[key], induced["t"])
                    pp = path(induced["x"], induced["y"])
                    comm = path(perm, z, inverse(perm), inverse(z))
                    assert tuple(number[comm[part[0]]] for part in blocks) == path(pp, downstairs, pp)
                surface = filled_group(induced, ("x", "y", "t", "xy", "xt", "yt"))
                native = filled_group({"x": x, "y": y, "z": z}, SIX)
                assert native.abelianisation().rank() >= surface.abelianisation().rank()
                checked += 1
                nontrivial += phi != unit
    assert nontrivial
    print(checked, "transitive all-involution clock quotients;", nontrivial, "with nontrivial clocks.")


def main():
    clock_test()
    setup = parent_drill()
    rng = Random(62147)
    tested = 0
    for n in range(1, 7):
        unit = tuple(range(n))
        stock = tuple(permutations(range(n)))
        samples = product(stock, repeat=3) if n <= 3 else (
            tuple(rng.choice(stock) for _ in range(3)) for _ in range(42))
        for x, y, z in samples:
            if not components((x, y, z)):
                continue
            cols = tuple(cross(p) for p in (x, unit, y, z))
            raw = original_group(*cubic_action(cols, setup))
            compare(filled_group({"x": x, "y": y, "z": z}, SIX), raw)
            tested += 1
        for _ in range(20):
            x, y = (rng.choice(stock) for _ in range(2))
            if components((x, y)):
                z = path(y, inverse(x))
                compare(filled_group({"x": x, "y": y, "z": z}, SIX),
                        filled_group({"x": x, "y": y}, ("x", "y", "xyXY")))
    print(tested, "transitive triples compare with the original cubic action; single-puncture specializations checked.")


if __name__ == "__main__":
    main()
