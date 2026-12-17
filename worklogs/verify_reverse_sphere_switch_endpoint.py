"""Check the exact monotone sphere test and the alternating affine witness."""

from itertools import permutations, product

from verify_growing_common_power_roots import (
    boundary_euler, compose, connected, cycles, inverse, native_table, orbit_names, relative,
)
from verify_face_tree_conjugate_packets import representatives


def labels(row):
    return {i: u for u, z in enumerate(cycles(row)) for i in z}


def join_labels(names, row):
    result = dict(names)
    for z in cycles(row):
        join = {result[i] for i in z}
        first = min(join)
        result = {i: first if part in join else part for i, part in result.items()}
    return result


def moves(rows, x, split):
    left, right = rows[(split+1) % 3], rows[(split+2) % 3]
    components = orbit_names(relative(left, right), relative(left, x))
    for z in cycles(relative(rows[split], x)):
        for h, i in enumerate(z):
            for j in z[:h]:
                if components[i] != components[j]:
                    y = list(x)
                    y[i], y[j] = y[j], y[i]
                    yield tuple(y)


def test_sector(rows, x, split, perms):
    reached = {x}
    queue = [x]
    for z in queue:
        for y in moves(rows, z, split):
            if y not in reached:
                queue.append(y)
                reached.add(y)
    u = relative(rows[split], x)
    left, right = rows[(split+1) % 3], rows[(split+2) % 3]
    components = orbit_names(relative(left, right), relative(left, x))
    before = len(set(components.values()))
    for tau in perms:
        r = len(x)-len(cycles(tau))
        joins = before-len(set(join_labels(components, tau).values()))
        splits = len(cycles(compose(u, tau)))-len(cycles(u))
        assert (compose(x, tau) in reached) == (r == joins == splits)
    return len(reached)


def closure(a, b, x):
    a_inv = inverse(a)
    names = [labels(p) for p in (a,b,relative(a,b))]
    remaining = set(range(len(a)))
    while remaining:
        for i in sorted(remaining):
            other = (x[i],x[i],a_inv[x[i]])
            if any(row[i] == row[j] for row,j in zip(names, other)):
                for row,j in zip(names, other):
                    keep, drop = row[i], row[j]
                    for s in row:
                        if row[s] == drop:
                            row[s] = keep
                remaining.remove(i)
                break
        else:
            break
    return sorted(remaining)


def verify_interpolants(a, b, x):
    import sympy
    d = len(x)
    blocks = cycles(x)
    # Domain basis e_i-e_root in each coarse part, and its two projections.
    basis = [(v,z[0]) for z in blocks for v in z[1:]]
    vs = sympy.zeros(d, len(basis))
    for col,(v,u) in enumerate(basis):
        vs[v,col],vs[u,col] = 1,-1
    sides = []
    for row in (a,b):
        by_site = labels(row)
        mat = sympy.zeros(len(cycles(row)), d)
        for i in range(d):
            mat[by_site[i],i] = 1
        sides.append(mat*vs)
    f = sides[0].col_join(sides[1])
    proj = sides[0].col_join(sympy.zeros(*sides[1].shape))
    t = (f.T*f).inv()*f.T*proj
    assert f*t == proj and t*t == t
    image = vs*t
    zero = (0,)*d
    columns = {i: tuple(image[:,j]) for j,(i,_) in enumerate(basis)}
    columns.update((z[0], zero) for z in blocks)
    choices = []
    for z in blocks:
        size = len(z)
        circle = tuple((i+1) % size for i in range(size))
        choices.append([q for q in permutations(range(size))
                        if len(cycles(q))+len(cycles(relative(q,circle))) == size+1])
    good = total = 0
    for selected in product(*choices):
        theta = list(range(d))
        for z,q in zip(blocks, selected):
            for i,v in enumerate(z):
                theta[v] = z[q[i]]
        theta = tuple(theta)
        fine = cycles(theta)
        # e_i-e_j generates V_Q for i,j in the same fine part.
        invariant = all(sum(columns[i][v]-columns[z[0]][v] for v in part) == 0
                        for z in fine for i in z[1:] for part in fine)
        rank = (len(fine) - len(set(orbit_names(a,theta).values()))
                - len(set(orbit_names(b,theta).values())) + 1)
        assert invariant == (rank == len(cycles(relative(a,b))) - 1)
        assert native_table(a,relative(theta,b),theta).isSphere() == invariant
        good += int(invariant)
        total += 1
    print(f"Affine interpolants={total} spheres={good}")


def affine_witness():
    m = 4
    def index(x,y):
        return m*(x % m)+y % m
    a = tuple(index(-y,x-y) for x,y in product(range(m),repeat=2))
    b = tuple(index(y-x+1,-x) for x,y in product(range(m),repeat=2))
    x = tuple(range(m*m))
    rows = (x,a,b)
    trace = [(2,9,12), (1,7,11), (2,2,9), (2,5,6), (1,7,14),
             (2,8,15), (1,1,2), (1,4,10), (1,1,13), (2,0,11)]
    prefix = [x]
    for split,i,j in trace:
        y = list(x)
        y[i],y[j] = y[j],y[i]
        assert tuple(y) in moves(rows,x,split)
        x = tuple(y)
        prefix.append(x)
    assert x == (7,13,1,3,10,6,5,14,15,2,4,0,9,12,11,8)
    assert native_table(a,relative(x,b),x).isSphere()
    residual = closure(a,b,x)
    assert len(residual) == 12
    print(f"Affine cone closure leaves sites {residual}")
    opposite = (x,a,b)
    for j in range(len(trace),0,-1):
        assert prefix[j-1] in moves(opposite, prefix[j], 3-trace[j-1][0])
    verify_interpolants(a,b,x)


if __name__ == "__main__":
    for d in range(1,5):
        ident = tuple(range(d))
        perms = list(permutations(ident))
        sectors = endpoints = 0
        for a,b in product(representatives(d),perms):
            rows = (ident,a,b)
            if not connected(a,b) or boundary_euler(rows) != 2:
                continue
            for x in perms:
                if not native_table(a,relative(x,b),x).isSphere():
                    continue
                for split in range(3):
                    endpoints += test_sector(rows,x,split,perms)
                    sectors += 1
        print(f"d={d} fixed-colour sectors={sectors} endpoints={endpoints}")
    affine_witness()
