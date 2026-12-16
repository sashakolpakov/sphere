"""Check the moving-dimer lift for all small minimum-length factorizations."""
from itertools import permutations, product

from verify_full_wreath_native_doubling import compose, cycles, inverse
from verify_sector_interval_splices import components, sphere


def joined_base(pieces):
    sites = 4*pieces
    rim, left, q = [list(range(sites)) for _ in range(3)]
    anchor_shift = list(range(sites))
    for j in range(pieces):
        start = 4*j
        for table, component in ((rim,(1,2,3,0)), (left,(0,2,3,1)), (q,(2,1,0,3))):
            table[start:start+4] = [start+i for i in component]
        anchor_shift[start+3] = 4*((j+1)%pieces)+3
    return tuple(compose(p,anchor_shift) for p in (rim,left,q))


def lift_and_check(base, factors):
    r, left, q = base
    m = len(factors[0])
    sheets = tuple(range(m))
    g = tuple(v for u in factors for v in (u,inverse(u),u,sheets))
    rim = tuple(r[i]*m+g[r[i]][j] for i in range(len(r)) for j in sheets)
    lifted_left, lifted_q = (
        tuple(p[i]*m+j for i in range(len(r)) for j in sheets) for p in (left,q)
    )
    assert len(list(cycles(rim))) == 1
    assert sphere(rim, lifted_left, lifted_q)
    # Native connectivity on every sheet and the common fibre labels of the
    # transitive unchanged substrate recover all site voltages.
    substrate, count = components(lifted_left,lifted_q)
    assert count == m and all(substrate[i*m:(i+1)*m] == list(sheets) for i in range(len(r)))
    for j,u in enumerate(factors):
        previous = 4*j+1  # Its successor is dimer site 2.
        assert tuple(substrate[rim[previous*m+s]] for s in sheets) == u


def check(pieces,m):
    base = joined_base(pieces)
    assert components(*base[1:])[1] == 1 and sphere(*base)
    target = tuple((i+1)%m for i in range(m))
    stock = tuple(permutations(range(m)))
    length = {u:m-len(list(cycles(u))) for u in stock}
    tested = 0
    # Fix the rim product; choosing the first factors then determines the last.
    for prefix in product(stock,repeat=pieces-1):
        if sum(length[u] for u in prefix) > m-1:
            continue
        partial = tuple(range(m))
        for u in prefix:
            partial = compose(u,partial)
        last = compose(target,inverse(partial))
        if length[last]+sum(length[u] for u in prefix) != m-1:
            continue
        lift_and_check(base,(*prefix,last))
        tested += 1
    print(f'{pieces} components, degree {m}: {tested} rooted factor records')
    return tested


if __name__ == '__main__':
    for sheet_count in range(2,6):
        check(2,sheet_count)
    for sheet_count in range(2,5):
        check(3,sheet_count)
