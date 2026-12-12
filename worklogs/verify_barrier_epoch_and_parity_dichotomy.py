#!/usr/bin/env python3
r"""
Standalone verification for worklogs/barrier-epoch-row-seed-bound-and-parity-dichotomy.md.

Verifies:
1. Suite 1 (Barrier-Epoch Potential Phi_5, 5x6 Lemma 2, Priority-3a/3b Lemma 3, & Theorem 1 8/13 Bound):
   - Exhaustive check of all 546 ordered shore-balanced 5x6 matrices (83 unordered-pair classes) in
     Lemma 2(1) (100% annihilate a vector w in W over Q and satisfy rank_Q(M) <= 4).
   - Epoch-by-epoch verification of Lemma 1, Lemma 2, Lemma 3, 2*(Phi_5(K) - Phi_5(K_next)) >= 13*Delta_r,
     and |S| <= floor((8*k + 3)/13) across 550+ randomized mixed 2/4-flag and 4-regular QHS^3 systems
     (k = 2..22), exercising all 5 algorithm priority branches.
   - Verification across single-cascade F_2/Q, two-cascade barrier, and eight-cascade bipartite-sink
     ring families.
   - Explicit embedding of Remark 1's Subcase-A witness into a full rank-(k-1) 2/4-flag shore-balanced
     system (k = 18), confirming unmodified Round-2 cascade bypass hits (Delta_r = 5, Delta = 8,
     |D_killed| = 8, 2*Delta_Phi_5 = 64 < 65, Delta_Phi_6 = 40 = 8*5) while Priority 3a intercepts
     {4, 7, 8} subset (2, 4, 7, 8) in C_4(K) and registers all 8 rows in 3 seeds.

2. Suite 2 (Corollary 1 Unnamed Chart-Registration Round-Trip & Theorem 3 Sphere Chain G_m):
   - Full unnamed transposed-chart (M_0, M_1) persistent-jump + balanced-parenthesis encoder and
     randomized order-free decoder powered by Theorem 1's Enhanced Cascade-Bypass Epoch Algorithm
     across 25 random dipole-expanded normalized S^3 crystallizations, normalized #^t RP^3 even-torsion
     QHS^3 crystallizations (t = 1..5), and both orientations of Theorem 3's contracted S^3
     2/4-flag chain G_m (m = 1..6, N = 16m, k = 5m).
   - Exact verification on G_m of the Z_m-cyclic 5-column formula, all m disjoint 4-column 01-blocks
     B_j, all 2m cyclic 6-row 23-weld blocks W_{j,b} (m >= 2), explicit m-seed closures S_01 and S_23,
     exact r_23 == r_01 == m = k/5 for m = 1..4, and optional Regina S^3 recognition.

3. Suite 3 (Theorem 2: Exact (k+1)/2 Even-Torsion Pair-Chain Barrier & F_2-Parity Dichotomy):
   - Exact verification of D^(n) (k = 7 + 2n, n = 0..8): 4-regularity, shore balance,
     rank_Q(D^(n)) = 6 + 2n, |det| = 2^(n+2), rank_F2(D^(n)) = n + 4, explicit closing (n+4)-seed sets
     S_n, and exact_min_seeds == n + 4 = (k + 1)/2 for n = 0..6 (k = 7..19).
   - Exhaustive 4-colour completion sweeps of D^(0) at k = 7 (all 16,384 completions) and D^(1) at
     k = 9 (all 262,144 completions) via 4x colour-exchange symmetry: max Sigma_cross == 16, zero
     chi == 2 completions, and min_i chi(G_{hat_i}) <= -2*n across all connected completions.
   - Verification of Theorem 2(2): exhaustive closed-subset sweep across >= 40 randomized F_2-full-rank
     2/4-flag systems (>= 5 for every k in 3..10) confirming zero closed proper subsets K subsetneq V
     satisfy |V \ K| <= 2, single-column iterated closure domination over F_2-support across all
     7^4 = 2,401 cyclic columns in (R_i u {h})^4, and exhaustive enumeration of all 55,245 four-regular
     internal hypergraphs across all 5 hub-incidence profiles confirming 14,040 have F_2-rank 6,
     3,220 force >= 3 internal seeds, and 0 satisfy both.
"""

from __future__ import annotations

from fractions import Fraction
import itertools
import math
import random
import time

try:
    from regina import engine as regina  # type: ignore
except ImportError:
    regina = None


def check(cond: bool, msg: str = "Verification check failed") -> None:
    if not cond:
        raise AssertionError(msg)


# ---------------------------------------------------------------------------
# 1. Exact linear algebra and single-circle stateless persistent-word closure
# ---------------------------------------------------------------------------

def make_d_matrix(cols: list[tuple[int, ...]], k: int) -> list[list[int]]:
    dm = [[0] * k for _ in range(k)]
    for cid, col in enumerate(cols):
        for idx, r in enumerate(col):
            dm[r][cid] += 1 if idx % 2 == 0 else -1
    return dm


def rank_q(mat: list[list[int]], nrows: int, ncols: int) -> int:
    a = [list(mat[r][:ncols]) for r in range(nrows)]
    rank = 0
    for c in range(ncols):
        piv = next((r for r in range(rank, nrows) if a[r][c] != 0), None)
        if piv is None:
            continue
        a[rank], a[piv] = a[piv], a[rank]
        pv = a[rank][c]
        for r in range(rank + 1, nrows):
            fac = a[r][c]
            if fac != 0:
                g = math.gcd(pv, fac)
                p = pv // g
                f = fac // g
                row_r = a[r]
                row_rk = a[rank]
                for j in range(c, ncols):
                    row_r[j] = row_r[j] * p - f * row_rk[j]
                rg = 0
                for j in range(c + 1, ncols):
                    if row_r[j] != 0:
                        rg = math.gcd(rg, row_r[j])
                if rg > 1:
                    for j in range(c + 1, ncols):
                        row_r[j] //= rg
        rank += 1
    return rank


def reduced_cofactor_det(mat: list[list[int]], k: int) -> int:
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
    check(det.denominator == 1, f"Non-integral cofactor determinant {det}")
    return int(det)


def rank_f2(mat: list[list[int]], nrows: int, ncols: int) -> int:
    basis: dict[int, int] = {}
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


def simulate_circle_stateless(col: tuple[int, ...], known_set: set[int]) -> int | None:
    m = len(col)
    killed: set[int] = set()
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


def closure(cols: list[tuple[int, ...]], seed_set: set[int]) -> set[int]:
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


def exact_min_seeds(cols: list[tuple[int, ...]], k: int) -> int:
    full_mask = (1 << k) - 1
    cl_cache: dict[int, int] = {}

    def cl_mask(mask: int) -> int:
        if mask in cl_cache:
            return cl_cache[mask]
        s = {i for i in range(k) if (mask >> i) & 1}
        cm = 0
        for x in closure(cols, s):
            cm |= 1 << x
        cl_cache[mask] = cm
        return cm

    seen_best = {0: 0}
    layer_min_last: dict[int, int] = {}
    for v in range(k):
        cm = cl_mask(1 << v)
        if cm == full_mask:
            return 1
        if cm not in layer_min_last or v < layer_min_last[cm]:
            layer_min_last[cm] = v
    for x in layer_min_last:
        seen_best[x] = 1

    for r in range(2, k + 1):
        nxt_min_last: dict[int, int] = {}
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


def active_columns(cols: list[tuple[int, ...]], k_set: set[int]) -> set[int]:
    act: set[int] = set()
    for cid, col in enumerate(cols):
        d_sub: dict[int, int] = {}
        for idx, r in enumerate(col):
            if r not in k_set:
                d_sub[r] = d_sub.get(r, 0) + (1 if idx % 2 == 0 else -1)
        if any(v != 0 for v in d_sub.values()):
            act.add(cid)
    return act


def has_one_ge_two_step(cols: list[tuple[int, ...]], k: int, k_set: set[int]) -> int:
    if len(k_set) >= k:
        return 0
    for u in range(k):
        if u not in k_set and len(closure(cols, k_set | {u})) - len(k_set) >= 2:
            return 1
    return 0


def find_cascade_outgoing_cols(
    cols: list[tuple[int, ...]], k_set: set[int], triple: tuple[int, ...]
) -> dict[int, tuple[int, ...]] | None:
    t_set = set(triple)
    s3_cids = []
    for cid, col in enumerate(cols):
        if len(col) == 4:
            u_slots = [r for r in col if r not in k_set]
            if len(u_slots) == 3 and len(set(u_slots)) == 3 and set(u_slots) == t_set:
                s3_cids.append(cid)
    if len(s3_cids) != 3:
        return None
    if len(closure(cols, k_set | set(triple[:2]))) - len(k_set) != 3:
        return None
    out_map: dict[int, tuple[int, ...]] = {}
    out_cids: set[int] = set()
    for v in triple:
        other_cids = [cid for cid, col in enumerate(cols) if cid not in s3_cids and v in col]
        if len(other_cids) != 1:
            return None
        oc = other_cids[0]
        ocol = cols[oc]
        if len(ocol) != 4 or any(r in k_set for r in ocol) or len(set(ocol)) != 4:
            return None
        if set(ocol) & t_set != {v}:
            return None
        out_cids.add(oc)
        out_map[v] = ocol
    if len(out_cids) != 3:
        return None
    return out_map


# ---------------------------------------------------------------------------
# 2. Theorem 1: Enhanced Cascade-Bypass Epoch Algorithm & Phi_5 verification
# ---------------------------------------------------------------------------

def enhanced_cascade_bypass_bootstrap(
    cols: list[tuple[int, ...]],
    k: int,
    root: int = 0,
    branch_stats: dict[str, int] | None = None,
) -> list[int]:
    if k == 1:
        check(closure(cols, {root}) == {0}, "k=1 root failed closure")
        return [root]

    k_cur = closure(cols, {root})
    seeds = [root]
    t0 = 0
    while len(k_cur) < k and has_one_ge_two_step(cols, k, k_cur) == 1:
        rem = [u for u in range(k) if u not in k_cur]
        best = max(((len(closure(cols, k_cur | {u})) - len(k_cur), -u) for u in rem))
        check(best[0] >= 2, "Expected (1, >=2) step in initial phase")
        u_pick = -best[1]
        seeds.append(u_pick)
        k_cur = closure(cols, k_cur | {u_pick})
        t0 += 1
        if branch_stats is not None:
            branch_stats["step_1_ge_2"] = branch_stats.get("step_1_ge_2", 0) + 1

    if len(k_cur) < k:
        act0 = active_columns(cols, k_cur)
        u0 = k - len(k_cur)
        check(len(act0) >= u0 + 1, "Lemma 1(1) |C_act| >= u + 1 failed at K^(0)")
        phi5_0 = 5 * u0 - len(act0)
        check(phi5_0 <= 4 * u0 - 1 and 2 * phi5_0 <= 8 * k - 10 - 16 * t0, "Initial Phi_5 bound failed")

    while len(k_cur) < k:
        check(has_one_ge_two_step(cols, k, k_cur) == 0, "Epoch must start at I(K) == 0 barrier state")
        act_start = active_columns(cols, k_cur)
        u_start = k - len(k_cur)
        check(len(act_start) >= u_start + 1, "Lemma 1(1) failed at epoch start")
        phi5_start = 5 * u_start - len(act_start)

        # Verify Lemma 1(2): C_act(K) = C_3(K) u C_4(K), C_3(K) != empty, s_3(T) <= 3
        c3_triples: dict[tuple[int, ...], int] = {}
        c4_cols: list[tuple[int, ...]] = []
        for cid in sorted(act_start):
            col = cols[cid]
            check(len(col) == 4, "Lemma 1(2): active column at I(K)==0 must have length 4")
            u_slots = [r for r in col if r not in k_cur]
            k_slots = [r for r in col if r in k_cur]
            check(len(u_slots) in (3, 4) and len(set(u_slots)) == len(u_slots), "Lemma 1(2): distinct U-rows failed")
            if len(u_slots) == 3:
                check(len(k_slots) == 1, "Expected 1 K-slot in C_3(K)")
                tr = tuple(sorted(u_slots))
                c3_triples[tr] = c3_triples.get(tr, 0) + 1
            else:
                c4_cols.append(tuple(sorted(u_slots)))
        check(len(c3_triples) > 0, "Lemma 1(2): C_3(K) must be non-empty")
        check(all(cnt <= 3 for cnt in c3_triples.values()), "Lemma 1(2): s_3(T) <= 3 violated")
        check(u_start >= 4, "Lemma 1(2): u(K) >= 4 violated at barrier state")

        # Priority 1: (2, >= 4) step
        cand_pairs: set[tuple[int, int]] = set()
        for tr in c3_triples:
            for pair in itertools.combinations(tr, 2):
                cand_pairs.add(pair)
        for q4 in c4_cols:
            for pair in itertools.combinations(q4, 2):
                cand_pairs.add(pair)
        best2_ge4 = None
        for pair in sorted(cand_pairs):
            cl_p = closure(cols, k_cur | set(pair))
            g = len(cl_p) - len(k_cur)
            if g >= 4 and (best2_ge4 is None or g > best2_ge4[0]):
                best2_ge4 = (g, pair, cl_p)

        if best2_ge4 is not None:
            kind = "P1_2_ge_4"
            add_seeds = list(best2_ge4[1])
            k_mid = best2_ge4[2]
            if branch_stats is not None:
                branch_stats["P1_2_ge_4"] = branch_stats.get("P1_2_ge_4", 0) + 1
        else:
            # Priority 2: non-cascade (2, 3) step
            non_casc = []
            casc_list = []
            for tr, s3_cnt in sorted(c3_triples.items()):
                out_m = find_cascade_outgoing_cols(cols, k_cur, tr)
                if out_m is None:
                    cl_tr = closure(cols, k_cur | set(tr[:2]))
                    check(len(cl_tr) - len(k_cur) == 3, "Expected gain 3 on non-cascade C_3 triple")
                    ind1 = has_one_ge_two_step(cols, k, cl_tr)
                    if s3_cnt == 3:
                        check(ind1 == 1, "Lemma 1(4): non-cascade s_3(T)==3 must satisfy I(K u T) == 1")
                    non_casc.append((s3_cnt - ind1, s3_cnt, tr, cl_tr))
                else:
                    casc_list.append((tr, out_m))

            if non_casc:
                non_casc.sort()
                _, s3_cnt, tr, k_mid = non_casc[0]
                kind = f"P2_2_3_s3={s3_cnt}"
                add_seeds = list(tr[:2])
                if branch_stats is not None:
                    branch_stats["P2_2_3_non_cascade"] = branch_stats.get("P2_2_3_non_cascade", 0) + 1
            else:
                # Priority 3a: (3, >= 5) screen across 3-row subsets of active C_4(K) columns
                cand_3: set[tuple[int, int, int]] = set()
                for q4 in c4_cols:
                    for sub3 in itertools.combinations(q4, 3):
                        cand_3.add(sub3)
                best3_ge5 = None
                for sub3 in sorted(cand_3):
                    cl3 = closure(cols, k_cur | set(sub3))
                    g3 = len(cl3) - len(k_cur)
                    if g3 >= 5 and (best3_ge5 is None or g3 > best3_ge5[0]):
                        best3_ge5 = (g3, sub3, cl3)
                if best3_ge5 is not None:
                    kind = "P3a_3_ge_5"
                    add_seeds = list(best3_ge5[1])
                    k_mid = best3_ge5[2]
                    if branch_stats is not None:
                        branch_stats["P3a_3_ge_5"] = branch_stats.get("P3a_3_ge_5", 0) + 1
                else:
                    # Priority 3b: 4-seed cascade bypass
                    tr, out_m = casc_list[0]
                    a1, b1, _ = tr
                    xyz = [r for r in out_m[a1] if r != a1]
                    check(len(xyz) == 3, "Cascade outgoing column must yield 3 non-T rows")
                    kind = "P3b_4_bypass"
                    add_seeds = list(xyz) + [b1]
                    k_mid = closure(cols, k_cur | set(add_seeds))
                    check(len(k_mid) - len(k_cur) >= 6, "Lemma 3(2): Priority 3b gain delta_1 >= 6 failed")
                    if branch_stats is not None:
                        branch_stats["P3b_4_bypass"] = branch_stats.get("P3b_4_bypass", 0) + 1

        delta_1 = len(k_mid) - len(k_cur)
        seeds.extend(add_seeds)
        k_next = set(k_mid)
        t_tail = 0
        while len(k_next) < k and has_one_ge_two_step(cols, k, k_next) == 1:
            rem = [u for u in range(k) if u not in k_next]
            best = max(((len(closure(cols, k_next | {u})) - len(k_next), -u) for u in rem))
            check(best[0] >= 2, "Expected (1, >=2) step in epoch tail")
            u_pick = -best[1]
            seeds.append(u_pick)
            k_next = closure(cols, k_next | {u_pick})
            t_tail += 1
            if branch_stats is not None:
                branch_stats["step_1_ge_2"] = branch_stats.get("step_1_ge_2", 0) + 1

        dr = len(add_seeds) + t_tail
        du = len(k_next) - len(k_cur)
        act_end = active_columns(cols, k_next)
        check(act_end <= act_start, "Lemma 1(3): C_act monotonicity violated")
        dk = len(act_start) - len(act_end)
        check(dk <= (4 * du) // 3, f"Lemma 1(3): |D_killed|={dk} > floor(4*{du}/3)")

        # Check specific kill ceilings from Lemma 2(2) and Lemma 3:
        if kind.startswith("P2_") and t_tail == 1 and du == 5:
            check(dk <= 5, f"Lemma 2(2) violated: dk={dk} at Delta=5")
        if kind == "P3a_3_ge_5" and t_tail == 0 and du == 5:
            check(dk <= 5, f"Lemma 3(1) violated: dk={dk} at Delta=5")
        if kind == "P3b_4_bypass":
            check(dk <= 3 + (4 * (du - 3)) // 3, f"Lemma 3(2) violated: dk={dk}, du={du}")
            if delta_1 == 6:
                if t_tail == 0 and du == 6:
                    check(dk == 4, f"Lemma 3(3) t=0 violated: dk={dk}")
                elif t_tail == 1 and du == 8:
                    check(dk <= 7, f"Lemma 3(3) t=1 violated: dk={dk}")
                elif t_tail == 2 and du == 10:
                    check(dk <= 11, f"Lemma 3(3) t=2 violated: dk={dk}")
                elif t_tail == 3 and du == 12:
                    check(dk <= 14, f"Lemma 3(3) t=3 violated: dk={dk}")

        phi5_end = 5 * (k - len(k_next)) - len(act_end)
        dphi5_x2 = 2 * (phi5_start - phi5_end)
        check(
            dphi5_x2 >= 13 * dr,
            f"Theorem 1 violated: kind={kind}, dr={dr}, du={du}, dk={dk}, 2*dPhi_5={dphi5_x2} < {13*dr}",
        )
        k_cur = k_next

    check(len(k_cur) == k and closure(cols, set(seeds)) == set(range(k)), "Returned seeds did not close V")
    if k >= 2:
        check(len(seeds) <= (8 * k + 3) // 13, f"Theorem 1 bound failed: |S|={len(seeds)} > {(8*k+3)//13} on k={k}")
    return seeds


# ---------------------------------------------------------------------------
# 3. Suite 1 builders: Lemma 2(1) exhaustive 5x6, Cascade barriers, Remark 1 witness
# ---------------------------------------------------------------------------

def verify_lemma2_exhaustive_5x6() -> int:
    def all_4patterns(s4: list[int]) -> list[tuple[int, ...]]:
        by_bw: dict[tuple[frozenset[int], frozenset[int]], tuple[int, ...]] = {}
        for p in itertools.permutations(s4):
            bw = (frozenset((p[0], p[2])), frozenset((p[1], p[3])))
            if bw not in by_bw:
                by_bw[bw] = p
        return list(by_bw.values())

    w_subspace = [
        w
        for w in itertools.product((0, 1), repeat=5)
        if any(w) and (w[0] % 2) == ((w[1] + w[2]) % 2) == ((w[3] + w[4]) % 2)
    ]
    check(len(w_subspace) == 7, f"Expected 7 vectors in W, got {len(w_subspace)}")

    p1 = all_4patterns([10, 1, 2, 3])
    p3 = all_4patterns([12, 1, 4, 5])
    p56 = all_4patterns([2, 3, 4, 5])
    balanced_cnt = 0
    unordered_classes: set[tuple[tuple[tuple[int, ...], ...], ...]] = set()
    for c1, c2 in itertools.product(p1, repeat=2):
        for c3, c4 in itertools.product(p3, repeat=2):
            for c5, c6 in itertools.product(p56, repeat=2):
                cols = [c1, c2, c3, c4, c5, c6]
                d_s = [
                    [sum((1 if idx % 2 == 0 else -1) for idx, x in enumerate(col) if x == r) for col in cols]
                    for r in range(1, 6)
                ]
                if any(sum(row) != 0 or sum(abs(v) for v in row) != 4 for row in d_s):
                    continue
                balanced_cnt += 1
                c_vecs = [tuple(d_s[r][j] for r in range(5)) for j in range(6)]
                unordered_classes.add((
                    tuple(sorted((c_vecs[0], c_vecs[1]))),
                    tuple(sorted((c_vecs[2], c_vecs[3]))),
                    tuple(sorted((c_vecs[4], c_vecs[5]))),
                ))
                has_w = any(
                    all(sum(w[r] * d_s[r][c] for r in range(5)) == 0 for c in range(6))
                    for w in w_subspace
                )
                check(has_w, "Lemma 2(1) failed: no w in W annihilated balanced 5x6 matrix")
                check(rank_q(d_s, 5, 6) <= 4, "Lemma 2(1) failed: balanced 5x6 matrix had rank 5")
    check(balanced_cnt == 546, f"Expected 546 ordered balanced 5x6 matrices, got {balanced_cnt}")
    check(len(unordered_classes) == 83, f"Expected 83 unordered-pair classes, got {len(unordered_classes)}")
    return balanced_cnt


def build_single_cascade_f2_q(ell: int) -> tuple[list[tuple[int, ...]], int]:
    rng = random.Random(2026)
    bp = {b: [] for b in range(12)}
    wp = {b: [] for b in range(12)}
    for r in range(36):
        cap = 1 if r in (2, 5, 20, 23) else 2
        bp[r // 3].extend([r] * cap)
        wp[r // 3].extend([r] * cap)
    c3_t = []
    for b in range(12):
        x, y, z = 3 * b, 3 * b + 1, 3 * b + 2
        if b < 6:
            c3_t.append(("B", b, x, y, z))
            bp[b].remove(y); wp[b].remove(x); wp[b].remove(z)
        else:
            c3_t.append(("W", b - 6, x, y, z))
            bp[b].remove(x); bp[b].remove(y); wp[b].remove(z)
    c4_sink = None
    for _ in range(400):
        bc = {b: list(v) for b, v in bp.items()}
        wc = {b: list(v) for b, v in wp.items()}
        for b in range(12):
            rng.shuffle(bc[b]); rng.shuffle(wc[b])
        c4 = []
        ok = True
        for _s in range(25):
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
            c4.append((bc[b1].pop(), wc[w1].pop(), bc[b2].pop(), wc[w2].pop()))
        if not ok:
            continue
        cols0 = [(0, 1), (1, 2), (2, 3), (3, 4)]
        b_in, w_in = [0, 1, 2, 3, 4, 4], [0, 0, 1, 2, 3, 4]
        for kind, idx, x, y, z in c3_t:
            cols0.append((b_in[idx], x + 5, y + 5, z + 5) if kind == "B" else (x + 5, w_in[idx], y + 5, z + 5))
        cols0.extend((u + 5, v + 5, w + 5, q + 5) for u, v, w, q in c4)
        dm0 = make_d_matrix(cols0, 41)
        if rank_f2(dm0, 41, 41) == 40 and rank_q(dm0, 41, 41) == 40:
            c4_sink = c4
            break
    check(c4_sink is not None, "Failed single-cascade builder")
    k = 41 + 3 * ell
    cols: list[tuple[int, ...]] = [(0, 1), (1, 2), (2, 3), (3, 4)]
    cur_b = [3, 4, 4]
    for i in range(ell):
        a, b, c = 41 + 3 * i, 42 + 3 * i, 43 + 3 * i
        cols.extend([(cur_b[0], b, a, c), (cur_b[1], a, b, c), (cur_b[2], a, c, b)])
        cur_b = [a, b, c]
    b_fin, w_fin = [0, 1, 2, cur_b[0], cur_b[1], cur_b[2]], [0, 0, 1, 2, 3, 4]
    for kind, idx, x, y, z in c3_t:
        cols.append((b_fin[idx], x + 5, y + 5, z + 5) if kind == "B" else (x + 5, w_fin[idx], y + 5, z + 5))
    cols.extend((u + 5, v + 5, w + 5, q + 5) for u, v, w, q in c4_sink)
    return cols, k


def build_two_cascade_barrier(ell: int, force_p3a: bool = False) -> tuple[list[tuple[int, ...]], int]:
    rng = random.Random(9001)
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

    if force_p3a:
        check(ell == 1, "force_p3a requires ell == 1")
        bp2 = {b: [] for b in range(6)}
        wp2 = {b: [] for b in range(6)}
        for r in range(18):
            cap = 1 if r == 17 else 2
            bp2[r // 3].extend([r] * cap); wp2[r // 3].extend([r] * cap)
        c3_alt = [
            ("B", 0, 0, 1, 3),
            ("B", 1, 1, 3, 0),
            ("B", 2, 6, 7, 8),
            ("W", 0, 9, 10, 11),
            ("W", 1, 12, 13, 14),
            ("W", 2, 15, 16, 17),
        ]
        for kind, _idx, x, y, z in c3_alt:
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
            ok = True
            for _s in range(13):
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
            cols: list[tuple[int, ...]] = [(0, 1)]
            a, b, c = 20, 21, 22
            cols.extend([(0, b, a, c), (1, a, b, c), (1, a, c, b)])
            d, e, f = 23, 24, 25
            cols.extend([(e, 0, f, d), (d, 0, f, e), (d, 1, e, f)])
            cur_b, cur_w = [a, b, c], [d, e, f]
            for kind, idx, x, y, z in c3_alt:
                cols.append((cur_b[idx], x + 2, y + 2, z + 2) if kind == "B" else (x + 2, cur_w[idx], y + 2, z + 2))
            cols.extend((u + 2, v + 2, w + 2, q + 2) for u, v, w, q in c4)
            if rank_q(make_d_matrix(cols, 26), 26, 26) == 25:
                return cols, 26
        raise RuntimeError("Failed force_p3a builder")

    c4_found = None
    for _ in range(500):
        bc = {b: list(v) for b, v in bp.items()}
        wc = {b: list(v) for b, v in wp.items()}
        for b in range(6):
            rng.shuffle(bc[b]); rng.shuffle(wc[b])
        c4 = []
        ok = True
        for _s in range(13):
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
    check(c4_found is not None, "Failed two-cascade builder")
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
    return cols, k


def build_eight_cascade_ring(ell: int) -> tuple[list[tuple[int, ...]], int]:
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
            for _j in range(25):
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
        for off, bl, wl, ct in [
            (10, [0, 1, 2, 5, 6, 7], [0, 0, 1, 2, 3, 4], cands[0]),
            (46, [3, 4, 4, 8, 9, 9], [5, 5, 6, 7, 8, 9], cands[1]),
        ]:
            for kind, idx, x, y, z in c3_t:
                cols0.append((bl[idx], x + off, y + off, z + off) if kind == "B" else (x + off, wl[idx], y + off, z + off))
            for a, b, c, d in ct:
                cols0.append((a + off, b + off, c + off, d + off))
        if rank_q(make_d_matrix(cols0, 82), 82, 82) == 81:
            c4_pair = cands
            break
    check(c4_pair is not None, "Failed eight-cascade builder")
    k = 82 + 24 * ell
    cols: list[tuple[int, ...]] = [(0, 1), (1, 2), (2, 3), (3, 4), (5, 6), (6, 7), (7, 8), (8, 9)]
    nxt = 82

    def run_b(init_tr: list[int]) -> list[int]:
        nonlocal nxt
        cur = list(init_tr)
        for _ in range(ell):
            a, b, c = nxt, nxt + 1, nxt + 2; nxt += 3
            cols.extend([(cur[0], b, a, c), (cur[1], a, b, c), (cur[2], a, c, b)])
            cur = [a, b, c]
        return cur

    def run_w(init_tr: list[int]) -> list[int]:
        nonlocal nxt
        cur = list(init_tr)
        for _ in range(ell):
            a, b, c = nxt, nxt + 1, nxt + 2; nxt += 3
            cols.extend([(b, cur[0], c, a), (a, cur[1], c, b), (a, cur[2], b, c)])
            cur = [a, b, c]
        return cur

    b_a = run_b([0, 1, 2]) + run_b([5, 6, 7])
    w_a = run_w([0, 0, 1]) + run_w([2, 3, 4])
    b_b = run_b([3, 4, 4]) + run_b([8, 9, 9])
    w_b = run_w([5, 5, 6]) + run_w([7, 8, 9])
    for off, bl, wl, ct in [(10, b_a, w_a, c4_pair[0]), (46, b_b, w_b, c4_pair[1])]:
        for kind, idx, x, y, z in c3_t:
            cols.append((bl[idx], x + off, y + off, z + off) if kind == "B" else (x + off, wl[idx], y + off, z + off))
        for a, b, c, d in ct:
            cols.append((a + off, b + off, c + off, d + off))
    return cols, k


def verify_remark1_subcase_a_witness(branch_stats: dict[str, int]) -> None:
    """
    Embed Remark 1's 8-column Subcase-A witness (on unknown rows 1..8) into a full shore-balanced
    2/4-flag system of Q-rank k - 1 (k = 18, K = closure({0}) = {0, 9, 10}) where EVERY C_3(K)
    triple is a cascade triple (T = {1, 2, 3} and T_2 = {11, 12, 13}).
    """
    k = 18
    cols_full: list[tuple[int, ...]] = [
        (0, 2, 1, 3),
        (9, 1, 2, 3),
        (10, 1, 3, 2),
        (1, 4, 5, 6),
        (2, 4, 7, 8),
        (3, 7, 4, 8),
        (4, 5, 8, 7),
        (7, 5, 8, 6),
        (0, 9),
        (9, 10),
        (12, 0, 13, 11),
        (11, 0, 13, 12),
        (11, 9, 12, 13),
        (6, 15, 16, 14),
        (17, 15, 16, 14),
        (15, 16, 5, 11),
        (15, 17, 14, 13),
        (6, 16, 14, 12),
    ]
    check(len(cols_full) == k, f"Expected {k} columns, got {len(cols_full)}")
    bc, wc = [0] * k, [0] * k
    for c in cols_full:
        if len(c) == 2:
            bc[c[0]] += 1; wc[c[1]] += 1
        else:
            bc[c[0]] += 1; bc[c[2]] += 1; wc[c[1]] += 1; wc[c[3]] += 1
    for r in range(k):
        expected = 1 if r in (10, 17) else 2
        check(bc[r] == expected and wc[r] == expected, f"Shore balance failed on row {r}")
    dm = make_d_matrix(cols_full, k)
    check(rank_q(dm, k, k) == k - 1, f"Expected rank {k-1} on Remark 1 witness, got {rank_q(dm, k, k)}")

    k0 = closure(cols_full, {0})
    check(k0 == {0, 9, 10} and has_one_ge_two_step(cols_full, k, k0) == 0, "Unexpected K^(0) on witness")
    cl_456 = closure(cols_full, k0 | {4, 5, 6})
    check(cl_456 - k0 == {1, 4, 5, 6}, "Expected gain 4 on e_1 \\ {1}")
    k1_unmod = closure(cols_full, k0 | {4, 5, 6, 2})
    check(k1_unmod - k0 == {1, 2, 3, 4, 5, 6}, "Expected delta_1 = 6 in unmodified Branch 2")
    knext_unmod = closure(cols_full, k1_unmod | {7})
    check(knext_unmod - k0 == {1, 2, 3, 4, 5, 6, 7, 8} and has_one_ge_two_step(cols_full, k, knext_unmod) == 0, "Expected Delta=8 barrier")
    dk_unmod = len(active_columns(cols_full, k0)) - len(active_columns(cols_full, knext_unmod))
    check(dk_unmod == 8, f"Expected |D_killed| == 8 without Priority 3a, got {dk_unmod}")
    check(2 * (5 * 8 - dk_unmod) == 64 and 6 * 8 - dk_unmod == 40, "Remark 1 sharpness values mismatch")

    cl_p3a = closure(cols_full, k0 | {4, 7, 8})
    check(cl_p3a - k0 == {1, 2, 3, 4, 5, 6, 7, 8}, "Priority 3a {4,7,8} should close all 8 witness rows")
    s_enh = enhanced_cascade_bypass_bootstrap(cols_full, k, root=0, branch_stats=branch_stats)
    check(len(s_enh) <= (8 * k + 3) // 13, "Enhanced selector exceeded floor((8k+3)/13) on Remark 1 witness")


# ---------------------------------------------------------------------------
# 4. Suite 2: Crystallizations, Theorem 3 Sphere Chain G_m, & Unnamed Decoder
# ---------------------------------------------------------------------------

def components(table: dict[int, list[int]], colours: tuple[int, ...]) -> tuple[dict[int, int], list[set[int]]]:
    comp_id: dict[int, int] = {}
    parts: list[set[int]] = []
    for start in sorted(table):
        if start in comp_id:
            continue
        cid = len(parts)
        seen = {start}
        stack = [start]
        while stack:
            x = stack.pop()
            comp_id[x] = cid
            for c in colours:
                y = table[x][c]
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        parts.append(seen)
    return comp_id, parts


def ordered_cycle(table: dict[int, list[int]], start: int, c_a: int, c_b: int, signs: dict[int, int]) -> list[int]:
    s0 = start if signs[start] == 0 else table[start][c_b]
    check(signs[s0] == 0, "Cycle start flag must have sign 0")
    cyc = []
    cur = s0
    step = 0
    while True:
        cyc.append(cur)
        cur = table[cur][c_a if step % 2 == 0 else c_b]
        step += 1
        if cur == s0 and step % 2 == 0:
            break
    return cyc


def verify_contracted_manifold_chart(table: dict[int, list[int]], signs: dict[int, int]) -> None:
    n = len(table)
    check(n % 2 == 0, "Odd flag count")
    for x, mates in table.items():
        check(len(mates) == 4, "Flag must have 4 mates")
        for c, y in enumerate(mates):
            check(table[y][c] == x and signs[x] != signs[y], "Involution or bipartiteness violated")
    for omitted in range(4):
        triple = tuple(c for c in range(4) if c != omitted)
        check(len(components(table, triple)[1]) == 1, f"3-residue omitting {omitted} disconnected")
        returns = sum(len(components(table, pair)[1]) for pair in itertools.combinations(triple, 2))
        check(returns - n // 2 == 2, f"3-residue omitting {omitted} has chi != 2")


def insert_reverse_dipole(
    table: dict[int, list[int]],
    signs: dict[int, int],
    pair_colours: tuple[int, int],
    cut_e1: tuple[int, int, int],
    cut_e2: tuple[int, int, int],
) -> tuple[int, int]:
    p0, p1 = pair_colours
    u1, v1, q0 = cut_e1
    u2, v2, q1 = cut_e2
    check(q0 != q1, "Cut colours must be distinct")
    check(table[u1][q0] == v1 and table[u2][q1] == v2, "Cut edges missing")
    check(signs[u1] == signs[u2] and signs[v1] == signs[v2] and signs[u1] != signs[v1], "Cut shore mismatch")
    x = max(table) + 1
    y = x + 1
    signs[x] = 1 - signs[u1]
    signs[y] = 1 - signs[v1]
    table[x] = [0] * 4
    table[y] = [0] * 4
    table[x][p0] = table[x][p1] = y
    table[y][p0] = table[y][p1] = x
    table[x][q0] = u1; table[u1][q0] = x
    table[x][q1] = u2; table[u2][q1] = x
    table[y][q0] = v1; table[v1][q0] = y
    table[y][q1] = v2; table[v2][q1] = y
    return x, y


def normalize_crystallization(
    table: dict[int, list[int]], signs: dict[int, int]
) -> tuple[dict[int, list[int]], dict[int, int]]:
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


def build_rp3_crystallization() -> tuple[dict[int, list[int]], dict[int, int]]:
    c0 = {0: 5, 5: 0, 2: 7, 7: 2, 4: 1, 1: 4, 6: 3, 3: 6}
    c1 = {0: 7, 7: 0, 2: 5, 5: 2, 4: 3, 3: 4, 6: 1, 1: 6}
    c2 = {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4, 6: 7, 7: 6}
    c3 = {1: 2, 2: 1, 3: 0, 0: 3, 5: 6, 6: 5, 7: 4, 4: 7}
    return {i: [c0[i], c1[i], c2[i], c3[i]] for i in range(8)}, {i: i % 2 for i in range(8)}


def connected_sum(
    tab1: dict[int, list[int]], sgn1: dict[int, int], tab2: dict[int, list[int]], sgn2: dict[int, int]
) -> tuple[dict[int, list[int]], dict[int, int]]:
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


def build_random_dipole_sphere(steps: int, seed: int) -> tuple[dict[int, list[int]], dict[int, int]]:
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


def build_normalized_16_module(offset: int = 0) -> tuple[dict[int, list[int]], dict[int, int], int, int, set[int]]:
    n8 = 8
    tab = {
        i: [(-1 - i) % n8, (1 - i) % n8, i + (1 if i % 2 == 0 else -1), (i + (1 if i % 2 else -1)) % n8]
        for i in range(n8)
    }
    sgn = {i: i % 2 for i in range(n8)}
    a, b = 8, 9
    sgn[a], sgn[b] = 0, 1
    tab[a] = [b, b, 5, 1]
    tab[b] = [a, a, 4, 2]
    tab[4][2] = b; tab[5][2] = a
    tab[2][3] = b; tab[1][3] = a
    insert_reverse_dipole(tab, sgn, (0, 1), (0, 7, 3), (8, 5, 2))
    insert_reverse_dipole(tab, sgn, (2, 3), (0, 1, 1), (2, 5, 0))
    insert_reverse_dipole(tab, sgn, (2, 3), (13, 1, 1), (4, 3, 0))
    check(len(tab) == 16, f"Expected 16 flags in M_16, got {len(tab)}")
    out = {k + offset: [m + offset for m in v] for k, v in tab.items()}
    out_sgn = {k + offset: s for k, s in sgn.items()}
    c01_m, c01_p = components(out, (0, 1))
    la, rb = a + offset, b + offset
    conn_id = c01_m[la]
    check(c01_m[rb] == conn_id and len(c01_p[conn_id]) == 2, "Connector {a,b} must form a (0,1)-digon")
    interior_ids = {idx for idx in range(len(c01_p)) if idx != conn_id}
    check(len(interior_ids) == 4, "Expected 4 interior (0,1)-columns in M_16")
    interior_flags = set().union(*(c01_p[idx] for idx in interior_ids))
    check(len(interior_flags) == 14, "Expected 14 interior flags in M_16")
    return out, out_sgn, la, rb, interior_flags


def build_two_orientation_s3_chain(m: int):
    tab_a: dict[int, list[int]] = {}
    sgn_a: dict[int, int] = {}
    raw_mods: list[tuple[int, set[int]]] = []
    prev_r_a = None
    for idx in range(m):
        mt, ms, la, rb, sf = build_normalized_16_module(idx * 100)
        raw_mods.append((idx * 100, sf))
        tab_a.update(mt); sgn_a.update(ms)
        if prev_r_a is not None:
            rm, lm = list(tab_a[prev_r_a]), list(tab_a[la])
            s2, s3 = (rm[2], lm[2], 2), (rm[3], lm[3], 3)
            for c in range(4):
                tab_a[rm[c]][c] = lm[c]; tab_a[lm[c]][c] = rm[c]
            del tab_a[prev_r_a], tab_a[la], sgn_a[prev_r_a], sgn_a[la]
            insert_reverse_dipole(tab_a, sgn_a, (0, 1), s2, s3)
        prev_r_a = rb
    remap = {old: i for i, old in enumerate(sorted(tab_a))}
    tab = {remap[o]: [remap[x] for x in v] for o, v in tab_a.items()}
    sgn = {remap[o]: sgn_a[o] for o in tab_a}
    return tab, sgn, raw_mods, remap


def has_colour_pair_exchange(table: dict[int, list[int]]) -> bool:
    """Test the connected four-coloured graph for an exchange of its two colour pairs."""
    root = min(table)
    for colours in itertools.permutations(range(4)):
        if set(colours[:2]) != {2, 3}:
            continue
        for target in table:
            image = {root: target}
            pending = [root]
            consistent = True
            while pending and consistent:
                flag = pending.pop()
                for colour, neighbour in enumerate(table[flag]):
                    required = table[image[flag]][colours[colour]]
                    if neighbour not in image:
                        image[neighbour] = required
                        pending.append(neighbour)
                    elif image[neighbour] != required:
                        consistent = False
                        break
            if consistent and len(set(image.values())) == len(table):
                return True
    return False


def encode_and_decode_unnamed_roundtrip(
    table: dict[int, list[int]],
    signs: dict[int, int],
    rng_seed: int = 0,
    branch_stats: dict[str, int] | None = None,
) -> tuple[int, int, int]:
    verify_contracted_manifold_chart(table, signs)
    rng = random.Random(rng_seed)
    c23_map, c23_parts = components(table, (2, 3))
    c01_map, c01_parts = components(table, (0, 1))
    k = len(c23_parts)
    check(len(c01_parts) == k, "Row and column counts must match")
    check(all(len(p) in (2, 4) for p in c01_parts) and all(len(p) in (2, 4) for p in c23_parts), "Not 2/4-normalized")

    row_cycles_m0 = [ordered_cycle(table, min(p), 2, 3, signs) for p in c23_parts]
    flag_to_m0 = {f: (r_id, s_idx) for r_id, cyc in enumerate(row_cycles_m0) for s_idx, f in enumerate(cyc)}
    col_flag_cycles = [ordered_cycle(table, min(p), 0, 1, signs) for p in c01_parts]
    cols_abstract = [tuple(c23_map[f] for f in cyc) for cyc in col_flag_cycles]

    seeds = enhanced_cascade_bypass_bootstrap(cols_abstract, k, root=0, branch_stats=branch_stats)
    if k >= 2:
        check(len(seeds) <= (8 * k + 3) // 13, "Corollary 1 seed count exceeded floor((8k+3)/13)")

    def try_simulate_circle(c_idx: int, known_set: set[int], committed_cancels: list[tuple[int, int, set[int]]]):
        cyc = col_flag_cycles[c_idx]
        m = len(cyc)
        killed = set().union(*(kset for _, _, kset in committed_cancels)) if committed_cancels else set()
        new_cancels: list[tuple[int, int, set[int]]] = []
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
                        arc: set[int] = set()
                        cur_i = i1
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

    k_cur = set(seeds)
    cancels_cur: dict[int, list[tuple[int, int, set[int]]]] = {c: [] for c in range(k)}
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
    check(len(k_cur) == k, "Witness schedule failed to register all rows")

    open_paren_flags: set[int] = set()
    close_paren_flags: set[int] = set()
    for _, wf, wl, _ in all_witnesses:
        check(wf not in open_paren_flags and wl not in close_paren_flags, "Duplicate parenthesis flag")
        open_paren_flags.add(wf); close_paren_flags.add(wl)

    jump_m0_flag: dict[int, int] = {}
    jump_m1_flag: dict[int, int] = {}
    used_jump_endpoints: set[int] = set()
    for c_idx in range(k):
        for pf, qf, _ in cancels_cur[c_idx]:
            check(pf not in used_jump_endpoints and qf not in used_jump_endpoints, "Overlapping jump endpoint")
            check(pf not in open_paren_flags and pf not in close_paren_flags, "Jump/paren collision on pf")
            check(qf not in open_paren_flags and qf not in close_paren_flags, "Jump/paren collision on qf")
            check(c23_map[pf] == c23_map[qf], "Jump must stay within one row")
            used_jump_endpoints.update((pf, qf))
            if signs[pf] == 0 and signs[qf] == 1:
                jump_m1_flag[pf] = qf; jump_m1_flag[qf] = pf
            else:
                check(signs[pf] == 1 and signs[qf] == 0, "Jump endpoints must have opposite shores")
                jump_m0_flag[pf] = qf; jump_m0_flag[qf] = pf

    pi = list(range(k))
    rng.shuffle(pi)
    row_cycles_m1: list[list[int]] = [[] for _ in range(k)]
    secret_align: dict[int, tuple[int, int]] = {}
    flag_to_m1: dict[int, tuple[int, int]] = {}
    for r0 in range(k):
        r1 = pi[r0]
        cyc0 = row_cycles_m0[r0]
        rlen = len(cyc0)
        off = rng.choice(list(range(0, rlen, 2)))
        d = rng.choice((1, -1))
        secret_align[r0] = (off, d)
        cyc1 = [0] * rlen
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

    def to_m1(slot0: tuple[int, int]) -> tuple[int, int] | None:
        r0, s0 = slot0
        if r0 not in reg_pi:
            return None
        r1 = reg_pi[r0]
        off, d = secret_align[r0]
        return r1, (off + d * s0) % l1[r1]

    def to_m0_known(slot1: tuple[int, int], r0: int) -> tuple[int, int]:
        _, s1 = slot1
        off, d = secret_align[r0]
        return r0, (d * (s1 - off)) % l0[r0]

    def step_forward(slot0: tuple[int, int]) -> tuple[str, tuple[int, int]] | None:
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

    def step_backward(slot0: tuple[int, int]) -> tuple[str, tuple[int, int]] | None:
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
            end0 = start0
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
            check(in_exit is not None and out_exit is not None and {in_exit[0], out_exit[0]} == {"M0", "M1"}, "Bad exits")
            s_m0 = in_exit[1] if in_exit[0] == "M0" else out_exit[1]
            s_m1 = in_exit[1] if in_exit[0] == "M1" else out_exit[1]
            if s_m0[0] not in reg_pi:
                reg_pi[s_m0[0]] = s_m1[0]
                inv_reg_pi[s_m1[0]] = s_m0[0]
                progressed = True
        check(progressed, "Unnamed order-free decoder stalled")

    check([reg_pi[r0] for r0 in range(k)] == pi, "Decoded row permutation pi mismatch")
    for f, mates in table.items():
        s0 = flag_to_m0[f]
        m1_in_1 = c1_m1[to_m1(s0)]  # type: ignore[arg-type]
        recon = [c0_m0[s0], to_m0_known(m1_in_1, inv_reg_pi[m1_in_1[0]]), c2_m0[s0], c3_m0[s0]]
        check(recon == [flag_to_m0[m] for m in mates], "Reconstructed 4-coloured chart mismatch")
    return len(seeds), k, len(used_jump_endpoints) // 2


# ---------------------------------------------------------------------------
# 5. Suite 3: Theorem 2 (k+1)/2 Pair-Chain Barrier, k=9 Sweep, & F_2 Dichotomy
# ---------------------------------------------------------------------------

def build_pair_chain_barrier(n: int) -> tuple[list[tuple[int, ...]], int]:
    k = 7 + 2 * n
    cols: list[tuple[int, ...]] = [
        (6, 3, 0, 4),
        (3, 6, 1, 5),
        (1, 3, 4, 2),
        (6, 4, 3, 0),
        (5, 2, 4, 6),
    ]
    chain = [(2, 5)] + [(7 + 2 * j, 8 + 2 * j) for j in range(n)] + [(1, 0)]
    for j in range(n + 1):
        a0, a1 = chain[j]
        b0, b1 = chain[j + 1]
        cols.append((a0, b0, a1, b1))
        cols.append((a0, b0, b1, a1))
    check(len(cols) == k, "Column count mismatch in D^(n)")
    return cols, k


def verify_theorem2_pair_chain_and_dichotomy() -> None:
    # (a) D^(n) pair-chain family (k = 7 + 2n)
    for n in range(0, 9):
        cols, k = build_pair_chain_barrier(n)
        bc, wc = [0] * k, [0] * k
        for c in cols:
            check(len(c) == 4 and len(set(c)) == 4, "D^(n) column must have 4 distinct rows")
            bc[c[0]] += 1; bc[c[2]] += 1
            wc[c[1]] += 1; wc[c[3]] += 1
        check(all(x == 2 for x in bc) and all(x == 2 for x in wc), "D^(n) shore balance violated")
        dm = make_d_matrix(cols, k)
        check(rank_q(dm, k, k) == 6 + 2 * n, f"rank_Q(D^({n})) mismatch")
        check(abs(reduced_cofactor_det(dm, k)) == 2 ** (n + 2), f"|det(D^({n}))| != 2^(n+2)")
        check(rank_f2(dm, k, k) == n + 4, f"rank_F2(D^({n})) != n + 4")

        explicit_seeds = {0, 1, 3, 6} | {7 + 2 * j for j in range(n)}
        check(len(explicit_seeds) == n + 4 and len(closure(cols, explicit_seeds)) == k, "Explicit S_n failed closure")
        if n <= 6:
            r_opt = exact_min_seeds(cols, k)
            check(r_opt == n + 4, f"Expected exact_min_seeds == {n+4} on D^({n}) (k={k}), got {r_opt}")
        s_thm1 = enhanced_cascade_bypass_bootstrap(cols, k, root=0)
        check(len(s_thm1) <= (8 * k + 3) // 13, "Theorem 1 bound failed on D^(n)")

    # (b) Exhaustive 4-colour completion sweeps of D^(0) at k = 7 (16,384) and D^(1) at k = 9 (262,144)
    for n_sw, exp_tot, exp_min_chi in ((0, 16384, 0), (1, 262144, -2)):
        cols_sw, k_sw = build_pair_chain_barrier(n_sw)
        n_flags = 4 * k_sw
        flags_b = {r: [] for r in range(k_sw)}
        flags_w = {r: [] for r in range(k_sw)}
        for cid, c in enumerate(cols_sw):
            for p, r in enumerate(c):
                (flags_b if p % 2 == 0 else flags_w)[r].append(4 * cid + p)
        c0, c1, c2, c3 = [0] * n_flags, [0] * n_flags, [0] * n_flags, [0] * n_flags

        def count_2cyc(pa: list[int], pb: list[int], nf: int = n_flags) -> int:
            seen, cnt = 0, 0
            for st in range(nf):
                if not ((seen >> st) & 1):
                    cnt += 1
                    x = st
                    while not ((seen >> x) & 1):
                        seen |= 1 << x; x = pa[x]
                        seen |= 1 << x; x = pb[x]
            return cnt

        total_completions = 0
        valid_chi = 0
        max_sigma_cross = 0
        max_min_chi_conn = -999
        for cm in range(1 << (k_sw - 1)):
            for cid in range(k_sw):
                b = 4 * cid
                if ((cm >> cid) & 1) == 0:
                    c0[b] = b + 1; c0[b + 1] = b; c0[b + 2] = b + 3; c0[b + 3] = b + 2
                    c1[b + 1] = b + 2; c1[b + 2] = b + 1; c1[b + 3] = b; c1[b] = b + 3
                else:
                    c1[b] = b + 1; c1[b + 1] = b; c1[b + 2] = b + 3; c1[b + 3] = b + 2
                    c0[b + 1] = b + 2; c0[b + 2] = b + 1; c0[b + 3] = b; c0[b] = b + 3
            for rm in range(1 << (k_sw - 1)):
                total_completions += 4
                for r in range(k_sw):
                    b0, b1 = flags_b[r]; w0, w1 = flags_w[r]
                    if ((rm >> r) & 1) == 0:
                        c2[b0] = w0; c2[w0] = b0; c2[b1] = w1; c2[w1] = b1
                        c3[w0] = b1; c3[b1] = w0; c3[w1] = b0; c3[b0] = w1
                    else:
                        c2[b0] = w1; c2[w1] = b0; c2[b1] = w0; c2[w0] = b1
                        c3[w1] = b1; c3[b1] = w1; c3[w0] = b0; c3[b0] = w0
                n02 = count_2cyc(c0, c2)
                n12 = count_2cyc(c1, c2)
                n03 = count_2cyc(c0, c3)
                n13 = count_2cyc(c1, c3)
                sig = n02 + n12 + n03 + n13
                if sig > max_sigma_cross:
                    max_sigma_cross = sig
                chis = (n02 + n12 - k_sw, n03 + n13 - k_sw, n02 + n03 - k_sw, n12 + n13 - k_sw)
                if all(ch == 2 for ch in chis):
                    valid_chi += 4
                mc = min(chis)
                if mc > max_min_chi_conn:
                    conn_ok = True
                    for pa, pb, pc in ((c0, c1, c2), (c0, c1, c3), (c0, c2, c3), (c1, c2, c3)):
                        seen, stk, cnt = 1, [0], 1
                        while stk:
                            x = stk.pop()
                            for y in (pa[x], pb[x], pc[x]):
                                if not ((seen >> y) & 1):
                                    seen |= 1 << y; cnt += 1; stk.append(y)
                        if cnt != n_flags:
                            conn_ok = False; break
                    if conn_ok:
                        max_min_chi_conn = mc
        check(total_completions == exp_tot and valid_chi == 0, f"Expected 0 valid_chi on D^({n_sw})")
        check(max_sigma_cross == 16 and max_min_chi_conn == exp_min_chi, f"Unexpected D^({n_sw}) invariants")

    # (c) Theorem 2(2): No 1- or 2-row stopping sets when rank_F2(D) == k - 1 (for EVERY k in 3..10)
    rng = random.Random(161803)
    f2_sys_checked = 0
    for k in range(3, 11):
        per_k = 0
        for trial in range(120):
            h = [2] * k
            if trial % 3 == 0:
                h[rng.randrange(k)] = 1
                h[rng.randrange(k)] = 1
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
            if rank_f2(dm, k, k) != k - 1:
                continue
            per_k += 1
            f2_sys_checked += 1
            for u in range(k):
                comp1 = set(range(k)) - {u}
                check(len(closure(cols, comp1)) == k, "Theorem 2(2): 1-row stopping set found at F_2-full-rank")
            for u, v in itertools.combinations(range(k), 2):
                comp2 = set(range(k)) - {u, v}
                check(closure(cols, comp2) != comp2, "Theorem 2(2): 2-row stopping set found at F_2-full-rank")
            if per_k >= 6:
                break
        check(per_k >= 5, f"Expected >= 5 F_2-full-rank systems at k={k}, got {per_k}")

    # (d1) Single-column iterated stateless closure dominates 1-unknown F_2-support propagation across all 7^4 = 2,401 columns
    for col in itertools.product(range(7), repeat=4):
        s_c = {r for r in range(6) if col.count(r) % 2 == 1}
        if not s_c:
            continue
        for u in s_c:
            k_base = (s_c - {u}) | {6}
            cl_c = closure([col], k_base)
            check(u in cl_c, f"Single-column F_2-support domination failed on {col} for target {u}")

    # (d2) Exhaustive 55,245 four-regular internal hypergraphs across all 5 hub-incidence profiles on 6 internal rows
    profiles = [
        (3, 3, 3, 3, 4, 4, 4),
        (2, 3, 3, 4, 4, 4, 4),
        (2, 2, 4, 4, 4, 4, 4),
        (1, 3, 4, 4, 4, 4, 4),
        (0, 4, 4, 4, 4, 4, 4),
    ]
    sets_by_sz = {sz: list(itertools.combinations(range(6), sz)) for sz in range(5)}
    total_4reg = f2_rk6 = rmin_ge3 = both = 0
    for p_idx, prof in enumerate(profiles):
        counts_map: dict[int, int] = {}
        for sz in prof:
            counts_map[sz] = counts_map.get(sz, 0) + 1
        items = sorted(counts_map.items(), reverse=True)

        def rec_prof(idx: int, deg: list[int], cur_sets: list[tuple[int, ...]]) -> None:
            nonlocal total_4reg, f2_rk6, rmin_ge3, both
            if idx == len(items):
                if all(d == 4 for d in deg):
                    total_4reg += 1
                    mat_f2 = [[1 if r in s else 0 for s in cur_sets] for r in range(6)]
                    is_rk6 = rank_f2(mat_f2, 6, 7) == 6
                    if is_rk6:
                        f2_rk6 += 1
                    bad = False
                    for u, w in itertools.combinations(range(6), 2):
                        kn = {u, w}
                        ch = True
                        while ch:
                            ch = False
                            for s in cur_sets:
                                rem = [x for x in s if x not in kn]
                                if len(rem) == 1:
                                    kn.add(rem[0]); ch = True
                        if len(kn) == 6:
                            bad = True; break
                    if not bad:
                        rmin_ge3 += 1
                    if is_rk6 and not bad:
                        both += 1
                return
            sz, mult = items[idx]
            valid_s = [s for s in sets_by_sz[sz] if all(deg[r] < 4 for r in s)]
            for comb in itertools.combinations_with_replacement(valid_s, mult):
                ndeg = list(deg)
                ok = True
                for s in comb:
                    for r in s:
                        ndeg[r] += 1
                        if ndeg[r] > 4:
                            ok = False; break
                    if not ok:
                        break
                if ok:
                    rec_prof(idx + 1, ndeg, cur_sets + list(comb))

        rec_prof(0, [0] * 6, [])
        if p_idx == 0:
            check(
                (total_4reg, f2_rk6, rmin_ge3, both) == (16700, 4980, 1365, 0),
                f"Unexpected 6-row (3^4,4^3) counts: {(total_4reg, f2_rk6, rmin_ge3, both)}",
            )
    check(
        (total_4reg, f2_rk6, rmin_ge3, both) == (55245, 14040, 3220, 0),
        f"Unexpected 5-profile 6-row counts: {(total_4reg, f2_rk6, rmin_ge3, both)}",
    )


# ---------------------------------------------------------------------------
# 6. Main execution
# ---------------------------------------------------------------------------

def main() -> None:
    t0 = time.time()
    branch_stats = {
        "step_1_ge_2": 0,
        "P1_2_ge_4": 0,
        "P2_2_3_non_cascade": 0,
        "P3a_3_ge_5": 0,
        "P3b_4_bypass": 0,
    }

    # --- Suite 1: Lemma 2(1) 546 ordered / 83 unordered matrices, Phi_5 across 550+ systems, Cascades, Remark 1 witness ---
    n_5x6 = verify_lemma2_exhaustive_5x6()

    rng = random.Random(271828)
    mixed_tested = 0
    for k in range(2, 16):
        for trial in range(95):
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
            if rank_q(make_d_matrix(cols, k), k, k) != k - 1:
                continue
            mixed_tested += 1
            enhanced_cascade_bypass_bootstrap(cols, k, root=0, branch_stats=branch_stats)

    four_reg_tested = 0
    for k in range(5, 23):
        for _ in range(25):
            b_rem, w_rem = [2] * k, [2] * k
            cols = []
            ok = True
            for _c in range(k):
                ba = [r for r in range(k) if b_rem[r] > 0]
                if len(ba) < 2:
                    ok = False; break
                ba.sort(key=lambda r: (b_rem[r], rng.random()), reverse=True)
                b1, b2 = ba[0], ba[1]
                wa = [r for r in range(k) if w_rem[r] > 0 and r not in (b1, b2)]
                if len(wa) < 2:
                    ok = False; break
                wa.sort(key=lambda r: (w_rem[r], rng.random()), reverse=True)
                w1, w2 = wa[0], wa[1]
                b_rem[b1] -= 1; b_rem[b2] -= 1; w_rem[w1] -= 1; w_rem[w2] -= 1
                cols.append((b1, w1, b2, w2))
            if not ok or rank_q(make_d_matrix(cols, k), k, k) != k - 1:
                continue
            four_reg_tested += 1
            enhanced_cascade_bypass_bootstrap(cols, k, root=0, branch_stats=branch_stats)
    check(mixed_tested + four_reg_tested >= 550, "Expected >= 550 randomized rank-(k-1) systems")

    s1_counts = []
    for ell in (1, 2, 5, 10):
        c1, k1 = build_single_cascade_f2_q(ell)
        s1 = enhanced_cascade_bypass_bootstrap(c1, k1, root=0, branch_stats=branch_stats)
        s1_counts.append(len(s1))
        check(len(s1) <= (8 * k1 + 3) // 13, f"Single-cascade check failed: len(s1)={len(s1)}")
        c2, k2 = build_two_cascade_barrier(ell)
        s2 = enhanced_cascade_bypass_bootstrap(c2, k2, root=0, branch_stats=branch_stats)
        check(len(s2) <= (8 * k2 + 3) // 13, "Two-cascade check failed")
    check(len(set(s1_counts)) == 1 and s1_counts[0] <= 11, f"Expected O(1) seeds on single-cascade, got {s1_counts}")
    c_p3a, k_p3a = build_two_cascade_barrier(1, force_p3a=True)
    enhanced_cascade_bypass_bootstrap(c_p3a, k_p3a, root=0, branch_stats=branch_stats)
    c8, k8 = build_eight_cascade_ring(1)
    for rt in (0, 5, 10, 46, 82):
        s8 = enhanced_cascade_bypass_bootstrap(c8, k8, root=rt, branch_stats=branch_stats)
        check(len(s8) <= (8 * k8 + 3) // 13, "Eight-cascade check failed")

    verify_remark1_subcase_a_witness(branch_stats)
    for b_key, b_cnt in branch_stats.items():
        check(b_cnt > 0, f"Priority branch {b_key} was never exercised")
    print(
        f"[OK] Suite 1: {n_5x6} ordered 5x6 matrices + 2*dPhi_5 >= 13*dr & floor((8k+3)/13) verified on "
        f"{mixed_tested + four_reg_tested} random QHS^3 systems, cascade families, & Remark 1 witness (branches={branch_stats})."
    )

    # --- Suite 2: Unnamed order-free round-trip decoding + Theorem 3 Sphere Chain G_m ---
    total_roundtrips = 0
    total_jumps = 0
    for idx in range(25):
        tab, sgn = build_random_dipole_sphere(steps=6 + (idx % 10), seed=500 + idx)
        _, _, nj = encode_and_decode_unnamed_roundtrip(tab, sgn, rng_seed=800 + idx, branch_stats=branch_stats)
        total_roundtrips += 1
        total_jumps += nj
    check(total_jumps > 0, "Expected non-zero persistent jumps across random dipole S^3 suite")

    rp3_tab, rp3_sgn = build_rp3_crystallization()
    cur_tab, cur_sgn = rp3_tab, rp3_sgn
    for t in range(1, 6):
        if t > 1:
            cur_tab, cur_sgn = connected_sum(cur_tab, cur_sgn, rp3_tab, rp3_sgn)
        ntab, nsgn = normalize_crystallization(cur_tab, cur_sgn)
        c23_m, c23_p = components(ntab, (2, 3))
        c01_m, c01_p = components(ntab, (0, 1))
        kt = len(c23_p)
        cols_t = [tuple(c23_m[f] for f in ordered_cycle(ntab, min(p), 0, 1, nsgn)) for p in c01_p]
        dmt = make_d_matrix(cols_t, kt)
        check(rank_q(dmt, kt, kt) == kt - 1 and rank_f2(dmt, kt, kt) == kt - 1 - t, "#^t RP^3 rank mismatch")
        encode_and_decode_unnamed_roundtrip(ntab, nsgn, rng_seed=1200 + t, branch_stats=branch_stats)
        total_roundtrips += 1

    regina_checked = 0
    for m in range(1, 7):
        tab_sd, sgn_sd, raw_mods, remap = build_two_orientation_s3_chain(m)
        check(len(tab_sd) == 16 * m, f"Expected 16m flags on G_{m}")
        verify_contracted_manifold_chart(tab_sd, sgn_sd)
        if m in (1, 2):
            check(has_colour_pair_exchange(tab_sd) == (m == 1),
                  f"Unexpected colour-pair symmetry at m={m}")
        c23_m, c23_p = components(tab_sd, (2, 3))
        c01_m, c01_p = components(tab_sd, (0, 1))
        ksd = len(c23_p)
        check(ksd == 5 * m and len(c01_p) == 5 * m, "Expected k = 5m on G_m")
        cols_23 = [tuple(c23_m[f] for f in ordered_cycle(tab_sd, min(p), 0, 1, sgn_sd)) for p in c01_p]
        cols_01 = [tuple(c01_m[f] for f in ordered_cycle(tab_sd, min(p), 2, 3, sgn_sd)) for p in c23_p]

        # Canonical rows r_{j,0..4} and blocks B_j, Y_j, D_j, W_{j,b}:
        mod_rows = []
        b01_blocks = []
        for off, sf in raw_mods:
            r_loc = [c23_m[remap[off + fl]] for fl in (0, 2, 5, 12, 14)]
            check(len(set(r_loc)) == 5, "Module local rows not distinct")
            mod_rows.append(r_loc)
            b01_blocks.append({c01_m[remap[f]] for f in sf})

        # Verify exact Z_m-cyclic 5-column formula up to shore-preserving cyclic shift!
        def canon_col(col: tuple[int, ...]) -> tuple[int, ...]:
            if len(col) == 2:
                return col
            c_rot = (col[2], col[3], col[0], col[1])
            return min(col, c_rot)

        expected_cols_canon = set()
        for j in range(m):
            r0, r1, r2, r3, r4 = mod_rows[j]
            r0_nxt = mod_rows[(j + 1) % m][0]
            expected_cols_canon.update([
                canon_col((r0, r2, r1, r3)),
                canon_col((r4, r1, r2, r0)),
                canon_col((r1, r4, r3, r2)),
                canon_col((r2, r0)),
                canon_col((r0_nxt, r1)),
            ])
        check({canon_col(c) for c in cols_23} == expected_cols_canon, "Z_m-cyclic 5-column formula mismatch")

        for b_set in b01_blocks:
            check(len(b_set) == 4, "Expected 4-column 01-block B_j")
            comp01 = set(range(ksd)) - b_set
            check(closure(cols_01, comp01) == comp01, "01-block B_j complement not closed")
        s01 = {c01_m[remap[off + 0]] for off, _ in raw_mods}
        check(len(s01) == m and len(closure(cols_01, s01)) == ksd, "Explicit m-seed set S_01 failed")

        if m >= 2:
            for j in range(m):
                jp1 = (j + 1) % m
                y_j = {mod_rows[j][1], mod_rows[jp1][0], mod_rows[jp1][2]}
                d_j = {mod_rows[j][3], mod_rows[j][4]}
                for b_loc in (3, 4):
                    w_jb = y_j | d_j | {mod_rows[jp1][b_loc]}
                    check(len(w_jb) == 6, "Expected 6-row weld block W_{j,b}")
                    comp23 = set(range(ksd)) - w_jb
                    check(closure(cols_23, comp23) == comp23, "23-weld block W_{j,b} complement not closed")
        s23 = {mod_rows[j][1] for j in range(m)}
        check(len(s23) == m and len(closure(cols_23, s23)) == ksd, "Explicit m-seed set S_23 failed")

        if m <= 4:
            check(exact_min_seeds(cols_23, ksd) == m, f"Expected exact r_23 == {m} on G_{m}")
            check(exact_min_seeds(cols_01, ksd) == m, f"Expected exact r_01 == {m} on G_{m}")

        # Full unnamed chart-registration round-trip on BOTH orientations of G_m:
        encode_and_decode_unnamed_roundtrip(tab_sd, sgn_sd, rng_seed=2000 + m, branch_stats=branch_stats)
        tab_sd_dual = {f: [mates[2], mates[3], mates[0], mates[1]] for f, mates in tab_sd.items()}
        encode_and_decode_unnamed_roundtrip(tab_sd_dual, sgn_sd, rng_seed=3000 + m, branch_stats=branch_stats)
        total_roundtrips += 2

        if regina is not None and m <= 2:
            tri = regina.Triangulation3()
            cells = {x: tri.newTetrahedron() for x in tab_sd}
            for x, mates in tab_sd.items():
                for c, y in enumerate(mates):
                    if x < y:
                        cells[x].join(c, cells[y], regina.Perm4())
            check(tri.isValid() and tri.isClosed() and tri.isOrientable(), "Invalid Regina triangulation")
            check(tri.countVertices() == 4 and tri.isSphere(), "Regina failed S^3 recognition on G_m")
            regina_checked += 1

    print(
        f"[OK] Suite 2: {total_roundtrips} unnamed order-free persistent-jump chart-registration round-trips "
        f"(25 random S^3, #^t RP^3 t=1..5, and both orientations of G_m m=1..6). "
        f"Regina sphere recognitions: {regina_checked}."
    )

    # --- Suite 3: Theorem 2 (k+1)/2 Pair-Chain Barrier, k in {7,9} Sweeps, & F_2 Dichotomy ---
    verify_theorem2_pair_chain_and_dichotomy()
    print(
        "[OK] Suite 3: Theorem 2 (k+1)/2 pair-chain D^(n) (n=0..8, exact_min_seeds=n+4 for k=7..19), "
        "all 16,384 k=7 & 262,144 k=9 completions (0 valid), & F_2 dichotomy (k=3..10, 2,401 cols, 0/55,245 6-row blocks)."
    )
    print(f"ALL VERIFICATION SUITES PASSED in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
