#!/usr/bin/env python3
r"""
Standalone verification for worklogs/cascade-bypass-amortized-row-seed-bound.md.

Verifies:
1. Suite 1 (Potential Invariant & Cascade-Bypass Bootstrap Theorem 1 + Proposition 1):
   - Step-by-step exact verification of Lemma 1 & Lemma 2:
       * C_act(K') subseteq C_act(K) and |D_killed| <= 2 * delta,
       * Psi(K_{i-1}) - Psi(K_i) >= 11 * delta_r_i on every step (1-seed, 2-seed,
         3-seed cascade-bypass Branch 1, and 4-seed cascade-bypass Branch 2),
       * Psi(K_0) <= 7 * u(K_0) - 1 and r <= floor((7*k + 3) / 11) for all k >= 2,
     across 500+ randomized 2/4-flag incidence systems of rational rank k-1 (k = 2..15, exercising mixed 2/4-flag
     rows/columns and dead d_2 / d_4 columns), PLUS an explicit synthetic 3-seed Branch-1
     cascade-bypass trigger so both Lemma 2(1) and Lemma 2(2) are exercised!
   - Proposition 1(1): 4-regular single-cascade family (k = 41 + 3*ell, ell = 0, 1, 2, 5, 10)
     with rank_F2(D_ell) = rank_Q(D_ell) = k - 1 (odd reduced cofactor det), for which 1-step
     max-gain greedy from root 0 with high-index tie-breaking uses 2*ell + 9 -> (2/3)k seeds while Theorem 1 uses 8 seeds.
   - Proposition 1(2): Two-cascade barrier-root family (k = 20 + 6*ell, |det| = 39 * 4^(2*ell))
     and Eight-cascade bipartite-sink ring (k = 82 + 24*ell, |det| = 4^(8*ell) * |det_0|),
     confirming at ell = 1 (k = 106) that EVERY single root v_0 in V is forced to take >= 1
     cascade step under single-root cascade-avoiding greedy, while Theorem 1 uses cascade-bypass.

2. Suite 2 (Unnamed Order-Free Persistent-Jump Chart-Registration Round-Trip + Proposition 2):
   - Full unnamed transposed-chart (M_0, M_1) persistent-jump + parenthesis encoder and
     order-free decoder powered by Theorem 1's cascade-bypass bootstrap across:
       * 25 random dipole-expanded normalized S^3 crystallizations,
       * Normalized #^t RP^3 even-torsion QHS^3 crystallizations (t = 1..5, rank_F2 = k-1-t),
       * Both orientations (23-rows and 01-rows) of Proposition 2's N = 44m - 2 flag
         dual-protected contracted S^3 2/4-flag crystallization chain G_m^dual (m = 1..4),
         verifying cl(V \ Rhat_j) == V \ Rhat_j for all m disjoint 6-row interior blocks,
         exact r_23 = r_01 = m at m = 1, 2, and optional Regina S^3 recognition.

3. Suite 3 (Theorem 2: Even-Torsion (3/7)k + 1 Barrier & Crystallization Non-Realizability):
   - Explicit k = 7m (m = 1..4) even-torsion QHS^3 hub-ring barrier: verifies row/column
     shore balance, rank_Q(D) = 7m - 1, rank_F2(D) = 5m - 1, explicit rational basis
     identities, and exact_min_seeds == 3m + 1 at m = 1 (k = 7 -> 4) and m = 2 (k = 14 -> 7).
   - Exhaustive 4-colour completion sweep at k = 5 (all 1,024 completions: max(c_02+c_12+c_03+c_13)
     == 12 < 14) and at k = 7 (all 16,384 completions: zero contracted 3-manifold realizations,
     every connected completion having min_i chi(G_{hat_i}) <= 0).
"""

from fractions import Fraction
import itertools
import random
import time

try:
    import regina  # type: ignore
except Exception:
    regina = None


# ---------------------------------------------------------------------------
# 1. Exact linear algebra, stateless closure, and potential Psi(K)
# ---------------------------------------------------------------------------

def col_to_dvec(col, k):
    vec = [0] * k
    for idx, r in enumerate(col):
        vec[r] += 1 if idx % 2 == 0 else -1
    return vec


def make_d_matrix(cols, k):
    dm = [[0] * k for _ in range(k)]
    for cid, col in enumerate(cols):
        for idx, r in enumerate(col):
            dm[r][cid] += 1 if idx % 2 == 0 else -1
    return dm


def rank_q(mat, nrows, ncols):
    a = [[Fraction(mat[r][c]) for c in range(ncols)] for r in range(nrows)]
    rank = 0
    for c in range(ncols):
        piv = next((r for r in range(rank, nrows) if a[r][c] != 0), None)
        if piv is None:
            continue
        a[rank], a[piv] = a[piv], a[rank]
        pv = a[rank][c]
        for j in range(c, ncols):
            a[rank][j] /= pv
        for r in range(nrows):
            if r != rank and a[r][c] != 0:
                fac = a[r][c]
                for j in range(c, ncols):
                    a[r][j] -= fac * a[rank][j]
        rank += 1
    return rank


def reduced_cofactor_det(mat, k):
    a = [[Fraction(mat[r][c]) for c in range(1, k)] for r in range(1, k)]
    det = Fraction(1)
    for ci in range(k - 1):
        piv = next((r for r in range(ci, k - 1) if a[r][ci] != 0), None)
        if piv is None:
            return 0
        if piv != ci:
            a[ci], a[piv] = a[piv], a[ci]
            det = -det
        pv = a[ci][ci]
        det *= pv
        for r in range(ci + 1, k - 1):
            if a[r][ci] != 0:
                fac = a[r][ci] / pv
                for j in range(ci, k - 1):
                    a[r][j] -= fac * a[ci][j]
    assert det.denominator == 1
    return int(det)


def rank_f2(mat, nrows, ncols):
    basis = {}
    for r in range(nrows):
        mask = 0
        for c in range(ncols):
            if mat[r][c] & 1:
                mask |= 1 << c
        cur = mask
        while cur:
            msb = cur.bit_length() - 1
            if msb in basis:
                cur ^= basis[msb]
            else:
                basis[msb] = cur
                break
    return len(basis)


def simulate_circle_stateless(col, known_set):
    m = len(col)
    killed = set()
    while True:
        surv = [i for i in range(m) if i not in killed]
        unk = [pos for pos, idx in enumerate(surv) if col[idx] not in known_set]
        if not unk:
            return None
        if len(unk) == 1:
            return col[surv[unk[0]]]
        nu = len(unk)
        for j in range(nu):
            p1 = unk[j]
            p2 = unk[(j + 1) % nu]
            if ((p2 - p1 - 1) % len(surv)) % 2 == 1 and col[surv[p1]] == col[surv[p2]]:
                return col[surv[p1]]
        did_cancel = False
        for j in range(nu):
            p1 = unk[j]
            p2 = unk[(j + 1) % nu]
            if p1 != p2:
                i1, i2 = surv[p1], surv[p2]
                if col[i1] == col[i2] and (i1 % 2) != (i2 % 2):
                    cur = i1
                    while True:
                        killed.add(cur)
                        if cur == i2:
                            break
                        cur = (cur + 1) % m
                    did_cancel = True
                    break
        if not did_cancel:
            return None


def closure(cols, seed_set):
    k_set = set(seed_set)
    changed = True
    while changed:
        changed = False
        for col in cols:
            t = simulate_circle_stateless(col, k_set)
            if t is not None and t not in k_set:
                k_set.add(t)
                changed = True
    return k_set


def exact_min_seeds(cols, k):
    full_mask = (1 << k) - 1
    cl_cache = {}

    def cl_mask(mask):
        if mask in cl_cache:
            return cl_cache[mask]
        s = {i for i in range(k) if (mask >> i) & 1}
        cm = 0
        for x in closure(cols, s):
            cm |= 1 << x
        cl_cache[mask] = cm
        return cm

    seen_best = {0: 0}
    layer_min_last = {}
    for v in range(k):
        cm = cl_mask(1 << v)
        if cm == full_mask:
            return 1
        if cm not in layer_min_last or v < layer_min_last[cm]:
            layer_min_last[cm] = v
    for x in layer_min_last:
        seen_best[x] = 1

    for r in range(2, k + 1):
        nxt_min_last = {}
        for km, min_last in layer_min_last.items():
            for v in range(min_last + 1, k):
                if (km >> v) & 1:
                    continue
                cm = cl_mask(km | (1 << v))
                if cm == full_mask:
                    return r
                if cm not in seen_best:
                    if cm not in nxt_min_last or v < nxt_min_last[cm]:
                        nxt_min_last[cm] = v
        for cm in nxt_min_last:
            seen_best[cm] = r
        layer_min_last = nxt_min_last
    return k


def active_columns(cols, k_set):
    act = set()
    for cid, col in enumerate(cols):
        d_sub = {}
        for idx, r in enumerate(col):
            if r not in k_set:
                d_sub[r] = d_sub.get(r, 0) + (1 if idx % 2 == 0 else -1)
        if any(v != 0 for v in d_sub.values()):
            act.add(cid)
    return act


def has_one_ge_two_step(cols, k, k_set):
    if len(k_set) >= k:
        return 0
    for u in range(k):
        if u not in k_set and len(closure(cols, k_set | {u})) - len(k_set) >= 2:
            return 1
    return 0


def compute_psi(cols, k, k_set):
    u = k - len(k_set)
    act = active_columns(cols, k_set)
    ind = has_one_ge_two_step(cols, k, k_set)
    phi = 8 * u - len(act)
    psi = phi - ind
    if 1 <= len(k_set) <= k - 1:
        assert len(act) >= u + 1, f"Expected |C_act| >= u + 1, got {len(act)} vs {u + 1}"
        assert psi <= 7 * u - 1
    elif len(k_set) == k:
        assert u == 0 and len(act) == 0 and ind == 0 and psi == 0
    return phi, psi, act, ind


def find_cascade_outgoing_cols(cols, k_set, triple):
    """
    At a non-(1,2) closed state k_set where |cl(k_set cup triple) \\ k_set| == 3,
    check if `triple` is a cascade triple of C_3(k_set). If so, return dict {v: e_v_col}
    mapping each v in triple to its unique outgoing C_4(k_set) column; else return None.
    """
    tset = set(triple)
    s3_cids = []
    out_map = {}
    for cid, col in enumerate(cols):
        u_slots = [r for r in col if r not in k_set]
        if not u_slots:
            continue
        d_sub = {}
        for idx, r in enumerate(col):
            if r not in k_set:
                d_sub[r] = d_sub.get(r, 0) + (1 if idx % 2 == 0 else -1)
        if all(v == 0 for v in d_sub.values()):
            if any(r in tset for r in u_slots):
                return None
            continue
        meet = [r for r in u_slots if r in tset]
        if not meet:
            continue
        if len(u_slots) == 3 and set(u_slots) == tset:
            s3_cids.append(cid)
        elif len(u_slots) == 4 and len(set(u_slots)) == 4 and len(meet) == 1:
            v = meet[0]
            if v in out_map:
                return None
            out_map[v] = (cid, col)
        else:
            return None
    if len(s3_cids) != 3 or len(out_map) != 3:
        return None
    if len({cid for cid, _ in out_map.values()}) != 3:
        return None
    return {v: col for v, (_, col) in out_map.items()}


def cascade_bypass_bootstrap(cols, k, root=0, branch_stats=None):
    """
    Theorem 1 stateless Cascade-Bypass Bootstrap selector with step-by-step
    exact verification of Lemma 1 and Lemma 2 potential invariants!
    """
    if k == 1:
        return [root]

    k_set = closure(cols, {root})
    seeds = [root]
    phi_cur, psi_cur, act_cur, ind_cur = compute_psi(cols, k, k_set)
    if len(k_set) < k:
        assert psi_cur <= 7 * (k - 1) - 1

    while len(k_set) < k:
        rem = [u for u in range(k) if u not in k_set]

        # 1. Any (1, >= 2) step (I(K) == 1)
        best1 = None
        for u in rem:
            c1 = closure(cols, k_set | {u})
            g = len(c1) - len(k_set)
            if g >= 2 and (best1 is None or g > best1[0]):
                best1 = (g, u, c1)
        if best1 is not None:
            assert ind_cur == 1
            delta_seeds = [best1[1]]
            k_next = best1[2]
            if branch_stats is not None:
                branch_stats["step_1_ge_2"] += 1
        else:
            assert ind_cur == 0
            assert len(rem) >= 4
            c3_triples = sorted({
                tuple(sorted(r for r in col if r not in k_set))
                for col in cols
                if len([r for r in col if r not in k_set]) == 3
                and len({r for r in col if r not in k_set}) == 3
            })
            assert len(c3_triples) >= 1

            best2_ge4 = None
            non_casc_23 = None
            first_casc = None

            for tri in c3_triples:
                c2 = closure(cols, k_set | {tri[0], tri[1]})
                g = len(c2) - len(k_set)
                assert g >= 3
                if g >= 4:
                    if best2_ge4 is None or g > best2_ge4[0]:
                        best2_ge4 = (g, [tri[0], tri[1]], c2)
                else:
                    out_cols = find_cascade_outgoing_cols(cols, k_set, tri)
                    if out_cols is None:
                        if non_casc_23 is None:
                            non_casc_23 = ([tri[0], tri[1]], c2)
                    else:
                        if first_casc is None:
                            first_casc = (tri, out_cols)

            if best2_ge4 is not None:
                delta_seeds = best2_ge4[1]
                k_next = best2_ge4[2]
                if branch_stats is not None:
                    branch_stats["step_2_ge_4"] += 1
            elif non_casc_23 is not None:
                delta_seeds = non_casc_23[0]
                k_next = non_casc_23[1]
                if branch_stats is not None:
                    branch_stats["step_2_eq_3_non_cascade"] += 1
            else:
                # Lemma 2: All-cascade barrier state!
                assert first_casc is not None
                assert len(c3_triples) >= 2  # r >= 2 disjoint cascade triples
                tri, out_cols = first_casc
                a1, b1, _ = tri
                ea1 = out_cols[a1]
                xyz = [r for r in ea1 if r != a1]
                assert len(xyz) == 3 and len(set(xyz)) == 3
                k3 = closure(cols, k_set | set(xyz))
                delta3 = len(k3) - len(k_set)
                assert delta3 >= 4
                if delta3 >= 5:
                    delta_seeds = xyz
                    k_next = k3
                    if branch_stats is not None:
                        branch_stats["step_3_bypass_branch1"] += 1
                else:
                    assert k3 == k_set | set(xyz) | {a1}
                    delta_seeds = xyz + [b1]
                    k_next = closure(cols, k_set | set(delta_seeds))
                    assert len(k_next) - len(k_set) >= 6
                    if branch_stats is not None:
                        branch_stats["step_4_bypass_branch2"] += 1

        # Verify Lemma 1 & Lemma 2 step invariants!
        phi_nxt, psi_nxt, act_nxt, ind_nxt = compute_psi(cols, k, k_next)
        delta_u = len(k_next) - len(k_set)
        assert act_nxt.issubset(act_cur), "Active column monotonicity violated!"
        d_killed = act_cur - act_nxt
        for cid in d_killed:
            s_hits = sum(1 for r in cols[cid] if r in (k_next - k_set))
            assert s_hits >= 2, f"Killed active column {cols[cid]} had <2 slots in K'\\K!"
        assert len(d_killed) <= 2 * delta_u
        assert phi_cur - phi_nxt >= 6 * delta_u
        assert psi_cur - psi_nxt >= 11 * len(delta_seeds), (
            f"Potential drop {psi_cur - psi_nxt} < 11 * {len(delta_seeds)}!"
        )

        seeds.extend(delta_seeds)
        k_set = k_next
        phi_cur, psi_cur, act_cur, ind_cur = phi_nxt, psi_nxt, act_nxt, ind_nxt

    assert psi_cur == 0
    assert closure(cols, set(seeds)) == set(range(k))
    assert len(seeds) <= (7 * k + 3) // 11
    return seeds


# ---------------------------------------------------------------------------
# 2. Proposition 1 Cascade Constructions & Single-Root Baselines
# ---------------------------------------------------------------------------

def greedy_1step_max_gain_tiebreak_high(cols, k, root):
    k_set = closure(cols, {root})
    seeds = [root]
    while len(k_set) < k:
        rem = sorted([u for u in range(k) if u not in k_set], reverse=True)
        best1 = None
        for u in rem:
            c1 = closure(cols, k_set | {u})
            g = len(c1) - len(k_set)
            if g >= 2 and (best1 is None or g > best1[0]):
                best1 = (g, u, c1)
        if best1 is not None:
            seeds.append(best1[1])
            k_set = best1[2]
            continue
        best2 = None
        for u1, u2 in itertools.combinations(rem, 2):
            c2 = closure(cols, k_set | {u1, u2})
            g = len(c2) - len(k_set)
            if g >= 3 and (best2 is None or g > best2[0]):
                best2 = (g, u1, u2, c2)
        assert best2 is not None
        seeds.extend([best2[1], best2[2]])
        k_set = best2[3]
    return len(seeds)


def single_root_cascade_avoiding_greedy(cols, k, root):
    """Single-root greedy that avoids cascade triples whenever possible, without bypass jumps."""
    k_set = closure(cols, {root})
    seeds = [root]
    forced_cascades = 0
    while len(k_set) < k:
        rem = [u for u in range(k) if u not in k_set]
        best1 = None
        for u in rem:
            c1 = closure(cols, k_set | {u})
            g = len(c1) - len(k_set)
            if g >= 2 and (best1 is None or g > best1[0]):
                best1 = (g, u, c1)
        if best1 is not None:
            seeds.append(best1[1])
            k_set = best1[2]
            continue
        c3_triples = sorted({
            tuple(sorted(r for r in col if r not in k_set))
            for col in cols
            if len([r for r in col if r not in k_set]) == 3
            and len({r for r in col if r not in k_set}) == 3
        })
        best2_ge4 = None
        non_casc = None
        any_casc = None
        for tri in c3_triples:
            c2 = closure(cols, k_set | {tri[0], tri[1]})
            g = len(c2) - len(k_set)
            if g >= 4:
                if best2_ge4 is None or g > best2_ge4[0]:
                    best2_ge4 = (g, (tri[0], tri[1]), c2)
            else:
                if find_cascade_outgoing_cols(cols, k_set, tri) is None:
                    if non_casc is None:
                        non_casc = ((tri[0], tri[1]), c2)
                else:
                    if any_casc is None:
                        any_casc = ((tri[0], tri[1]), c2)
        if best2_ge4 is not None:
            seeds.extend(best2_ge4[1])
            k_set = best2_ge4[2]
        elif non_casc is not None:
            seeds.extend(non_casc[0])
            k_set = non_casc[1]
        else:
            forced_cascades += 1
            seeds.extend(any_casc[0])
            k_set = any_casc[1]
    return len(seeds), forced_cascades


C4_UNIFIED_12TRIPLE = [
    (7, 23, 14, 27), (10, 29, 19, 33), (13, 35, 21, 39), (5, 9, 23, 38), (9, 5, 32, 17),
    (11, 14, 18, 25), (16, 13, 28, 37), (20, 26, 31, 32), (37, 20, 38, 30), (6, 8, 39, 21),
    (8, 6, 25, 19), (12, 15, 37, 24), (15, 12, 30, 28), (17, 29, 27, 34), (22, 36, 33, 38),
    (7, 9, 24, 27), (8, 7, 22, 24), (13, 18, 16, 31), (17, 11, 35, 33), (26, 16, 34, 21),
    (29, 36, 40, 22), (5, 10, 40, 32), (10, 40, 36, 15), (11, 6, 14, 18), (19, 12, 28, 30),
    (20, 23, 34, 35), (25, 26, 31, 39),
]


def build_prop1_single_cascade_f2_q(ell):
    k = 41 + 3 * ell
    cols = [(1, 0, 1, 2), (3, 2, 3, 4)]
    cw = [0, 1, 3]
    for i in range(ell):
        a, b, c = 41 + 3 * i, 42 + 3 * i, 43 + 3 * i
        cols.extend([(b, cw[0], c, a), (a, cw[1], c, b), (a, cw[2], b, c)])
        cw = [a, b, c]
    b_all = [0, 0, 2, 2, 4, 4]
    w_all = [1, 3, 4, cw[0], cw[1], cw[2]]
    for b in range(12):
        x, y, z = 5 + 3 * b, 6 + 3 * b, 7 + 3 * b
        cols.append((b_all[b], x, y, z) if b < 6 else (x, w_all[b - 6], y, z))
    cols.extend(C4_UNIFIED_12TRIPLE)
    assert len(cols) == k
    return cols, k


def build_prop1_two_cascade_barrier(ell, force_branch1_3seed=False):
    """
    Two-cascade barrier-root family k = 20 + 6*ell (|det| = 39 * 4^(2*ell)).
    When force_branch1_3seed=True (at ell=1), builds an explicit variant where e_{a1} and e_{b1}
    share {x, y, z} in the end-gadget so seeding {x, y, z} closes >= 6 rows, exercising Lemma 2(1)!
    """
    rng = random.Random(2026)
    bp = {b: [] for b in range(6)}
    wp = {b: [] for b in range(6)}
    for r in range(18):
        cap = 1 if r == 17 else 2
        bp[r // 3].extend([r] * cap)
        wp[r // 3].extend([r] * cap)
    c3_temp = []
    for b in range(6):
        x, y, z = 3 * b, 3 * b + 1, 3 * b + 2
        if b < 3:
            c3_temp.append(("B", b, x, y, z))
            bp[b].remove(y); wp[b].remove(x); wp[b].remove(z)
        else:
            c3_temp.append(("W", b - 3, x, y, z))
            bp[b].remove(x); bp[b].remove(y); wp[b].remove(z)

    if force_branch1_3seed:
        # At ell=1, make the first two B-incoming columns share the same 3 end-gadget vertices (0, 1, 3)!
        # Adjust c3_temp[0] = (IN_B0, 0, 1, 3) and c3_temp[1] = (IN_B1, 3, 1, 0):
        # Wait: 1 is used twice in B! Row 1 has cap=2 in B, row 0 has cap=2 in W, row 3 has cap=2 in W!
        bp2 = {b: [] for b in range(6)}
        wp2 = {b: [] for b in range(6)}
        for r in range(18):
            cap = 1 if r == 17 else 2
            bp2[r // 3].extend([r] * cap); wp2[r // 3].extend([r] * cap)
        c3_alt = [
            ("B", 0, 0, 1, 3),  # 1(B), 0(W), 3(W)
            ("B", 1, 1, 3, 0),  # 3(B), 1(W), 0(W) -> same set {0,1,3}, linearly independent vector!
            ("B", 2, 6, 7, 8),
            ("W", 0, 9, 10, 11),
            ("W", 1, 12, 13, 14),
            ("W", 2, 15, 16, 17),
        ]
        for kind, _, x, y, z in c3_alt:
            if kind == "B":
                bp2[y // 3].remove(y); wp2[x // 3].remove(x); wp2[z // 3].remove(z)
            else:
                bp2[x // 3].remove(x); bp2[y // 3].remove(y); wp2[z // 3].remove(z)
        for _ in range(500):
            bc = {b: list(v) for b, v in bp2.items()}
            wc = {b: list(v) for b, v in wp2.items()}
            for b in range(6):
                rng.shuffle(bc[b]); rng.shuffle(wc[b])
            c4 = []
            ok_b1 = True
            for _ in range(13):
                ba = sorted([b for b in range(6) if bc[b]], key=lambda b: len(bc[b]), reverse=True)
                if len(ba) < 2:
                    ok_b1 = False; break
                b1_i = ba[0]
                b2_i = rng.choice([b for b in ba[1:] if len(bc[b]) == len(bc[ba[1]])])
                wa = sorted([b for b in range(6) if wc[b] and b not in (b1_i, b2_i)], key=lambda b: len(wc[b]), reverse=True)
                if len(wa) < 2:
                    ok_b1 = False; break
                w1_i = wa[0]
                w2_i = rng.choice([b for b in wa[1:] if len(wc[b]) == len(wc[wa[1]])])
                c4.append((bc[b1_i].pop(), wc[w1_i].pop(), bc[b2_i].pop(), wc[w2_i].pop()))
            if not ok_b1:
                continue
            cols = [(0, 1)]
            cur_b, cur_w = [0, 1, 1], [0, 0, 1]
            a, b, c = 20, 21, 22
            cols.extend([(cur_b[0], b, a, c), (cur_b[1], a, b, c), (cur_b[2], a, c, b)])
            cur_b = [a, b, c]
            d, e, f = 23, 24, 25
            cols.extend([(e, cur_w[0], f, d), (d, cur_w[1], f, e), (d, cur_w[2], e, f)])
            cur_w = [d, e, f]
            for kind, idx, x, y, z in c3_alt:
                cols.append((cur_b[idx], x + 2, y + 2, z + 2) if kind == "B" else (x + 2, cur_w[idx], y + 2, z + 2))
            cols.extend((u + 2, v + 2, w + 2, q + 2) for u, v, w, q in c4)
            if rank_q(make_d_matrix(cols, 26), 26, 26) == 25:
                return cols, 26
        raise RuntimeError("Failed branch-1 synthetic builder")

    c4_found = None
    for _ in range(500):
        bc = {b: list(v) for b, v in bp.items()}
        wc = {b: list(v) for b, v in wp.items()}
        for b in range(6):
            rng.shuffle(bc[b]); rng.shuffle(wc[b])
        c4 = []
        ok = True
        for _ in range(13):
            ba = sorted([b for b in range(6) if bc[b]], key=lambda b: len(bc[b]), reverse=True)
            if len(ba) < 2:
                ok = False; break
            b1 = ba[0]
            b2 = rng.choice([b for b in ba[1:] if len(bc[b]) == len(bc[ba[1]])])
            wa = sorted([b for b in range(6) if wc[b] and b not in (b1, b2)], key=lambda b: len(wc[b]), reverse=True)
            if len(wa) < 2:
                ok = False; break
            w1 = wa[0]
            w2 = rng.choice([b for b in wa[1:] if len(wc[b]) == len(wc[wa[1]])])
            c4.append((bc[b1].pop(), wc[w1].pop(), bc[b2].pop(), wc[w2].pop()))
        if not ok:
            continue
        cols0 = [(0, 1)]
        b_in, w_in = [0, 1, 1], [0, 0, 1]
        for kind, idx, x, y, z in c3_temp:
            cols0.append((b_in[idx], x + 2, y + 2, z + 2) if kind == "B" else (x + 2, w_in[idx], y + 2, z + 2))
        cols0.extend((u + 2, v + 2, w + 2, q + 2) for u, v, w, q in c4)
        if rank_q(make_d_matrix(cols0, 20), 20, 20) == 19:
            c4_found = c4
            break
    assert c4_found is not None

    k = 20 + 6 * ell
    cols = [(0, 1)]
    cur_b, cur_w = [0, 1, 1], [0, 0, 1]
    for i in range(ell):
        a, b, c = 20 + 6 * i, 21 + 6 * i, 22 + 6 * i
        cols.extend([(cur_b[0], b, a, c), (cur_b[1], a, b, c), (cur_b[2], a, c, b)])
        cur_b = [a, b, c]
        d, e, f = 23 + 6 * i, 24 + 6 * i, 25 + 6 * i
        cols.extend([(e, cur_w[0], f, d), (d, cur_w[1], f, e), (d, cur_w[2], e, f)])
        cur_w = [d, e, f]
    for kind, idx, x, y, z in c3_temp:
        cols.append((cur_b[idx], x + 2, y + 2, z + 2) if kind == "B" else (x + 2, cur_w[idx], y + 2, z + 2))
    cols.extend((u + 2, v + 2, w + 2, q + 2) for u, v, w, q in c4_found)
    assert len(cols) == k
    return cols, k


def build_prop1_eight_cascade_ring(ell):
    rng = random.Random(2027)
    bp = {b: [] for b in range(12)}
    wp = {b: [] for b in range(12)}
    for r in range(36):
        cap = 1 if r in (2, 5, 20, 23) else 2
        bp[r // 3].extend([r] * cap); wp[r // 3].extend([r] * cap)
    c3_t = []
    for b in range(12):
        x, y, z = 3 * b, 3 * b + 1, 3 * b + 2
        if b < 6:
            c3_t.append(("B", b, x, y, z)); bp[b].remove(y); wp[b].remove(x); wp[b].remove(z)
        else:
            c3_t.append(("W", b - 6, x, y, z)); bp[b].remove(x); bp[b].remove(y); wp[b].remove(z)
    c4_pair = None
    for _ in range(100):
        cands = []
        ok = True
        for _s in range(2):
            bc = {b: list(v) for b, v in bp.items()}; wc = {b: list(v) for b, v in wp.items()}
            for b in range(12):
                rng.shuffle(bc[b]); rng.shuffle(wc[b])
            ct = []
            for _ in range(25):
                ba = sorted([b for b in range(12) if bc[b]], key=lambda b: len(bc[b]), reverse=True)
                if len(ba) < 2:
                    ok = False; break
                b1 = ba[0]
                b2 = rng.choice([b for b in ba[1:] if len(bc[b]) == len(bc[ba[1]])])
                wa = sorted([b for b in range(12) if wc[b] and b not in (b1, b2)], key=lambda b: len(wc[b]), reverse=True)
                if len(wa) < 2:
                    ok = False; break
                w1 = wa[0]
                w2 = rng.choice([b for b in wa[1:] if len(wc[b]) == len(wc[wa[1]])])
                ct.append((bc[b1].pop(), wc[w1].pop(), bc[b2].pop(), wc[w2].pop()))
            cands.append(ct)
        if not ok:
            continue
        cols0 = [(0, 1), (1, 2), (2, 3), (3, 4), (5, 6), (6, 7), (7, 8), (8, 9)]
        for off, bl, wl, ct in [(10, [0, 1, 2, 5, 6, 7], [0, 0, 1, 2, 3, 4], cands[0]),
                                (46, [3, 4, 4, 8, 9, 9], [5, 5, 6, 7, 8, 9], cands[1])]:
            for kind, idx, x, y, z in c3_t:
                cols0.append((bl[idx], x + off, y + off, z + off) if kind == "B" else (x + off, wl[idx], y + off, z + off))
            for a, b, c, d in ct:
                cols0.append((a + off, b + off, c + off, d + off))
        if rank_q(make_d_matrix(cols0, 82), 82, 82) == 81:
            c4_pair = cands
            break
    assert c4_pair is not None

    k = 82 + 24 * ell
    cols = [(0, 1), (1, 2), (2, 3), (3, 4), (5, 6), (6, 7), (7, 8), (8, 9)]
    nxt = 82

    def run_b(init_tr):
        nonlocal nxt
        cur = list(init_tr)
        for _ in range(ell):
            a, b, c = nxt, nxt + 1, nxt + 2; nxt += 3
            cols.extend([(cur[0], b, a, c), (cur[1], a, b, c), (cur[2], a, c, b)])
            cur = [a, b, c]
        return cur

    def run_w(init_tr):
        nonlocal nxt
        cur = list(init_tr)
        for _ in range(ell):
            a, b, c = nxt, nxt + 1, nxt + 2; nxt += 3
            cols.extend([(b, cur[0], c, a), (a, cur[1], c, b), (a, cur[2], b, c)])
            cur = [a, b, c]
        return cur

    rabi = run_b([0, 1, 2]) + run_b([5, 6, 7])
    rawi = run_w([0, 0, 1]) + run_w([2, 3, 4])
    rbbi = run_b([3, 4, 4]) + run_b([8, 9, 9])
    rbwi = run_w([5, 5, 6]) + run_w([7, 8, 9])
    for off, bl, wl, ct in [(10, rabi, rawi, c4_pair[0]), (46, rbbi, rbwi, c4_pair[1])]:
        for kind, idx, x, y, z in c3_t:
            cols.append((bl[idx], x + off, y + off, z + off) if kind == "B" else (x + off, wl[idx], y + off, z + off))
        for a, b, c, d in ct:
            cols.append((a + off, b + off, c + off, d + off))
    assert nxt == k and len(cols) == k
    return cols, k


# ---------------------------------------------------------------------------
# 3. Native 4-colour crystallizations & unnamed persistent-jump round-trip
# ---------------------------------------------------------------------------

def components(table, colours):
    comp_id, parts = {}, []
    for start in sorted(table):
        if start in comp_id:
            continue
        idx = len(parts)
        part, stack = set(), [start]
        comp_id[start] = idx
        while stack:
            x = stack.pop()
            part.add(x)
            for c in colours:
                y = table[x][c]
                if y not in comp_id:
                    comp_id[y] = idx
                    stack.append(y)
        parts.append(part)
    return comp_id, parts


def ordered_cycle(table, start_flag, c_even, c_odd, signs):
    f0 = start_flag if signs[start_flag] == 0 else table[start_flag][c_odd]
    assert signs[f0] == 0
    cyc, cur, step = [], f0, 0
    while True:
        cyc.append(cur)
        cur = table[cur][c_even if step % 2 == 0 else c_odd]
        step += 1
        if cur == f0 and step % 2 == 0:
            break
        assert step <= len(table) + 4
    return cyc


def verify_contracted_manifold_chart(table, signs):
    n = len(table)
    assert n % 2 == 0
    for x, mates in table.items():
        assert len(mates) == 4
        for c, y in enumerate(mates):
            assert table[y][c] == x and signs[x] != signs[y]
    for omitted in range(4):
        triple = tuple(c for c in range(4) if c != omitted)
        assert len(components(table, triple)[1]) == 1
        returns = sum(len(components(table, pair)[1]) for pair in itertools.combinations(triple, 2))
        assert returns - n // 2 == 2


def insert_reverse_dipole(table, signs, pair_colours, cut_e1, cut_e2):
    p0, p1 = pair_colours
    u1, v1, q0 = cut_e1
    u2, v2, q1 = cut_e2
    assert q0 != q1
    assert table[u1][q0] == v1 and table[u2][q1] == v2
    assert signs[u1] == signs[u2] and signs[v1] == signs[v2] and signs[u1] != signs[v1]
    x = max(table) + 1
    y = x + 1
    signs[x] = 1 - signs[u1]
    signs[y] = 1 - signs[v1]
    table[x] = [None] * 4
    table[y] = [None] * 4
    table[x][p0] = table[x][p1] = y
    table[y][p0] = table[y][p1] = x
    table[x][q0] = u1; table[u1][q0] = x
    table[x][q1] = u2; table[u2][q1] = x
    table[y][q0] = v1; table[v1][q0] = y
    table[y][q1] = v2; table[v2][q1] = y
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
    return {i: [c0[i], c1[i], c2[i], c3[i]] for i in range(8)}, {i: i % 2 for i in range(8)}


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
        shift = rng.randrange(0, m, 2)
        cyc = cyc[shift:] + cyc[:shift]
        if m == 2 or rng.random() < 0.5:
            insert_reverse_dipole(table, signs, (p0, p1), (cyc[0], cyc[-1], q1), (cyc[0], cyc[1], q0))
        else:
            insert_reverse_dipole(table, signs, (p0, p1), (cyc[0], cyc[-1], q1), (cyc[2], cyc[3], q0))
    return normalize_crystallization(table, signs)


def build_normalized_22_module(offset=0):
    n = 10
    table = {
        i: [(-1 - i) % n, (1 - i) % n, i + (1 if i % 2 == 0 else -1), (i + (1 if i % 2 else -1)) % n]
        for i in range(n)
    }
    a, b = 10, 11
    table[a] = [b, b, 5, 9]
    table[b] = [a, a, 4, 0]
    table[4][2] = b; table[5][2] = a; table[9][3] = a; table[0][3] = b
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
    conn_id = c01_map[a + offset]
    assert c01_map[b + offset] == conn_id and len(c01_parts[conn_id]) == 2
    interior_ids = {idx for idx in range(len(c01_parts)) if idx != conn_id}
    assert len(interior_ids) == 6
    interior_flags = set().union(*(c01_parts[idx] for idx in interior_ids))
    assert len(interior_flags) == 20
    return out, out_signs, a + offset, b + offset, interior_flags


def build_dual_protected_s3_chain(m):
    """
    Proposition 2: N = 44m - 2 flag contracted S^3 2/4-flag crystallization G_m^dual
    with k = 14m - 1 returns and m disjoint 6-row closed-complement blocks on BOTH 23 and 01!
    """
    tab_a, sgn_a, stop_01, prev_r_a = {}, {}, [], None
    for idx in range(m):
        mt, ms, la, rb, sf = build_normalized_22_module(idx * 100)
        tab_a.update(mt); sgn_a.update(ms); stop_01.append(sf)
        if prev_r_a is not None:
            rm, lm = list(tab_a[prev_r_a]), list(tab_a[la])
            s2, s3 = (rm[2], lm[2], 2), (rm[3], lm[3], 3)
            for c in range(4):
                tab_a[rm[c]][c] = lm[c]; tab_a[lm[c]][c] = rm[c]
            del tab_a[prev_r_a], tab_a[la], sgn_a[prev_r_a], sgn_a[la]
            insert_reverse_dipole(tab_a, sgn_a, (0, 1), s2, s3)
        prev_r_a = rb

    tab_b0, sgn_b, stop_23, prev_r_b, first_la_b = {}, {}, [], None, None
    for idx in range(m):
        mt, ms, la, rb, sf = build_normalized_22_module(10000 + idx * 100)
        if idx == 0:
            first_la_b = la
        tab_b0.update(mt); sgn_b.update(ms); stop_23.append(sf)
        if prev_r_b is not None:
            rm, lm = list(tab_b0[prev_r_b]), list(tab_b0[la])
            s2, s3 = (rm[2], lm[2], 2), (rm[3], lm[3], 3)
            for c in range(4):
                tab_b0[rm[c]][c] = lm[c]; tab_b0[lm[c]][c] = rm[c]
            del tab_b0[prev_r_b], tab_b0[la], sgn_b[prev_r_b], sgn_b[la]
            insert_reverse_dipole(tab_b0, sgn_b, (0, 1), s2, s3)
        prev_r_b = rb

    tab_b = {f: [mates[2], mates[3], mates[0], mates[1]] for f, mates in tab_b0.items()}
    splice_b = first_la_b if sgn_b[first_la_b] != sgn_a[prev_r_a] else prev_r_b
    assert sgn_b[splice_b] != sgn_a[prev_r_a]

    tab, sgn = {}, {}
    tab.update(tab_a); tab.update(tab_b)
    sgn.update(sgn_a); sgn.update(sgn_b)
    rm, lm = list(tab[prev_r_a]), list(tab[splice_b])
    for c in range(4):
        tab[rm[c]][c] = lm[c]; tab[lm[c]][c] = rm[c]
    del tab[prev_r_a], tab[splice_b], sgn[prev_r_a], sgn[splice_b]

    remap = {old: idx for idx, old in enumerate(sorted(tab))}
    tab_clean = {remap[o]: [remap[x] for x in v] for o, v in tab.items()}
    sgn_clean = {remap[o]: sgn[o] for o in tab}
    stop_23_clean = [{remap[f] for f in sf} for sf in stop_23]
    stop_01_clean = [{remap[f] for f in sf} for sf in stop_01]
    return tab_clean, sgn_clean, stop_23_clean, stop_01_clean


def encode_and_decode_cascade_bypass_roundtrip(table, signs, rng_seed=0, branch_stats=None):
    """
    Full unnamed transposed-chart (M_0, M_1) persistent-jump + parenthesis encoder &
    order-free decoder using Theorem 1's cascade_bypass_bootstrap seed selector!
    """
    verify_contracted_manifold_chart(table, signs)
    rng = random.Random(rng_seed)
    c23_map, c23_parts = components(table, (2, 3))
    c01_map, c01_parts = components(table, (0, 1))
    k = len(c23_parts)
    assert len(c01_parts) == k
    assert all(len(p) in (2, 4) for p in c01_parts)
    assert all(len(p) in (2, 4) for p in c23_parts)

    row_cycles_m0 = [ordered_cycle(table, min(p), 2, 3, signs) for p in c23_parts]
    flag_to_m0 = {f: (r_id, s_idx) for r_id, cyc in enumerate(row_cycles_m0) for s_idx, f in enumerate(cyc)}
    col_flag_cycles = [ordered_cycle(table, min(p), 0, 1, signs) for p in c01_parts]
    cols_abstract = [tuple(c23_map[f] for f in cyc) for cyc in col_flag_cycles]

    seeds = cascade_bypass_bootstrap(cols_abstract, k, root=0, branch_stats=branch_stats)
    if k >= 2:
        assert len(seeds) <= (7 * k + 3) // 11

    def try_simulate_circle(c_idx, known_set, committed_cancels):
        cyc = col_flag_cycles[c_idx]
        m = len(cyc)
        killed = set().union(*(kset for _, _, kset in committed_cancels)) if committed_cancels else set()
        new_cancels = []
        while True:
            surv = [idx for idx in range(m) if idx not in killed]
            unk_pos = [pos for pos, idx in enumerate(surv) if c23_map[cyc[idx]] not in known_set]
            if not unk_pos:
                return None
            if len(unk_pos) == 1:
                up = unk_pos[0]
                return c23_map[cyc[surv[up]]], cyc[surv[(up + 1) % len(surv)]], cyc[surv[(up - 1) % len(surv)]], new_cancels
            nu = len(unk_pos)
            for j in range(nu):
                p1, p2 = unk_pos[j], unk_pos[(j + 1) % nu]
                if ((p2 - p1 - 1) % len(surv)) % 2 == 1 and c23_map[cyc[surv[p1]]] == c23_map[cyc[surv[p2]]]:
                    return c23_map[cyc[surv[p1]]], cyc[surv[(p1 + 1) % len(surv)]], cyc[surv[(p2 - 1) % len(surv)]], new_cancels
            did_cancel = False
            for j in range(nu):
                p1, p2 = unk_pos[j], unk_pos[(j + 1) % nu]
                if p1 != p2:
                    i1, i2 = surv[p1], surv[p2]
                    if c23_map[cyc[i1]] == c23_map[cyc[i2]] and signs[cyc[i1]] != signs[cyc[i2]]:
                        arc, cur_i = set(), i1
                        while True:
                            arc.add(cur_i)
                            if cur_i == i2:
                                break
                            cur_i = (cur_i + 1) % m
                        killed |= arc
                        new_cancels.append((cyc[i1], cyc[i2], arc))
                        did_cancel = True
                        break
            if not did_cancel:
                return None

    # Build persistent cancellation & odd-run witness history from `seeds`!
    k_cur = set(seeds)
    cancels_cur = {c: [] for c in range(k)}
    all_witnesses = []
    changed = True
    while changed:
        changed = False
        for c_idx in range(k):
            res = try_simulate_circle(c_idx, k_cur, cancels_cur[c_idx])
            if res is not None:
                t_row, wf, wl, new_c = res
                cancels_cur[c_idx].extend(new_c)
                all_witnesses.append((c_idx, wf, wl, t_row))
                k_cur.add(t_row)
                changed = True
                break
    assert len(k_cur) == k

    open_paren_flags, close_paren_flags = set(), set()
    for _, wf, wl, _ in all_witnesses:
        assert wf not in open_paren_flags and wl not in close_paren_flags
        open_paren_flags.add(wf); close_paren_flags.add(wl)

    jump_m0_flag, jump_m1_flag, used_jump_endpoints = {}, {}, set()
    for c_idx in range(k):
        for pf, qf, _ in cancels_cur[c_idx]:
            assert pf not in used_jump_endpoints and qf not in used_jump_endpoints
            assert pf not in open_paren_flags and pf not in close_paren_flags
            assert qf not in open_paren_flags and qf not in close_paren_flags
            assert c23_map[pf] == c23_map[qf]
            used_jump_endpoints.update((pf, qf))
            if signs[pf] == 0 and signs[qf] == 1:
                jump_m1_flag[pf] = qf; jump_m1_flag[qf] = pf
            else:
                assert signs[pf] == 1 and signs[qf] == 0
                jump_m0_flag[pf] = qf; jump_m0_flag[qf] = pf

    # Build unnamed charts M_0 and M_1 under random row permutation pi and dihedral slot offsets
    pi = list(range(k))
    rng.shuffle(pi)
    row_cycles_m1 = [None] * k
    secret_align, flag_to_m1 = {}, {}
    for r0 in range(k):
        r1 = pi[r0]
        cyc0 = row_cycles_m0[r0]
        rlen = len(cyc0)
        off = rng.choice(list(range(0, rlen, 2)))
        d = rng.choice((1, -1))
        secret_align[r0] = (off, d)
        cyc1 = [None] * rlen
        for s0, f in enumerate(cyc0):
            s1 = (off + d * s0) % rlen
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

    l1 = [len(c) for c in row_cycles_m1]
    c1_m1, jumps_m1 = {}, {}
    for f, slot1 in flag_to_m1.items():
        c1_m1[slot1] = flag_to_m1[table[f][1]]
        if f in jump_m1_flag:
            jumps_m1[slot1] = flag_to_m1[jump_m1_flag[f]]

    reg_pi = {r0: pi[r0] for r0 in seeds}
    inv_reg_pi = {r1: r0 for r0, r1 in reg_pi.items()}

    def to_m1(slot0):
        r0, s0 = slot0
        if r0 not in reg_pi:
            return None
        r1 = reg_pi[r0]
        off, d = secret_align[r0]
        return r1, (off + d * s0) % l1[r1]

    def to_m0_known(slot1, r0):
        _, s1 = slot1
        off, d = secret_align[r0]
        return r0, (d * (s1 - off)) % l0[r0]

    def step_forward(slot0):
        if sign_m0[slot0] == 0:
            cur = c0_m0[slot0]
            while cur in jumps_m0:
                cur = c0_m0[jumps_m0[cur]]
            return "M0", cur
        slot1 = to_m1(slot0)
        if slot1 is None:
            return None
        cur1 = c1_m1[slot1]
        while cur1 in jumps_m1:
            cur1 = c1_m1[jumps_m1[cur1]]
        return "M1", cur1

    def step_backward(slot0):
        if sign_m0[slot0] == 0:
            slot1 = to_m1(slot0)
            if slot1 is None:
                return None
            cur1 = c1_m1[slot1]
            while cur1 in jumps_m1:
                cur1 = c1_m1[jumps_m1[cur1]]
            return "M1", cur1
        cur0 = c0_m0[slot0]
        while cur0 in jumps_m0:
            cur0 = c0_m0[jumps_m0[cur0]]
        return "M0", cur0

    open_list = list(open_m0)
    rng.shuffle(open_list)
    while len(reg_pi) < k:
        progressed = False
        for start0 in open_list:
            if start0[0] not in reg_pi:
                continue
            cur0, depth, ok_walk, steps = start0, 0, True, 0
            while True:
                steps += 1
                if steps > len(table) + 2 or cur0[0] not in reg_pi:
                    ok_walk = False; break
                if cur0 in open_m0:
                    depth += 1
                if cur0 in close_m0:
                    depth -= 1
                    if depth == 0:
                        end0 = cur0; break
                res = step_forward(cur0)
                if res is None:
                    ok_walk = False; break
                tag, nxt = res
                if tag == "M0":
                    cur0 = nxt
                else:
                    if nxt[0] not in inv_reg_pi:
                        ok_walk = False; break
                    cur0 = to_m0_known(nxt, inv_reg_pi[nxt[0]])
            if not ok_walk:
                continue
            in_exit = step_backward(start0)
            out_exit = step_forward(end0)
            assert in_exit is not None and out_exit is not None and {in_exit[0], out_exit[0]} == {"M0", "M1"}
            s_m0 = in_exit[1] if in_exit[0] == "M0" else out_exit[1]
            s_m1 = in_exit[1] if in_exit[0] == "M1" else out_exit[1]
            if s_m0[0] not in reg_pi:
                reg_pi[s_m0[0]] = s_m1[0]
                inv_reg_pi[s_m1[0]] = s_m0[0]
                progressed = True
        assert progressed

    assert [reg_pi[r0] for r0 in range(k)] == pi
    for f, mates in table.items():
        s0 = flag_to_m0[f]
        m1_in_1 = c1_m1[to_m1(s0)]
        recon = [c0_m0[s0], to_m0_known(m1_in_1, inv_reg_pi[m1_in_1[0]]), c2_m0[s0], c3_m0[s0]]
        assert recon == [flag_to_m0[m] for m in mates]
    return len(seeds), k, len(used_jump_endpoints) // 2


# ---------------------------------------------------------------------------
# 4. Suite 3: Theorem 2 Even-Torsion (3/7)k+1 Barrier & Non-Realizability
# ---------------------------------------------------------------------------

def verify_theorem2_barrier_and_nonrealizability():
    # (a) k = 7m even-torsion QHS^3 hub-ring barrier
    for m in range(1, 5):
        k = 7 * m
        cols = []
        for i in range(m):
            hi, hip1 = i, (i + 1) % m
            b = m + 6 * i
            r1, r2, r3, r4, r5, r6 = b, b + 1, b + 2, b + 3, b + 4, b + 5
            cols.extend([
                (r6, r3, hi, r4),    # c0
                (r3, r6, r1, r5),    # c1
                (r1, r3, r4, r2),    # c2
                (r6, r4, r3, hi),    # c3
                (r2, r1, hi, r5),    # c4
                (r2, hip1, r5, r1),  # c5
                (r5, r2, r4, r6),    # c6
            ])
        b_cnt, w_cnt = [0] * k, [0] * k
        for col in cols:
            b_cnt[col[0]] += 1; b_cnt[col[2]] += 1
            w_cnt[col[1]] += 1; w_cnt[col[3]] += 1
        assert all(x == 2 for x in b_cnt) and all(x == 2 for x in w_cnt)
        dm = make_d_matrix(cols, k)
        assert rank_q(dm, k, k) == 7 * m - 1
        assert rank_f2(dm, k, k) == 5 * m - 1

        # Verify explicit Q-linear combinations on block 0 when m >= 2:
        if m == 2:
            v = [ [Fraction(dm[r][j]) for r in range(k)] for j in range(7) ]
            def lincomb(weights):
                return [sum(Fraction(w) * v[j][r] for j, w in enumerate(weights)) for r in range(k)]
            def unit_diff(r_a, r_b):
                u = [Fraction(0)] * k
                u[r_a] += 1; u[r_b] -= 1
                return u
            hi, hip1 = 0, 1
            r1, r2, r3, r4, r5, r6 = 2, 3, 4, 5, 6, 7
            assert lincomb([1, 1, 1, 1, 1, 1, 1]) == unit_diff(hi, hip1)
            assert lincomb([Fraction(-1, 2), 0, 0, Fraction(1, 2), 0, 0, 0]) == unit_diff(r3, hi)
            assert lincomb([Fraction(1, 2), 0, 0, Fraction(1, 2), 0, 0, 0]) == unit_diff(r6, r4)
            assert lincomb([-1, Fraction(-1, 2), Fraction(1, 2), 0, 0, 0, Fraction(-1, 2)]) == unit_diff(r4, hi)
            assert lincomb([Fraction(-1, 2), 0, 0, Fraction(-1, 2), -1, 0, -1]) == unit_diff(r1, hi)
            assert lincomb([Fraction(-1, 2), Fraction(-1, 2), Fraction(-1, 2), Fraction(-1, 2), -1, 0, Fraction(-1, 2)]) == unit_diff(r5, hi)
            assert lincomb([-1, Fraction(-1, 2), Fraction(-1, 2), -1, -1, 0, Fraction(-3, 2)]) == unit_diff(r2, hi)

        if m <= 2:
            opt_r = exact_min_seeds(cols, k)
            assert opt_r == 3 * m + 1, f"Expected 3m+1={3*m+1} at m={m}, got {opt_r}"
        s_bypass = cascade_bypass_bootstrap(cols, k, root=0)
        assert len(s_bypass) <= (7 * k + 3) // 11

    # (b) Exhaustive 4-colour crystallization non-realizability at k = 5 (1,024) and k = 7 (16,384)
    def exhaustive_4colour_euler_sweep(cols, k):
        n_flags = 4 * k
        s = 2 * k
        flags_b = {r: [] for r in range(k)}
        flags_w = {r: [] for r in range(k)}
        for cid, c in enumerate(cols):
            for p, r in enumerate(c):
                (flags_b if p % 2 == 0 else flags_w)[r].append(4 * cid + p)

        def count_cycles(tab, a, b):
            seen = [False] * n_flags
            cnt = 0
            for st in range(n_flags):
                if not seen[st]:
                    cnt += 1
                    x = st
                    while not seen[x]:
                        seen[x] = True; x = tab[x][a]
                        if seen[x]:
                            break
                        seen[x] = True; x = tab[x][b]
            return cnt

        def is_conn(tab, tr):
            seen = [False] * n_flags
            seen[0] = True
            stk, cnt = [0], 1
            while stk:
                x = stk.pop()
                for c in tr:
                    y = tab[x][c]
                    if not seen[y]:
                        seen[y] = True; cnt += 1; stk.append(y)
            return cnt == n_flags

        total_checked = 0
        valid_cryst = 0
        max_cross_cycles = 0
        max_min_chi_conn = -999
        tab = [[0] * 4 for _ in range(n_flags)]
        for cm in range(1 << k):
            for cid in range(k):
                b = 4 * cid
                ca, cb = (0, 1) if ((cm >> cid) & 1) == 0 else (1, 0)
                tab[b][ca] = b + 1; tab[b + 1][ca] = b; tab[b + 2][ca] = b + 3; tab[b + 3][ca] = b + 2
                tab[b + 1][cb] = b + 2; tab[b + 2][cb] = b + 1; tab[b + 3][cb] = b; tab[b][cb] = b + 3
            for rm in range(1 << k):
                total_checked += 1
                for r in range(k):
                    b0, b1 = flags_b[r]; w0, w1 = flags_w[r]
                    if ((rm >> r) & 1) == 0:
                        tab[b0][2] = w0; tab[w0][2] = b0; tab[b1][2] = w1; tab[w1][2] = b1
                        tab[w0][3] = b1; tab[b1][3] = w0; tab[w1][3] = b0; tab[b0][3] = w1
                    else:
                        tab[b0][2] = w1; tab[w1][2] = b0; tab[b1][2] = w0; tab[w0][2] = b1
                        tab[w1][3] = b1; tab[b1][3] = w1; tab[w0][3] = b0; tab[b0][3] = w0
                c02 = count_cycles(tab, 0, 2)
                c12 = count_cycles(tab, 1, 2)
                c03 = count_cycles(tab, 0, 3)
                c13 = count_cycles(tab, 1, 3)
                cross_sum = c02 + c12 + c03 + c13
                if cross_sum > max_cross_cycles:
                    max_cross_cycles = cross_sum
                if all(is_conn(tab, tr) for tr in [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]):
                    chis = [
                        k + c02 + c12 - s,
                        k + c03 + c13 - s,
                        k + c02 + c03 - s,
                        k + c12 + c13 - s,
                    ]
                    mc = min(chis)
                    if mc > max_min_chi_conn:
                        max_min_chi_conn = mc
                    if all(ch == 2 for ch in chis):
                        valid_cryst += 1
        return total_checked, valid_cryst, max_cross_cycles, max_min_chi_conn

    cols5 = [(0, 1, 2, 3), (1, 2, 3, 4), (2, 3, 4, 0), (3, 4, 0, 1), (4, 0, 1, 2)]
    n5, v5, mc5, chi5 = exhaustive_4colour_euler_sweep(cols5, 5)
    assert n5 == 1024 and v5 == 0 and mc5 == 12 and chi5 <= 0

    cols7 = [
        (6, 3, 0, 4), (3, 6, 1, 5), (1, 3, 4, 2), (6, 4, 3, 0),
        (2, 1, 0, 5), (2, 0, 5, 1), (5, 2, 4, 6),
    ]
    n7, v7, _, chi7 = exhaustive_4colour_euler_sweep(cols7, 7)
    assert n7 == 16384 and v7 == 0 and chi7 <= 0


# ---------------------------------------------------------------------------
# 5. Main execution
# ---------------------------------------------------------------------------

def main():
    t0 = time.time()
    branch_stats = {
        "step_1_ge_2": 0,
        "step_2_ge_4": 0,
        "step_2_eq_3_non_cascade": 0,
        "step_3_bypass_branch1": 0,
        "step_4_bypass_branch2": 0,
    }

    # --- Suite 1: Step-by-step Psi invariant across random rank-(k-1) incidence systems + Proposition 1 cascades ---
    rng = random.Random(314159)
    random_rank_systems_tested = 0
    for k in range(2, 16):
        for trial in range(110):
            h = [2] * k
            if trial % 3 == 0 and k >= 3:
                for idx in rng.sample(range(k), rng.randint(1, k // 2)):
                    h[idx] = 1
            s = sum(h)
            g = [2] * (s - k) + [1] * (2 * k - s)
            rng.shuffle(g)
            bp, wp = [], []
            for r in range(k):
                bp.extend([r] * h[r]); wp.extend([r] * h[r])
            rng.shuffle(bp); rng.shuffle(wp)
            cols = []
            bi = wi = 0
            for glen in g:
                if glen == 1:
                    cols.append((bp[bi], wp[wi])); bi += 1; wi += 1
                else:
                    cols.append((bp[bi], wp[wi], bp[bi + 1], wp[wi + 1])); bi += 2; wi += 2
            dm = make_d_matrix(cols, k)
            if rank_q(dm, k, k) != k - 1:
                continue
            random_rank_systems_tested += 1
            cascade_bypass_bootstrap(cols, k, root=0, branch_stats=branch_stats)
    assert random_rank_systems_tested >= 500

    # Exercise synthetic Lemma 2(1) 3-seed cascade-bypass branch:
    cols_b1, k_b1 = build_prop1_two_cascade_barrier(1, force_branch1_3seed=True)
    cascade_bypass_bootstrap(cols_b1, k_b1, root=0, branch_stats=branch_stats)

    # Proposition 1(1): 4-regular single-cascade over F2 and Q
    for ell in (0, 1, 2, 5, 10):
        cols1, k1 = build_prop1_single_cascade_f2_q(ell)
        dm1 = make_d_matrix(cols1, k1)
        assert rank_f2(dm1, k1, k1) == k1 - 1 and rank_q(dm1, k1, k1) == k1 - 1
        if ell <= 2:
            assert reduced_cofactor_det(dm1, k1) % 2 != 0
        assert greedy_1step_max_gain_tiebreak_high(cols1, k1, 0) == 2 * ell + 9
        s_thm1 = cascade_bypass_bootstrap(cols1, k1, root=0, branch_stats=branch_stats)
        assert len(s_thm1) == 8

    # Proposition 1(2a): Two-cascade barrier-root family (|det| = 39 * 4^(2*ell))
    for ell in (0, 1, 2, 4, 8):
        cols2, k2 = build_prop1_two_cascade_barrier(ell)
        dm2 = make_d_matrix(cols2, k2)
        assert rank_q(dm2, k2, k2) == k2 - 1
        if ell <= 3:
            assert abs(reduced_cofactor_det(dm2, k2)) == 39 * (4 ** (2 * ell))
        if ell >= 1:
            sr_s, sr_fc = single_root_cascade_avoiding_greedy(cols2, k2, 0)
            assert sr_s == 4 * ell + 4 and sr_fc >= 1
        s_thm1 = cascade_bypass_bootstrap(cols2, k2, root=0, branch_stats=branch_stats)
        if ell >= 2 and ell % 2 == 0:
            assert len(s_thm1) == 3 * ell + 3
        assert len(s_thm1) <= (7 * k2 + 3) // 11

    # Proposition 1(2b): Eight-cascade bipartite-sink ring (all 106 roots forced at ell=1!)
    cols8_0, k8_0 = build_prop1_eight_cascade_ring(0)
    det8_0 = abs(reduced_cofactor_det(make_d_matrix(cols8_0, k8_0), k8_0))
    assert det8_0 > 0
    cols8_1, k8_1 = build_prop1_eight_cascade_ring(1)
    dm8_1 = make_d_matrix(cols8_1, k8_1)
    assert abs(reduced_cofactor_det(dm8_1, k8_1)) == (4 ** 8) * det8_0
    all_fc = [single_root_cascade_avoiding_greedy(cols8_1, k8_1, rt)[1] for rt in range(k8_1)]
    assert min(all_fc) >= 1, "Expected every single root to hit >=1 forced cascade on 8-cascade ring!"
    for rt in (0, 5, 10, 46, 82):
        cascade_bypass_bootstrap(cols8_1, k8_1, root=rt, branch_stats=branch_stats)

    # Confirm ALL 5 branches of Theorem 1 / Lemma 1 / Lemma 2 were exercised!
    for b_key, b_cnt in branch_stats.items():
        assert b_cnt > 0, f"Algorithm branch {b_key} was not exercised!"
    print(
        f"[OK] Suite 1: Psi invariant & floor((7k+3)/11) verified on {random_rank_systems_tested} random rank-(k-1) incidence systems "
        f"+ all 3 Prop 1 cascade families (branches={branch_stats})."
    )

    # --- Suite 2: Full unnamed persistent-jump round-trip decoding + Proposition 2 ---
    total_roundtrips = 0
    total_jumps = 0
    for idx in range(25):
        tab, sgn = build_random_dipole_sphere(steps=6 + (idx % 10), seed=500 + idx)
        _, _, nj = encode_and_decode_cascade_bypass_roundtrip(
            tab, sgn, rng_seed=800 + idx, branch_stats=branch_stats
        )
        total_roundtrips += 1
        total_jumps += nj
    assert total_jumps > 0

    rp3_tab, rp3_sgn = build_rp3_crystallization()
    cur_tab, cur_sgn = rp3_tab, rp3_sgn
    for t in range(1, 6):
        if t > 1:
            cur_tab, cur_sgn = connected_sum(cur_tab, cur_sgn, rp3_tab, rp3_sgn)
        ntab, nsgn = normalize_crystallization(cur_tab, cur_sgn)
        c23_m, c23_p = components(ntab, (2, 3))
        _, c01_p = components(ntab, (0, 1))
        k_rp = len(c23_p)
        dm_rp = [[0] * k_rp for _ in range(k_rp)]
        for cid, p in enumerate(c01_p):
            for f in p:
                dm_rp[c23_m[f]][cid] += 1 if nsgn[f] == 0 else -1
        assert rank_q(dm_rp, k_rp, k_rp) == k_rp - 1
        assert rank_f2(dm_rp, k_rp, k_rp) == k_rp - 1 - t
        encode_and_decode_cascade_bypass_roundtrip(ntab, nsgn, rng_seed=100 + t)
        total_roundtrips += 1

    for m in range(1, 5):
        dtab, dsgn, stop23, stop01 = build_dual_protected_s3_chain(m)
        assert len(dtab) == 44 * m - 2
        if regina is not None and m <= 2:
            tri = regina.Triangulation3()
            cells = {x: tri.newTetrahedron() for x in dtab}
            for x, mates in dtab.items():
                for c, y in enumerate(mates):
                    if x < y:
                        cells[x].join(c, cells[y], regina.Perm4())
            assert tri.isValid() and tri.isClosed() and tri.isOrientable()
            assert tri.countVertices() == 4 and tri.isSphere()

        for tab_side, stops in [(dtab, stop23), ({f: [v[2], v[3], v[0], v[1]] for f, v in dtab.items()}, stop01)]:
            c23_m, c23_p = components(tab_side, (2, 3))
            _, c01_p = components(tab_side, (0, 1))
            kd = len(c23_p)
            assert kd == 14 * m - 1
            cols_d = [tuple(c23_m[f] for f in ordered_cycle(tab_side, min(p), 0, 1, dsgn)) for p in c01_p]
            # Verify all m 6-row interior blocks are pairwise disjoint and have cl(V \ Rhat_j) == V \ Rhat_j!
            row_blocks = [{c23_m[f] for f in sf} for sf in stops]
            assert all(len(rb) == 6 for rb in row_blocks)
            assert len(set().union(*row_blocks)) == 6 * m
            for rb in row_blocks:
                comp_set = set(range(kd)) - rb
                assert closure(cols_d, comp_set) == comp_set
            if m <= 2:
                assert exact_min_seeds(cols_d, kd) == m
            _, _, nj = encode_and_decode_cascade_bypass_roundtrip(tab_side, dsgn, rng_seed=900 + 10 * m)
            total_roundtrips += 1
            total_jumps += nj

    print(
        f"[OK] Suite 2: {total_roundtrips} unnamed persistent-jump round-trip decodings ({total_jumps} jump pairs) "
        f"+ Prop 2 dual-protected S^3 chain (m=1..4) verified."
    )

    # --- Suite 3: Theorem 2 Even-torsion (3/7)k+1 barrier & k=5,7 crystallization non-realizability ---
    verify_theorem2_barrier_and_nonrealizability()
    print("[OK] Suite 3: Theorem 2 k=7m (3m+1 seeds) barrier and exhaustive k=5 (1,024) & k=7 (16,384) non-realizability verified.")
    print(f"ALL CHECKS PASSED ({time.time() - t0:.2f}s).")


if __name__ == "__main__":
    main()
