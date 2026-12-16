"""Compile the actual post-slide interval rows using one definition per used outside run."""

from collections import defaultdict
from random import Random

from verify_complementary_register_slides import sweep
from verify_renewed_register_cells import check, restricted_orders


def compile_ranges(data, visits, interval_rows, owner, split):
    g = max(visits)+1
    prior_defs = len(data.definitions)
    total_before = sum(map(len, data.rows))
    raw = {}
    tokens = {}
    for t, h in interval_rows.items():
        row = data.rows[h]
        raw[h] = [data.names[x] for x in row]
        cells = defaultdict(list)
        for s in row[:-1]:
            cells[owner[data.names[s]]].append(s)
        lo, hi = sorted(visits[t-1:t+1])
        assert list(cells) == list(range(lo+1,hi))
        for i, sites in cells.items():
            tokens[h,i,i+1] = sites

    nodes = used_runs = path_length = 0

    def visit(lo, hi):
        nonlocal nodes, used_runs, path_length
        nodes += 1
        cut = split(lo,hi) if hi-lo > 1 else None
        if cut is not None:
            assert lo < cut < hi
            visit(lo,cut)
            visit(cut,hi)
        crossings = sum((lo <= j < hi) != (lo <= k < hi) for j,k in zip(visits,visits[1:]))
        path_length += crossings
        copies = []
        runs = 0

        def close():
            nonlocal runs
            if copies:
                added = data.replace(copies)  # checks identities and native adjacency in all rotations
                for (h,_),s in zip(copies,added,strict=True):
                    tokens[h,lo,hi] = [s]
                copies.clear()
                runs += 1

        for t in range(len(visits)-1,0,-1):
            a,b = visits[t-1:t+1]
            if lo <= a < hi or lo <= b < hi:
                close()
            elif min(a,b) < lo and hi <= max(a,b):
                h = interval_rows[t]
                sites = (tokens[h,lo,hi] if cut is None else
                         tokens[h,lo,cut]+tokens[h,cut,hi])
                copies.append((h,sites))
        close()
        assert runs <= crossings+1
        used_runs += runs

    visit(0,g)
    assert nodes == 2*g-1 and used_runs <= nodes+path_length
    references = sum(len(data.rows[h])-1 for h in raw)
    assert references <= path_length

    expansions = {}
    for word, representative, _ in data.definitions[prior_defs:]:
        assert len(word) <= 3
        expansions[representative] = [x for a in word for x in expansions.get(a,[a])]
    for h, original in raw.items():
        assert [x for s in data.rows[h] for x in expansions.get(data.names[s],[data.names[s]])] == original
    raw_interiors = sum(len(row)-1 for row in raw.values())
    total_after = sum(map(len, data.rows))
    assert total_after <= total_before - raw_interiors + references + 6*used_runs
    return raw_interiors, used_runs, references, path_length, total_after


def run(order, split):
    measurements = []

    def transform(*args):
        measurements.append(compile_ranges(*args,split))

    def compiler(*args):
        return sweep(*args, 'linear', transform)

    check(tuple(order), simplify=False, compile_ranges=True, compiler=compiler)
    return measurements[0]


if __name__ == '__main__':
    middle = lambda a,b: (a+b)//2
    right_comb = lambda a,b: a+1
    count = 0
    for g,b in [(2,3),(3,2),(3,3),(4,2)]:
        for order in restricted_orders(g,b):
            for shape in (middle,right_comb):
                run(order,shape)
                count += 1
    print(f'{count} physical range compilations with two tree shapes')
    rng = Random(418)
    for g in (12,24,48):
        linear = list(range(g))*3
        shuffled = linear.copy()
        rng.shuffle(shuffled)
        repeated = [i for i in range(g) for _ in range(4)]
        for name,order in [('linear',linear),('repeated',repeated),('shuffled',shuffled)]:
            print(name,g,run(order,middle),flush=True)
