#!/usr/bin/env python3
"""Standalone verifier for bounded-return homology-cut row seeds and persistent decoding.

Checks:
1. Exhaustive classification of all 2-flag and 4-flag 01-column patterns relative
   to a closed row set K under persistent-word cancellation and odd-run forcing:
   - Every column with nonzero signed sum on K admits a (1, >=2) or (2, >=3) step;
   - When no (1, >=2) step exists, every column with D_U(., c) != 0 is either a
     Type-3 column (1 slot in K, 3 distinct rows in U) or a Type-4 column (4 distinct
     rows in U).
2. Full unnamed order-free persistent-jump + parenthesis round-trip decoding
   (from persistent-word-cancellation-row-code.md) with r <= floor(2k/3) seeds (k >= 2)
   and r <= floor((2k+1)/3) seeds (all k >= 1), asserting active non-empty within-row
   jump tables, across:
   - Random dipole-expanded normalized S^3 crystallizations;
   - Normalized #^t RP^3 rational homology 3-spheres (t = 1..5, rank_Q = k - 1,
     rank_F2 = k - 1 - t);
   - Both colour-pair orientations of the explicit 22t-flag normalized stopping-set
     sphere chain from compulsory-row-seeds-in-native-sphere-charts.md (t = 1..5),
     also confirming all t disjoint 4-row bridgeless stopping sets for the
     two-channel planar band decoder.
3. Explicit bounded-return incidence barriers:
   - The k = 5m K_5-circulant hub-ring family (rank_Q = rank_F2 = 5m - 1) requiring
     at least 2m + 1 = (2/5)k + 1 seeds;
   - The k = 13 four-partite transversal closed state (|K| = 1, |U| = 12, m_3 = 4,
     m_4 = 9, rank_Q = rank_F2 = 12) where 1, 2, and 3 additional seeds register at
     most 1, 3, and 4 new rows respectively.
"""

from fractions import Fraction
import itertools
import random

try:
    import regina  # type: ignore
except ImportError:
    regina = None


# ---------------------------------------------------------------------------
# Exact linear algebra over F_2 and Q
# ---------------------------------------------------------------------------

def rank_f2(mat, nrows, ncols):
    basis = {}
    for r in range(nrows):
        x = 0
        for c in range(ncols):
            if mat[r][c] & 1:
                x |= 1 << c
        while x:
            b = x.bit_length() - 1
            if b in basis:
                x ^= basis[b]
            else:
                basis[b] = x
                break
    return len(basis)


def rank_q(mat, nrows, ncols):
    a = [[Fraction(mat[r][c]) for c in range(ncols)] for r in range(nrows)]
    piv = 0
    for c in range(ncols):
        sel = None
        for r in range(piv, nrows):
            if a[r][c] != 0:
                sel = r
                break
        if sel is None:
            continue
        a[piv], a[sel] = a[sel], a[piv]
        inv = Fraction(1, a[piv][c])
        for j in range(c, ncols):
            a[piv][j] *= inv
        for r in range(nrows):
            if r != piv and a[r][c] != 0:
                f = a[r][c]
                for j in range(c, ncols):
                    a[r][j] -= f * a[piv][j]
        piv += 1
    return piv


def col_to_dvec(col, k):
    v = [0] * k
    for i, r in enumerate(col):
        v[r] += 1 if i % 2 == 0 else -1
    return v


# ---------------------------------------------------------------------------
# Abstract persistent-cancellation + odd-run closure on cyclic 01-words
# ---------------------------------------------------------------------------

def forced_by_column(col, known):
    n = len(col)
    items = tuple((col[i], 1 if i % 2 == 0 else -1) for i in range(n))
    seen = {items}
    stack = [items]
    forced = set()
    while stack:
        cur = stack.pop()
        m = len(cur)
        unk = [idx for idx, (r, _) in enumerate(cur) if r not in known]
        if not unk:
            continue
        if len(unk) == 1:
            forced.add(cur[unk[0]][0])
            continue
        nu = len(unk)
        for j in range(nu):
            p1 = unk[j]
            p2 = unk[(j + 1) % nu]
            if ((p2 - p1 - 1) % m) % 2 == 1 and cur[p1][0] == cur[p2][0]:
                forced.add(cur[p1][0])
        for j in range(nu):
            p1 = unk[j]
            p2 = unk[(j + 1) % nu]
            if p1 != p2:
                r1, s1 = cur[p1]
                r2, s2 = cur[p2]
                if r1 == r2 and s1 == -s2:
                    kill = set()
                    idx = p1
                    while True:
                        kill.add(idx)
                        if idx == p2:
                            break
                        idx = (idx + 1) % m
                    nxt = tuple(cur[idx] for idx in range(m) if idx not in kill)
                    if nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
    return forced


def closure(cols, seeds):
    known = set(seeds)
    changed = True
    while changed:
        changed = False
        for col in cols:
            for t in forced_by_column(col, known):
                if t not in known:
                    known.add(t)
                    changed = True
    return known


def exact_min_seeds(cols, k):
    target = set(range(k))
    for r in range(1, k + 1):
        for sub in itertools.combinations(range(k), r):
            if closure(cols, sub) == target:
                return r, sub
    return k, tuple(range(k))


# ---------------------------------------------------------------------------
# 1. Exhaustive 2/4-slot closed-column check
# ---------------------------------------------------------------------------

def verify_closed_column_dichotomy():
    known = {0, 1}
    alphabet = (0, 1, 2, 3, 4, 5)
    for length in (2, 4):
        for col in itertools.product(alphabet, repeat=length):
            d = {}
            for i, r in enumerate(col):
                d[r] = d.get(r, 0) + (1 if i % 2 == 0 else -1)
            if all(v == 0 for v in d.values()):
                continue
            if forced_by_column(col, known):
                continue  # not closed at `known`

            u_rows = sorted({r for r in col if r not in known})
            sum_k = sum(v for r, v in d.items() if r in known)
            supp_u = [r for r, v in d.items() if r not in known and v != 0]

            # Check Theorem 1(a): if sum_{r in K} D_{r,c} != 0, col yields (1,>=2) or (2,>=3).
            if sum_k != 0:
                ok_1 = any(len(closure([col], known | {u}) - known) >= 2 for u in u_rows)
                ok_2 = any(
                    len(closure([col], known | {u1, u2}) - known) >= 3
                    for u1, u2 in itertools.combinations(u_rows, 2)
                )
                assert ok_1 or ok_2, f"Homology-cut witness failed on {col}"

            # Check Theorem 2(a): if no 1-seed move on `col` gives gain >= 2 and D_U != 0,
            # then `col` is Type 3 (1 in K, 3 distinct in U) or Type 4 (0 in K, 4 distinct in U).
            has_1_for_2 = any(len(closure([col], known | {u}) - known) >= 2 for u in u_rows)
            if not has_1_for_2 and supp_u:
                assert length == 4
                k_count = sum(1 for r in col if r in known)
                u_count = sum(1 for r in col if r not in known)
                assert (k_count, u_count, len(u_rows)) in ((1, 3, 3), (0, 4, 4)), (
                    f"Unexpected non-(1,2) active column {col}"
                )


# ---------------------------------------------------------------------------
# Crystallization helpers and manifold builders
# ---------------------------------------------------------------------------

def components(table, colours):
    labels, parts = {}, []
    for start in sorted(table):
        if start in labels:
            continue
        part = set()
        stack = [start]
        labels[start] = len(parts)
        while stack:
            x = stack.pop()
            part.add(x)
            for colour in colours:
                y = table[x][colour]
                if y not in labels:
                    labels[y] = len(parts)
                    stack.append(y)
        parts.append(part)
    return labels, parts


def ordered_cycle(table, start, c_0_to_1, c_1_to_0, signs):
    if signs[start] == 1:
        start = table[start][c_1_to_0]
    assert signs[start] == 0
    cyc = []
    cur = start
    while True:
        cyc.append(cur)
        nxt = table[cur][c_0_to_1]
        assert signs[nxt] == 1
        cyc.append(nxt)
        cur = table[nxt][c_1_to_0]
        if cur == start:
            break
    return cyc


def verify_contracted_manifold_chart(table, signs):
    n = len(table)
    assert n % 2 == 0
    for x, mates in table.items():
        assert len(mates) == 4
        for c, y in enumerate(mates):
            assert x != y and table[y][c] == x and signs[x] != signs[y]
    for omitted in range(4):
        triple = tuple(c for c in range(4) if c != omitted)
        assert len(components(table, triple)[1]) == 1
        returns = sum(
            len(components(table, pair)[1]) for pair in itertools.combinations(triple, 2)
        )
        assert returns - n // 2 == 2


def insert_reverse_dipole(table, signs, pair_colours, cut_e1, cut_e2):
    p0, p1 = pair_colours
    u1, v1, q0 = cut_e1
    u2, v2, q1 = cut_e2
    assert q0 != q1
    assert table[u1][q0] == v1 and table[v1][q0] == u1
    assert table[u2][q1] == v2 and table[v2][q1] == u2
    assert signs[u1] == signs[u2] and signs[v1] == signs[v2] and signs[u1] != signs[v1]

    x = max(table) + 1
    y = x + 1
    signs[x] = 1 - signs[u1]
    signs[y] = 1 - signs[v1]
    table[x] = [None] * 4
    table[y] = [None] * 4
    table[x][p0] = y
    table[x][p1] = y
    table[y][p0] = x
    table[y][p1] = x
    table[x][q0] = u1
    table[u1][q0] = x
    table[x][q1] = u2
    table[u2][q1] = x
    table[y][q0] = v1
    table[v1][q0] = y
    table[y][q1] = v2
    table[v2][q1] = y
    return x, y


def normalize_crystallization(table, signs):
    tab = {k: list(v) for k, v in table.items()}
    sgn = dict(signs)
    while True:
        _, parts23 = components(tab, (2, 3))
        long_rows = [p for p in parts23 if len(p) > 4]
        if not long_rows:
            break
        cyc = ordered_cycle(tab, min(long_rows[0]), 2, 3, sgn)
        insert_reverse_dipole(tab, sgn, (0, 1), (cyc[0], cyc[-1], 3), (cyc[2], cyc[3], 2))
    while True:
        _, parts01 = components(tab, (0, 1))
        long_cols = [p for p in parts01 if len(p) > 4]
        if not long_cols:
            break
        cyc = ordered_cycle(tab, min(long_cols[0]), 0, 1, sgn)
        insert_reverse_dipole(tab, sgn, (2, 3), (cyc[0], cyc[-1], 1), (cyc[2], cyc[3], 0))
    return tab, sgn


def build_rp3_crystallization():
    c0 = {0: 5, 5: 0, 2: 7, 7: 2, 4: 1, 1: 4, 6: 3, 3: 6}
    c1 = {0: 7, 7: 0, 2: 5, 5: 2, 4: 3, 3: 4, 6: 1, 1: 6}
    c2 = {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4, 6: 7, 7: 6}
    c3 = {1: 2, 2: 1, 3: 0, 0: 3, 5: 6, 6: 5, 7: 4, 4: 7}
    table = {i: [c0[i], c1[i], c2[i], c3[i]] for i in range(8)}
    signs = {i: i % 2 for i in range(8)}
    return table, signs


def connected_sum(tab1, sgn1, tab2, sgn2):
    off = max(tab1) + 10
    tab = {k: list(v) for k, v in tab1.items()}
    sgn = dict(sgn1)
    for k, v in tab2.items():
        tab[k + off] = [m + off for m in v]
        sgn[k + off] = sgn2[k]
    f1 = next(k for k in sorted(tab1) if sgn1[k] == 0)
    f2 = next(k + off for k in sorted(tab2) if sgn2[k] == 1)
    m1, m2 = list(tab[f1]), list(tab[f2])
    for c in range(4):
        tab[m1[c]][c] = m2[c]
        tab[m2[c]][c] = m1[c]
    del tab[f1], tab[f2], sgn[f1], sgn[f2]
    remap = {old: idx for idx, old in enumerate(sorted(tab))}
    return (
        {remap[old]: [remap[m] for m in mates] for old, mates in tab.items()},
        {remap[old]: sgn[old] for old in tab},
    )


def build_random_dipole_sphere(steps, seed):
    """
    Start from the 2-flag contracted S^3 crystallization and apply random proper
    1-dipole subdivisions (splitting a single colour-c edge by inserting a complementary
    3-dipole? Wait: in a contracted crystallization, inserting a 2-dipole splits an
    opposite 2-colour cycle of length >= 2! Even on a 2-cycle (u, v) of colours (q0, q1),
    cutting u -q0- v and replacing u -q0- v? No, if u and v are joined by BOTH q0 and q1,
    cutting (u, v, q0) and (u, v, q1) puts u on one side (length 2 with x) and v on the
    other side (length 2 with y) — a reverse proper two-dipole works on ANY cycle of
    length >= 2!).
    Applying alternating reverse 01-, 23-, 02-, 13-, 03-, 12- two-dipoles preserves
    contractedness and S^3 topology while creating rich folded 01-words (including
    adjacent cancelling unknown pairs (w, u1, u1, u2) after normalization!).
    """
    rng = random.Random(seed)
    table = {0: [1, 1, 1, 1], 1: [0, 0, 0, 0]}
    signs = {0: 0, 1: 1}
    all_pairs = [(0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2)]

    for _ in range(steps):
        p0, p1 = rng.choice(all_pairs)
        q0, q1 = [c for c in range(4) if c not in (p0, p1)]
        _, q_parts = components(table, (q0, q1))
        part = rng.choice(q_parts)
        cyc = ordered_cycle(table, rng.choice(sorted(part)), q0, q1, signs)
        m = len(cyc)
        # Pick an odd-length path along cyc of length 1 or 3:
        shift = rng.randrange(0, m, 2)
        cyc = cyc[shift:] + cyc[:shift]
        if m == 2 or rng.random() < 0.5:
            # Enclose singleton cyc[0]: cut (cyc[0], cyc[-1], q1) and (cyc[0], cyc[1], q0)
            insert_reverse_dipole(table, signs, (p0, p1), (cyc[0], cyc[-1], q1), (cyc[0], cyc[1], q0))
        else:
            # Enclose triple (cyc[0], cyc[1], cyc[2]): cut (cyc[0], cyc[-1], q1) and (cyc[2], cyc[3], q0)
            insert_reverse_dipole(table, signs, (p0, p1), (cyc[0], cyc[-1], q1), (cyc[2], cyc[3], q0))

    return normalize_crystallization(table, signs)


def build_normalized_22_module(offset=0):
    n = 10
    table = {
        i: [
            (-1 - i) % n,
            (1 - i) % n,
            i + (1 if i % 2 == 0 else -1),
            (i + (1 if i % 2 else -1)) % n,
        ]
        for i in range(n)
    }
    a, b = 10, 11
    table[a] = [b, b, 5, 9]
    table[b] = [a, a, 4, 0]
    table[4][2] = b
    table[5][2] = a
    table[9][3] = a
    table[0][3] = b
    signs = {i: i % 2 for i in range(12)}

    insert_reverse_dipole(table, signs, (0, 1), (4, 3, 3), (0, 1, 2))
    insert_reverse_dipole(table, signs, (0, 1), (9, 8, 2), (5, 6, 3))

    for _ in range(3):
        _, parts01 = components(table, (0, 1))
        long_parts = [p for p in parts01 if len(p) > 4]
        assert len(long_parts) == 1
        cyc = ordered_cycle(table, min(long_parts[0]), 0, 1, signs)
        insert_reverse_dipole(table, signs, (2, 3), (cyc[0], cyc[-1], 1), (cyc[2], cyc[3], 0))

    assert len(table) == 22
    out = {k + offset: [m_id + offset for m_id in v] for k, v in table.items()}
    out_signs = {k + offset: s for k, s in signs.items()}
    c01_map, c01_parts = components(out, (0, 1))
    alpha_desc_ids = {c01_map[i + offset] for i in range(10)}
    assert len(alpha_desc_ids) == 4
    alpha_desc_flags = set().union(*(c01_parts[idx] for idx in alpha_desc_ids))
    return out, out_signs, a + offset, b + offset, alpha_desc_flags


def build_normalized_22t_chain(t):
    table, signs, stopping_sets = {}, {}, []
    prev_right = None
    for idx in range(t):
        mod_tab, mod_signs, left_a, right_b, stop_flags = build_normalized_22_module(idx * 100)
        table.update(mod_tab)
        signs.update(mod_signs)
        stopping_sets.append(stop_flags)
        if prev_right is not None:
            assert signs[prev_right] != signs[left_a]
            rmates = list(table[prev_right])
            lmates = list(table[left_a])
            seam2 = (rmates[2], lmates[2], 2)
            seam3 = (rmates[3], lmates[3], 3)
            for c in range(4):
                u, v = rmates[c], lmates[c]
                table[u][c] = v
                table[v][c] = u
            del table[prev_right], table[left_a], signs[prev_right], signs[left_a]
            insert_reverse_dipole(table, signs, (0, 1), seam2, seam3)
        prev_right = right_b
    assert len(table) == 22 * t
    return table, signs, stopping_sets


def graph_component_count(vertex_count, edges, omit=None):
    adj = [[] for _ in range(vertex_count)]
    for idx, (x, y) in enumerate(edges):
        if idx != omit:
            adj[x].append(y)
            adj[y].append(x)
    seen, count = set(), 0
    for start in range(vertex_count):
        if start in seen:
            continue
        count += 1
        seen.add(start)
        stack = [start]
        while stack:
            for y in adj[stack.pop()]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
    return count


# ---------------------------------------------------------------------------
# 2. Full unnamed order-free persistent-jump + parenthesis encoder & decoder
# ---------------------------------------------------------------------------

def encode_and_decode_roundtrip(table, signs, rng_seed=0):
    verify_contracted_manifold_chart(table, signs)
    rng = random.Random(rng_seed)
    c23_map, c23_parts = components(table, (2, 3))
    c01_map, c01_parts = components(table, (0, 1))
    k = len(c23_parts)
    assert len(c01_parts) == k
    assert all(len(p) in (2, 4) for p in c01_parts)
    assert all(len(p) in (2, 4) for p in c23_parts)

    row_cycles_m0 = [ordered_cycle(table, min(p), 2, 3, signs) for p in c23_parts]
    flag_to_m0 = {}
    for r_id, cyc in enumerate(row_cycles_m0):
        for slot_idx, f in enumerate(cyc):
            flag_to_m0[f] = (r_id, slot_idx)

    col_flag_cycles = [ordered_cycle(table, min(p), 0, 1, signs) for p in c01_parts]

    def try_simulate_circle(c_idx, known_set, committed_cancels):
        cyc = col_flag_cycles[c_idx]
        m = len(cyc)
        killed = set()
        for _, _, kset in committed_cancels:
            killed |= kset
        new_cancels = []
        while True:
            surv = [idx for idx in range(m) if idx not in killed]
            unk_pos = [pos for pos, idx in enumerate(surv) if c23_map[cyc[idx]] not in known_set]
            if not unk_pos:
                return None
            if len(unk_pos) == 1:
                u_pos = unk_pos[0]
                t_row = c23_map[cyc[surv[u_pos]]]
                first_idx = surv[(u_pos + 1) % len(surv)]
                last_idx = surv[(u_pos - 1) % len(surv)]
                return t_row, cyc[first_idx], cyc[last_idx], new_cancels
            nu = len(unk_pos)
            for j in range(nu):
                p1 = unk_pos[j]
                p2 = unk_pos[(j + 1) % nu]
                if ((p2 - p1 - 1) % len(surv)) % 2 == 1:
                    r1 = c23_map[cyc[surv[p1]]]
                    r2 = c23_map[cyc[surv[p2]]]
                    if r1 == r2:
                        first_idx = surv[(p1 + 1) % len(surv)]
                        last_idx = surv[(p2 - 1) % len(surv)]
                        return r1, cyc[first_idx], cyc[last_idx], new_cancels
            did_cancel = False
            for j in range(nu):
                p1 = unk_pos[j]
                p2 = unk_pos[(j + 1) % nu]
                if p1 != p2:
                    idx1, idx2 = surv[p1], surv[p2]
                    if c23_map[cyc[idx1]] == c23_map[cyc[idx2]] and signs[cyc[idx1]] != signs[cyc[idx2]]:
                        arc = set()
                        cur_i = idx1
                        while True:
                            arc.add(cur_i)
                            if cur_i == idx2:
                                break
                            cur_i = (cur_i + 1) % m
                        killed |= arc
                        new_cancels.append((cyc[idx1], cyc[idx2], arc))
                        did_cancel = True
                        break
            if not did_cancel:
                return None

    def run_closure_history(k_init, cancels_init):
        k_cur = set(k_init)
        cancels_cur = {c: list(cancels_init[c]) for c in range(k)}
        witnesses = []
        changed = True
        while changed:
            changed = False
            for c_idx in range(k):
                res = try_simulate_circle(c_idx, k_cur, cancels_cur[c_idx])
                if res is not None:
                    t_row, wf, wl, new_c = res
                    cancels_cur[c_idx].extend(new_c)
                    witnesses.append((c_idx, wf, wl, t_row))
                    k_cur.add(t_row)
                    changed = True
                    break
        return k_cur, cancels_cur, witnesses

    seeds = [0]
    k_cur, cancels_cur, all_witnesses = run_closure_history({0}, {c: [] for c in range(k)})

    while len(k_cur) < k:
        rem = [u for u in range(k) if u not in k_cur]
        best1 = None
        for u in rem:
            k2, can2, wit2 = run_closure_history(k_cur | {u}, cancels_cur)
            gain = len(k2) - len(k_cur)
            if gain >= 2 and (best1 is None or gain > best1[0]):
                best1 = (gain, u, k2, can2, wit2)
        if best1 is not None:
            seeds.append(best1[1])
            k_cur, cancels_cur = best1[2], best1[3]
            all_witnesses.extend(best1[4])
            continue
        # Theorem 2(b) check: when no (1, >=2) move exists on 2/4-flag rows & cols, |U| >= 4!
        assert len(rem) >= 4, f"Unexpected |U|={len(rem)} < 4 without (1,>=2) move!"
        best2 = None
        for u1, u2 in itertools.combinations(rem, 2):
            k2, can2, wit2 = run_closure_history(k_cur | {u1, u2}, cancels_cur)
            gain = len(k2) - len(k_cur)
            if gain >= 3 and (best2 is None or gain > best2[0]):
                best2 = (gain, (u1, u2), k2, can2, wit2)
        assert best2 is not None
        seeds.extend(best2[1])
        k_cur, cancels_cur = best2[2], best2[3]
        all_witnesses.extend(best2[4])

    assert len(seeds) <= (2 * k + 1) // 3
    if k >= 2:
        assert len(seeds) <= (2 * k) // 3

    open_paren_flags = set()
    close_paren_flags = set()
    for _, wf, wl, _ in all_witnesses:
        assert wf not in open_paren_flags
        assert wl not in close_paren_flags
        open_paren_flags.add(wf)
        close_paren_flags.add(wl)

    jump_m0_flag = {}
    jump_m1_flag = {}
    used_jump_endpoints = set()
    for c_idx in range(k):
        for pf, qf, _ in cancels_cur[c_idx]:
            assert pf not in used_jump_endpoints and qf not in used_jump_endpoints
            assert pf not in open_paren_flags and pf not in close_paren_flags
            assert qf not in open_paren_flags and qf not in close_paren_flags
            assert c23_map[pf] == c23_map[qf]
            used_jump_endpoints.add(pf)
            used_jump_endpoints.add(qf)
            if signs[pf] == 0 and signs[qf] == 1:
                jump_m1_flag[pf] = qf
                jump_m1_flag[qf] = pf
            else:
                assert signs[pf] == 1 and signs[qf] == 0
                jump_m0_flag[pf] = qf
                jump_m0_flag[qf] = pf

    # Build unnamed transposed charts M_0 and M_1 with secret row permutation pi and slot alignments
    pi = list(range(k))
    rng.shuffle(pi)
    row_cycles_m1 = [None] * k
    secret_align = {}
    flag_to_m1 = {}
    for r0 in range(k):
        r1 = pi[r0]
        cyc0 = row_cycles_m0[r0]
        row_len = len(cyc0)
        off = rng.choice(list(range(0, row_len, 2)))
        direction = rng.choice((1, -1))
        secret_align[r0] = (off, direction)
        cyc1 = [None] * row_len
        for s0, f in enumerate(cyc0):
            s1 = (off + direction * s0) % row_len
            cyc1[s1] = f
            flag_to_m1[f] = (r1, s1)
        row_cycles_m1[r1] = cyc1

    l0 = [len(c) for c in row_cycles_m0]
    c0_m0, c2_m0, c3_m0, sign_m0 = {}, {}, {}, {}
    open_m0, close_m0, jumps_m0 = set(), set(), {}
    for f, slot0 in flag_to_m0.items():
        sign_m0[slot0] = signs[f]
        c0_m0[slot0] = flag_to_m0[table[f][0]]
        c2_m0[slot0] = flag_to_m0[table[f][2]]
        c3_m0[slot0] = flag_to_m0[table[f][3]]
        if f in open_paren_flags:
            open_m0.add(slot0)
        if f in close_paren_flags:
            close_m0.add(slot0)
        if f in jump_m0_flag:
            jumps_m0[slot0] = flag_to_m0[jump_m0_flag[f]]
            assert jumps_m0[slot0][0] == slot0[0]

    l1 = [len(c) for c in row_cycles_m1]
    c1_m1, jumps_m1 = {}, {}
    for f, slot1 in flag_to_m1.items():
        c1_m1[slot1] = flag_to_m1[table[f][1]]
        if f in jump_m1_flag:
            jumps_m1[slot1] = flag_to_m1[jump_m1_flag[f]]
            assert jumps_m1[slot1][0] == slot1[0]

    seed_map = {r0: pi[r0] for r0 in seeds}
    align_hint = {r0: secret_align[r0] for r0 in range(k)}

    # --- Order-free unnamed decoder ---
    reg_pi = dict(seed_map)
    inv_reg_pi = {r1: r0 for r0, r1 in reg_pi.items()}

    def to_m1(slot0):
        r0, s0 = slot0
        if r0 not in reg_pi:
            return None
        r1 = reg_pi[r0]
        off, d = align_hint[r0]
        return r1, (off + d * s0) % l1[r1]

    def to_m0_known(slot1, r0):
        r1, s1 = slot1
        assert l0[r0] == l1[r1]
        off, d = align_hint[r0]
        return r0, (d * (s1 - off)) % l0[r0]

    def step_forward(slot0):
        if sign_m0[slot0] == 0:
            cur = c0_m0[slot0]
            guard = 0
            while cur in jumps_m0:
                cur = c0_m0[jumps_m0[cur]]
                guard += 1
                assert guard <= len(table)
            return "M0", cur
        slot1 = to_m1(slot0)
        if slot1 is None:
            return None
        cur1 = c1_m1[slot1]
        guard = 0
        while cur1 in jumps_m1:
            cur1 = c1_m1[jumps_m1[cur1]]
            guard += 1
            assert guard <= len(table)
        return "M1", cur1

    def step_backward(slot0):
        if sign_m0[slot0] == 0:
            slot1 = to_m1(slot0)
            if slot1 is None:
                return None
            cur1 = c1_m1[slot1]
            guard = 0
            while cur1 in jumps_m1:
                cur1 = c1_m1[jumps_m1[cur1]]
                guard += 1
                assert guard <= len(table)
            return "M1", cur1
        cur0 = c0_m0[slot0]
        guard = 0
        while cur0 in jumps_m0:
            cur0 = c0_m0[jumps_m0[cur0]]
            guard += 1
            assert guard <= len(table)
        return "M0", cur0

    open_list = list(open_m0)
    rng.shuffle(open_list)
    while len(reg_pi) < k:
        progressed = False
        for start0 in open_list:
            if start0[0] not in reg_pi:
                continue
            cur0 = start0
            depth = 0
            ok_walk = True
            steps = 0
            while True:
                steps += 1
                if steps > len(table) + 2 or cur0[0] not in reg_pi:
                    ok_walk = False
                    break
                if cur0 in open_m0:
                    depth += 1
                if cur0 in close_m0:
                    depth -= 1
                    if depth == 0:
                        end0 = cur0
                        break
                res = step_forward(cur0)
                if res is None:
                    ok_walk = False
                    break
                tag, nxt = res
                if tag == "M0":
                    cur0 = nxt
                else:
                    if nxt[0] not in inv_reg_pi:
                        ok_walk = False
                        break
                    cur0 = to_m0_known(nxt, inv_reg_pi[nxt[0]])
            if not ok_walk:
                continue
            in_exit = step_backward(start0)
            out_exit = step_forward(end0)
            assert in_exit is not None and out_exit is not None
            assert {in_exit[0], out_exit[0]} == {"M0", "M1"}
            slot_in_m0 = in_exit[1] if in_exit[0] == "M0" else out_exit[1]
            slot_in_m1 = in_exit[1] if in_exit[0] == "M1" else out_exit[1]
            t0, t1 = slot_in_m0[0], slot_in_m1[0]
            if t0 not in reg_pi:
                reg_pi[t0] = t1
                inv_reg_pi[t1] = t0
                progressed = True
        assert progressed, f"Unnamed decoder stalled at {len(reg_pi)}/{k}"

    assert [reg_pi[r0] for r0 in range(k)] == pi
    for f, mates in table.items():
        s0 = flag_to_m0[f]
        s1 = to_m1(s0)
        m1_in_1 = c1_m1[s1]
        recon = [
            c0_m0[s0],
            to_m0_known(m1_in_1, inv_reg_pi[m1_in_1[0]]),
            c2_m0[s0],
            c3_m0[s0],
        ]
        assert recon == [flag_to_m0[m] for m in mates]

    return len(seeds), k, len(used_jump_endpoints) // 2


# ---------------------------------------------------------------------------
# 3. Barrier constructions (k = 5m hub ring and k = 13 transversal state)
# ---------------------------------------------------------------------------

def verify_barriers():
    # (a) k = 5m K_5-circulant hub-ring requiring 2m + 1 = (2/5)k + 1 seeds
    for m in range(1, 5):
        k = 5 * m
        cols = []
        for i in range(m):
            hi = i
            hip1 = (i + 1) % m
            u1, u2, u3, u4 = m + 4 * i, m + 4 * i + 1, m + 4 * i + 2, m + 4 * i + 3
            cols.append((hi, u1, u2, u3))
            cols.append((u1, u2, u3, u4))
            cols.append((u2, u3, u4, hi))
            cols.append((u3, u4, hi, u1))
            cols.append((u4, hip1, u1, u2))
        b_cnt = [0] * k
        w_cnt = [0] * k
        for col in cols:
            b_cnt[col[0]] += 1
            b_cnt[col[2]] += 1
            w_cnt[col[1]] += 1
            w_cnt[col[3]] += 1
        assert all(x == 2 for x in b_cnt) and all(x == 2 for x in w_cnt)
        d_mat = [[0] * k for _ in range(k)]
        for c_id, col in enumerate(cols):
            vec = col_to_dvec(col, k)
            for r in range(k):
                d_mat[r][c_id] = vec[r]
        assert rank_q(d_mat, k, k) == k - 1
        assert rank_f2(d_mat, k, k) == k - 1
        if m <= 3:
            opt_r, _ = exact_min_seeds(cols, k)
            assert opt_r == 2 * m + 1, f"Expected {2*m+1} seeds at m={m}, got {opt_r}"

    # (b) k = 13 four-partite transversal state obstructing local <=3-seed lookahead >=5
    c3_cols = [(0, 1, 2, 3), (0, 4, 5, 6), (7, 0, 8, 9), (10, 0, 11, 12)]
    rem_pos = {0: [1, 1, 2, 3, 3], 1: [4, 4, 5, 6, 6], 2: [7, 8, 9, 9], 3: [10, 11, 12, 12]}
    rem_neg = {0: [1, 2, 2, 3], 1: [4, 5, 5, 6], 2: [7, 7, 8, 8, 9], 3: [10, 10, 11, 11, 12]}
    rng = random.Random(12345)
    found_k13 = False
    for _ in range(20):
        rp = {b: list(v) for b, v in rem_pos.items()}
        rn = {b: list(v) for b, v in rem_neg.items()}
        for b in range(4):
            rng.shuffle(rp[b])
            rng.shuffle(rn[b])
        c4_cols = (
            [(rp[0][i], rn[2][i], rp[1][i], rn[3][i]) for i in range(5)]
            + [(rp[2][i], rn[0][i], rp[3][i], rn[1][i]) for i in range(4)]
        )
        cols13 = c3_cols + c4_cols
        d13 = [[0] * 13 for _ in range(13)]
        for c_id, col in enumerate(cols13):
            vec = col_to_dvec(col, 13)
            for r in range(13):
                d13[r][c_id] = vec[r]
        if rank_q(d13, 13, 13) == 12 and rank_f2(d13, 13, 13) == 12:
            k_set = {0}
            u_list = list(range(1, 13))
            assert closure(cols13, k_set) == k_set
            assert max(len(closure(cols13, k_set | {u})) - 1 for u in u_list) == 1
            assert max(len(closure(cols13, k_set | {u1, u2})) - 1 for u1, u2 in itertools.combinations(u_list, 2)) == 3
            assert max(len(closure(cols13, k_set | set(sub))) - 1 for sub in itertools.combinations(u_list, 3)) == 4
            assert max(len(closure(cols13, k_set | set(sub))) - 1 for sub in itertools.combinations(u_list, 4)) == 12
            found_k13 = True
            break
    assert found_k13


def main():
    verify_closed_column_dichotomy()
    print("[OK] Exhaustive 2/4-flag closed-column homology-cut and non-(1,2) dichotomy verified.")

    total_roundtrips = 0
    total_jumps = 0

    # Random dipole-expanded normalized S^3 charts
    for idx in range(25):
        tab, sgn = build_random_dipole_sphere(steps=6 + (idx % 10), seed=500 + idx)
        if regina is not None and idx < 5:
            tri = regina.Triangulation3()
            cells = {x: tri.newTetrahedron() for x in tab}
            for x, mates in tab.items():
                for c, y in enumerate(mates):
                    if x < y:
                        cells[x].join(c, cells[y], regina.Perm4())
            assert tri.isValid() and tri.isClosed() and tri.isOrientable()
            assert tri.countVertices() == 4 and tri.isSphere()
        _, _, njumps = encode_and_decode_roundtrip(tab, sgn, rng_seed=800 + idx)
        total_roundtrips += 1
        total_jumps += njumps
    assert total_jumps > 0, "Expected non-empty persistent jump tables on folded dipole spheres!"
    print(f"[OK] 25 normalized S^3 dipole crystallizations round-trip decoded (persistent jumps used = {total_jumps}).")

    # Normalized #^t RP^3 rational homology 3-spheres (even torsion, F_2 corank = t + 1)
    rp3_tab, rp3_sgn = build_rp3_crystallization()
    cur_tab, cur_sgn = rp3_tab, rp3_sgn
    for t in range(1, 6):
        if t > 1:
            cur_tab, cur_sgn = connected_sum(cur_tab, cur_sgn, rp3_tab, rp3_sgn)
        norm_tab, norm_sgn = normalize_crystallization(cur_tab, cur_sgn)
        c23_map, c23_parts = components(norm_tab, (2, 3))
        _, c01_parts = components(norm_tab, (0, 1))
        k = len(c23_parts)
        d_mat = [[0] * k for _ in range(k)]
        for c_id, p in enumerate(c01_parts):
            for f in p:
                d_mat[c23_map[f]][c_id] += 1 if norm_sgn[f] == 0 else -1
        assert rank_q(d_mat, k, k) == k - 1
        assert rank_f2(d_mat, k, k) == k - 1 - t
        encode_and_decode_roundtrip(norm_tab, norm_sgn, rng_seed=100 + t)
        total_roundtrips += 1
    print("[OK] Normalized #^t RP^3 (t = 1..5, rank_Q = k-1, rank_F2 = k-1-t) round-trip decoded.")

    # Explicit 22t-flag normalized stopping-set sphere chain (t = 1..5, both orientations)
    for t in range(1, 6):
        tab22, sgn22, stopping_sets = build_normalized_22t_chain(t)
        if regina is not None and t <= 3:
            tri = regina.Triangulation3()
            cells = {x: tri.newTetrahedron() for x in tab22}
            for x, mates in tab22.items():
                for c, y in enumerate(mates):
                    if x < y:
                        cells[x].join(c, cells[y], regina.Perm4())
            assert tri.isValid() and tri.isClosed() and tri.isOrientable()
            assert tri.countVertices() == 4 and tri.isSphere()
        c01_map, _ = components(tab22, (0, 1))
        c23_map, c23_parts = components(tab22, (2, 3))
        for stop_flags in stopping_sets:
            assert len({c01_map[f] for f in stop_flags}) == 4
            for ch in (0, 1):
                edges = [(c23_map[x], c23_map[tab22[x][ch]]) for x in stop_flags if x < tab22[x][ch]]
                base_cc = graph_component_count(len(c23_parts), edges)
                assert all(
                    graph_component_count(len(c23_parts), edges, omit_i) == base_cc
                    for omit_i in range(len(edges))
                )
        r_23, k_23, j_23 = encode_and_decode_roundtrip(tab22, sgn22, rng_seed=200 + t)
        tab22_t = {f: [mates[2], mates[3], mates[0], mates[1]] for f, mates in tab22.items()}
        r_01, k_01, j_01 = encode_and_decode_roundtrip(tab22_t, sgn22, rng_seed=300 + t)
        assert k_23 == 7 * t and k_01 == 7 * t
        assert r_23 == 1 and r_01 == t
        total_roundtrips += 2
        total_jumps += j_23 + j_01
    print("[OK] Explicit 22t-flag stopping-set sphere chain (t = 1..5) verified (bridgeless stopping sets + round-trip decoding).")

    verify_barriers()
    print("[OK] k = 5m (2m+1 seeds) K_5-hub-ring barrier and k = 13 transversal lookahead barrier verified.")
    print(f"ALL CHECKS PASSED ({total_roundtrips} unnamed persistent-jump round-trip decodings, {total_jumps} jump pairs exercised).")


if __name__ == "__main__":
    main()
