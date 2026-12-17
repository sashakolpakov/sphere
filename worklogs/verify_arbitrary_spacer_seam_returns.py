"""Compress arbitrary rewiring of the four spacer terminals to permutation data."""

from collections import defaultdict
from random import Random

from verify_double_switch_seam_transfer import (
    BANK_ORDER, CENSUS, data, load_state, tile,
)
from verify_private_triple_height_ribbon import entries
from verify_primitive_fills_of_the_full_height_root import Components
from verify_reversing_cycle_registrations import cycles, inverse
from verify_simultaneous_mixed_height_squares import orbits


def count(p):
    return sum(1 for _ in cycles(p))


def seam_partitions():
    c, _, seams = data((0,), opened=True)
    return {mode: tile(c, seams, mode) for mode in CENSUS}


def terminal_counts(form, clock):
    (part, bits), interior = form
    h = len(clock)//4
    n = len(part)
    uf = Components(n*h)
    marked = set()
    for i in range(h):
        load_state(uf, n*i, part)
        marked.update(n*i+j for j, bit in enumerate(bits) if bit)
        for j in range(n//2):
            dest = clock[4*i+j%4]
            uf.unite(n*i+n//2+j, n*(dest//4) + j-j%4 + dest%4)
    return (h*interior[0]+len({uf.root(v) for v in range(n*h)}),
            h*interior[1]+len({uf.root(v) for v in marked}))


def native_height_segments():
    # Compute the true first exit from each incoming spacer seam in one
    # opened module. A positive step is slot xor 3 then ordinary successor.
    c, ix, seams = data((0,), opened=True)
    ci = inverse(c)
    n, total = len(ix), len(c)
    terms = {b: BANK_ORDER.index(name) for b, name in seams.items()}
    dart = {v: b for b, v in terms.items()}
    table = entries()
    skipped = set()
    for x in range(total):
        sq, site = divmod(x//4, n)
        sl = x%4
        if sq == 1 and site in (ix["R",1,0], ix["G",1,0]) and sl >= 2:
            sl = 5-sl
        if table[sq, sl][0] in (None, 3, 7):
            skipped.add(x)

    # The table phase at square 2 slot 1 is trivial; its label 10 at v
    # equals h_(v A), with A=D M^{-1}. Locate that true height at every site.
    source = list(ix)
    inv_m, d = {}, {}
    for site in source:
        role, j, f = site
        v = (("G", (j+2)%4, 0) if role == "G" else
             ("QRA"["AQR".index(role)], j, f))
        inv_m[v] = site
        if f:
            d[site] = ("RAQ"["AQR".index(role)], j, f)
        if role == "A" and not f:
            d[site] = site
    for j in (0, 1):
        orbit = [("Q",j,0), ("R",1-j,0), ("G",(j+3)%4,0), ("G",(2-j)%4,0)]
        d.update(zip(orbit, orbit[1:]+orbit[:1]))
    heights = {}
    for v, i in ix.items():
        addr = inv_m[d[v]]
        flag = 4*(2*n+i)+1
        heights[flag] = (*addr,-1)
        heights[total+flag] = (*addr,1)

    result = {}
    for bank in range(4):
        for side in (0, 1):
            for step in (-1, 1):
                t = 3 if side else 1
                x = dart[bank] if step == 1 else dart[bank]^t
                x = side*total+(c[x] if side else x)
                visited = []
                for _ in range(2*total):
                    if x in heights:
                        visited.append(heights[x])
                    if x%total in skipped:
                        x = (x+total)%(2*total)
                    layer, u = divmod(x,total)
                    t = 3 if layer else 1
                    z = u if layer else ci[u]
                    if z in terms:
                        dest = (terms[z],layer,-1)
                        break
                    if (z^t) in terms:
                        dest = (terms[z^t],layer,1)
                        break
                    x = layer*total+(c[z^t] if layer else z^t)
                else:
                    raise AssertionError("missing seam exit")
                result[bank,side,step] = dest, visited
    return result


def check_segments():
    seg = native_height_segments()
    for b in range(4):
        endpoint = 1-b//2
        if b%2 == 0:
            types = (("Q",1),("A",-1),("A",1),("R",-1))
        else:
            types = (("R",1),("Q",-1))
        expected = [(r,endpoint,2,s) for r,s in types]
        assert seg[b,0,1] == ((b^2,1,-1), expected)
        gg = (b+1)%4
        expected_g = [("G",gg,0,1), ("G",(gg+2)%4,0,-1)]
        assert seg[b,1,-1] == ((b^2,0,1), expected_g)
        assert seg[b,0,-1] == ((b,0,-1), [])
        assert seg[b,1,1] == ((b,1,1), [])


def check_counts():
    compressed = seam_partitions()
    expected_blocks = {
        "c1": [(0,4)], "c3": [(0,), (4,)],
        "f1": [(0,8), (4,12)], "f3": [(0,4), (8,12)],
        "joint": [(0,16), (4,10,14,20,26,30)],
        "face": [(0,16), (4,14), (8,24), (20,30)],
    }
    for mode, (state, _) in compressed.items():
        ids, _ = state
        classes = defaultdict(list)
        for j, which in enumerate(ids):
            classes[which].append(j)
        # The other three bank copies act by bitwise xor on terminals;
        # xor commutes with M(b)=b xor 2.
        assert {tuple(cl) for cl in classes.values()} == {
            tuple(sorted(z^bank for z in block)) for block in expected_blocks[mode]
            for bank in range(4)}

    rng = Random(491)
    for h in (1, 2, 4, 7, 10):
        for _ in range(5):
            clock = rng.sample(range(4*h),4*h)
            conjugate = [clock[i^2]^2 for i in range(4*h)]
            ki = inverse(clock)
            faces = [clock[ki[i^2]^2] for i in range(4*h)]
            k, b, j = count(clock), len(orbits(clock,conjugate)[1]), count(faces)
            result = {name: terminal_counts(form,clock) for name,form in compressed.items()}
            assert result["c1"] == (292*h+k,292*h+k)
            assert result["c3"] == (308*h,308*h)
            assert result["f1"] == (298*h+2*k,292*h+k)
            assert result["f3"] == (330*h,308*h)
            assert result["joint"][1] == 22*h+b and result["face"][1] == 78*h+k+j


if __name__ == "__main__":
    check_counts()
    check_segments()
    print("Verified six seam partitions, 25 direct gluings, and 16 signed height exits.")
