"""Check the independent second letters on the physical signed wheel."""

from itertools import permutations

from verify_adaptive_ribbon_cap_voltages import verify_flat
from verify_removed_exceptional_cycle import orbit_sets
from verify_rose_fibre_wheel import pairings, reduced
from verify_signed_wheel_meridians import prepare, short_curves
from verify_ternary_square_triangle_test import compose, inverse


def cut_data(p, q):
    c, weights, lengths, corner, rows = prepare(p, q, return_material=True)

    def letter(flag, position):
        if lengths[flag] == 0:
            return abs(weights[flag])
        if lengths[flag] == 2 and position == 1:
            return -abs(weights[flag])
        return 0

    bands = {}
    for row in rows:
        crossings = [((flag, position), sign * letter(flag, position))
                     for flag, position, sign in row if letter(flag, position)]
        assert not reduced(z for _, z in crossings)
        for x, y in pairings(crossings)[0]:
            bands[x], bands[y] = y, x

    keys = sorted(bands)
    index = {flag: i for i, flag in enumerate(keys)}
    ci = inverse(c)
    rotate = tuple(index[c[j] if letter(j, z) > 0 else ci[j], z] for j, z in keys)
    across = tuple(index[bands[k]] for k in keys)
    components = orbit_sets([rotate, across])
    assert len(components) == 2 * len(p)
    cells = [{v: i for i, component in enumerate(orbit_sets([perm])) for v in component}
             for perm in (rotate, across, compose(rotate, across))]
    palette = []
    for component in components:
        colours = {abs(letter(*keys[x])) for x in component}
        assert len(colours) == 1
        colour = colours.pop()
        assert [len({cell[x] for x in component}) for cell in cells] == [8, 12, 6]
        assert {letter(*keys[x]) for x in component} == {colour, -colour}
        palette.append(colour)
    assert sorted(palette) == list(range(1, 2*len(p)+1))

    flags = sorted(corner)
    index = {flag: j for j, flag in enumerate(flags)}
    partner = tuple(index[j, z, 1-t] for j, z, t in flags)
    step = tuple(index[c[j], z, t] for j, z, t in (corner[flag] for flag in flags))
    back = inverse(step)
    rotation = tuple(back[i] if f[-1] else step[i] for i, f in enumerate(flags))
    words = tuple(((1-2*t)*letter(j, z),) if letter(j, z) else () for j, z, t in flags)
    verify_flat(rotation, partner, words)
    return rotation, partner, words


def check_comparisons(p, q):
    rotation, partner, words = cut_data(p, q)
    names = {(j+1,):j for j in range(2*len(p))}
    choices = short_curves(rotation, partner, words, names, p, q)
    for (_, (i, j)), (_, path) in choices.items():
        hits = [z for x in path for z in words[x]]
        assert len(hits) == 2 and hits[0] * hits[1] < 0
        assert sorted(map(abs,hits)) == sorted([i+1,j+1])
    return [path for _, path in choices.values()]


def crossings(rotation, partner, curves):
    location = {}
    for component in orbit_sets([rotation]):
        root = min(component)
        s = root
        for j in range(len(component)):
            location[s] = root, j, len(component)
            s = rotation[s]
    busy = set()
    turns = {}
    crosses = 0
    for path in curves:
        for x, next_x in zip(path, path[1:] + path[:1]):
            assert min(x, partner[x]) not in busy
            busy.add(min(x, partner[x]))
            hub, a, n = location[partner[x]]
            hub2, b, _ = location[next_x]
            assert hub == hub2
            for c, d in turns.setdefault(hub, []):
                assert len({a,b,c,d}) == 4
                crosses += (0 < (c-a)%n < (b-a)%n) != (0 < (d-a)%n < (b-a)%n)
            turns[hub].append((a,b))
    return crosses


if __name__ == "__main__":
    for degree in range(1,5):
        for p in permutations(range(degree)):
            for q in permutations(range(degree)):
                cut_data(p,q)
        print(f"Degree {degree}: every pair has {2*degree} six-holed fibres")
    p = (5,4,6,0,2,7,3,1)
    n = len(p)
    q = tuple((p.index(i)-1)%n for i in range(n))
    rotation, partner, words = cut_data(p,q)
    choices = short_curves(rotation, partner, words, {(j+1,):j for j in range(2*n)},p,q)
    assert not crossings(rotation, partner, [path for _,path in choices.values()])
    check_comparisons(p,q)
    q = tuple((2*(p.index(i)//2) + (p.index(i)+1)%2 - 1)%n for i in range(n))
    rotation, partner, words = cut_data(p,q)
    choices = short_curves(rotation, partner, words, {(j+1,):j for j in range(2*n)},p,q)
    selected = [path for (size,(even,_)),(_,path) in choices.items()
                if size == 30*n or (even//2)%2]
    num = crossings(rotation,partner,selected)
    assert num == 2
    print(f"One eight-site interval presentation has {num} crossing pairs after the forest selection")
