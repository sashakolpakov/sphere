"""Check the common cap for pair returns in full-root order."""
from random import Random
from itertools import permutations
from verify_reversing_cycle_registrations import cycles
from verify_primitive_ribbon_fillings import freely_reduce, inverse_word
from verify_adaptive_ribbon_cap_voltages import sew, verify_flat
from verify_half_turn_gates_in_ordered_chunks import half_turn_gates, chunk_clocks
from verify_two_matching_batches_on_paired_prisms import cap_batch
from cut_registered_corner_ribbon import cut_normal_ribbon

def prepare(order):
    """Return the unsewn pair returns and their two-strip branches to the P cap."""
    k = len(order)
    l = 2
    h = k * l
    porder = [j * l + v for v in (0, 1) for j in order]
    P = [None] * h
    for i, j in zip(porder, porder[1:] + porder[:1]):
        P[i] = j
    A = [i ^ 1 for i in range(h)]
    B = chunk_clocks((tuple(range(h)), A, P))
    F, Q, names, p, upper, lower, rr = half_turn_gates(B, 3, False)
    omit = [i for i, o in enumerate(rr) if o[0] % 2 and o[0] // 2 % 3 == 2]
    fill = [i for i in range(len(rr)) if i not in omit]
    ii = {j: i for i, j in enumerate(fill)}
    oi = {j: i for i, j in enumerate(omit)}
    pp = {v: j for j, v in enumerate(p)}
    pr = {v: j for j, v in enumerate(B)}

    def val(i):
        j, r = divmod(i, 3)
        if r == 0:
            return ()
        if r == 1:
            return (j + 1,) if j % 2 else ()
        return (h + j + 1,) if j else ()
    dx = [freely_reduce((*inverse_word(val(pr[i])), *val(i)), int.__neg__) for i in range(len(B))]
    ww = []
    for side, t, sign, role in names:
        if role != 'e':
            ww.append(())
            continue
        i, v = divmod(t, 2)
        v0 = dx[i] if not v else inverse_word(dx[pp[i]])
        ww.append(v0 if sign == 1 else inverse_word(v0))
    f, q, w, H = cap_batch(F, Q, ww, upper + [lower[i] for i in fill])
    old = {v: i for i, v in enumerate(H) if isinstance(v, int)}
    orows = [tuple((old[v] for v in lower[i])) for i in omit]
    sf, sq, sw, Sh = cap_batch(f, q, w, orows)
    D = list(cycles(sf))
    own = {x: i for i, d in enumerate(D) for x in d}
    where = {t: (j, k) for j, c in enumerate(rr) for k, t in enumerate(c)}
    pcaps = {tag[:3]: i for i, tag in enumerate(H) if isinstance(tag, tuple) and tag[-1] == 1}
    ocaps = {tag[:3]: i for i, tag in enumerate(Sh) if isinstance(tag, tuple) and tag[-1] == 1}
    copies = {old: i for i, old in enumerate(Sh) if isinstance(old, int)}
    brs = []
    for x in porder[:k]:
        i = 3 * x + 2
        ro, rk = where[2 * i + 1]
        re, ek = where[2 * i]
        start = ocaps[oi[ro], 2 * rk, 1]
        med0 = pcaps[len(upper) + ii[re], 2 * ek + 1, 0]
        med = copies[med0]
        choose = []
        for y in D[own[sq[start]]]:
            if not isinstance(Sh[y], int) or not isinstance(H[Sh[y]], int):
                continue
            nm = names[H[Sh[y]]]
            if nm[0] != 'N' or nm[1] != 2 * i or own[sq[y]] != own[sq[med]]:
                continue
            choose.append(Sh[y])
        y0, = choose
        path = (med0, q[y0])
        ld = orows[oi[ro]]
        after = 2 * rk + 1
        forward = ld[after:] + ld[:after]
        rev = tuple((q[v] for v in reversed(forward)))
        brs.append((x, path, forward, rev))
    return (f, q, w, H, brs, order, names)

def aggregate_cap(order):
    """Sew the exterior contour in P order and return its old dart provenance."""
    f, q, w, H, branches, order, names = prepare(order)
    mark = {v for x, t, *_ in branches for e in t for v in (e, q[e])}
    fst = []
    last = []
    src = []
    for i in range(len(f)):
        fst.append(len(src))
        src.append(i)
        if i in mark:
            src.append(i)
        last.append(len(src) - 1)
    ff = [None] * len(src)
    qq = [None] * len(src)
    for i in range(len(f)):
        if i in mark:
            ff[fst[i]] = last[i]
        ff[last[i]] = fst[f[i]]
        qq[fst[i]], qq[last[i]] = (last[q[i]], fst[q[i]])
    signs = [1 if x < y else -1 for x, y in enumerate(qq)]
    D = list(cycles(f))
    gf = next((d for d in D if branches[0][1][0] in d))
    pos = {z: i for i, z in enumerate(gf)}
    lin = sorted(branches, key=lambda br: pos[br[1][0]])
    ds = []
    for _, path, forward, _ in lin:
        ds.extend((fst[v] for v in path))
        ds.extend((fst[v] for v in forward))
        ds.extend((fst[q[v]] for v in reversed(path)))
    assert len(ds) == 8 * len(branches)
    cut_normal_ribbon(ff, qq, signs, [ds])
    W = tuple((w[i] for i in src))
    word = freely_reduce((x for v in ds for x in W[v]), int.__neg__)
    assert not word
    F, Q, W, S = sew(ff, qq, W, ds)
    verify_flat(F, Q, W)
    return (F, Q, W, ds, src, S, H, branches, names)
if __name__ == '__main__':
    for k in range(2, 5):
        for order in permutations(range(k)):
            aggregate_cap(list(order))
    aggregate_cap(Random(21).sample(range(8), 8))
    print('Checked the one P-ordered perimeter, its empty word, and both actual cap sides.')
