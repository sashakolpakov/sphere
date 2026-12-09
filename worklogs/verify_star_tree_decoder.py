"""Recover the matching and directed rim forest from untyped native rows."""

from verify_paired_block_separator import first_return
from verify_sentinel_rho3_factorial_fibre import typed_rows
from verify_star_sentinel_two_page_schedule import matchings


def decode(rows):
    _, a, b, d = rows
    sites = [i for i in range(len(a)) if a[i] != i and b[i] != i
             and a[a[i]] == i and b[b[i]] == i]
    partner_port, incoming, auxiliary = {}, {}, {}
    for site in sites:
        x = d[a[site]]
        z = d[x]
        bar_x = a[x]
        w = a[bar_x]
        partner_port[bar_x] = site
        auxiliary[site] = z
        if d[site] != w:
            incoming[d[site]] = site
    matching = {i: partner_port[b[i]] for i in sites}
    successor = {i: incoming[a[z]] for i, z in auxiliary.items() if a[z] in incoming}
    return matching, successor


def check(m):
    checked = 0
    for pairs in matchings(list(range(m))):
        tau = list(range(m))
        for i, j in pairs:
            tau[i], tau[j] = j, i
        dead = 4*m+1
        kept = [i for i in range(8*m) if i != dead]
        ren = {value: pos for pos, value in enumerate(kept)}
        base = []
        for row in typed_rows(tau):
            restored = first_return(row, kept)
            base.append([ren[restored[i]] for i in kept])
        for mask in range(1 << (m-1)):
            rows = [p.copy() for p in base]
            surviving = {}
            for i in range(1, m):
                if mask & (1 << (i-1)):
                    left, right = ren[4*m+2*i+1], ren[6*m+i]
                    rows[1][left], rows[1][right] = rows[1][right], rows[1][left]
                else:
                    surviving[i] = (i+1) % m
            recovered, successor = decode(rows)
            assert recovered == dict(enumerate(tau))
            assert successor == surviving
            checked += 1
    return checked


if __name__ == "__main__":
    total = sum(check(m) for m in (2, 4, 6, 8))
    print(f"PASS: native incidence alone recovers the matching and surviving directed edges in all {total:,} tables")
