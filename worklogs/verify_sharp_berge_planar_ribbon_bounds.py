#!/usr/bin/env python3
"""
Standalone exact rational and unnamed round-trip verifier for:
  worklogs/sharp-berge-cycle-and-planar-ribbon-bounds.md

Pure Python standard library only (exact fractions.Fraction arithmetic, zero external dependencies).
Verifies:
  1. Theorem 1 (Sharp shortest-Berge-cycle & rank-3-packing seed bound over any field K):
     - Constructive deterministic O(m^3 + m*q) algorithm over F_2 (|S_0| <= floor(m/2)) and Q
       (|S_0| <= floor((m + nu_3(M_Q))/2) <= floor(2m/3)), exercising all five proof cases
       (Case 1 degree-1 row, Case 2 size-2 support, Case 3 shared pair, Case 4 multiplicity-3
       rank-3 block, Case 5 shortest Berge cycle in I(B_set) with multiplicity 1 and 2);
     - Exact sharpness checks at m = 4k (disjoint K_4^(3)) and m = 4k + 3 over F_2, and
       nu_3-interpolated signed (+/-1) blocks over Q;
     - All binomial, 3^5 < 2^8, floor, and double-factorial supermultiplicativity inequalities.
  2. Lemma 1 & Theorem 2(1) (Unnamed spanning-forest + Motzkin noncrossing chord decoder):
     - Exact round-trip encoding and unnamed decoding across R_{n+1, 0}(G) (loop-free dipoles,
       loop-dipoles, multi-face ribbon tables, and monogon-saturated cycles contained in D_F).
  3. Lemma 1 & Theorem 2(2)-(3) (Unnamed leaf-contracted super-face dipole closure decoder):
     - Exact round-trip encoding and unnamed decoding across D_K(G), D_K^loop(G), and X_K(G)
       (c_1 = 0, 1, 2; r_dip in {0, 1, 2, 3}; odd and even determinants), confirming
       c_1 + s_dip <= floor((n + 1 + c_1)/2) over F_2 (sharp 1/2 when c_1 = 0) and
       s_dip <= floor((m_dip + nu_3)/2) over Q.
  4. Proposition 1 (Strict four-tier S^3 triple-registration hierarchy & resolution of Round 1's
     non-native P = 1 planar-dipole question):
     - Explicit n = 3 (36-dart) non-native loop-free planar-dipole S^3 witness (det B_bar = -1,
       P = 1, g(K_T) = 0, all four 3-colour residue surfaces spherical -> 72-tetrahedron S^3,
       while (F T_0)^2 != id and c(A^-1 C_0) = 14 != 18);
     - Exhaustive D(Q_3) check (X(Q_3) & D(Q_3) == empty) and explicit n = 2 (24-dart) Q_3
       48-tetrahedron S^3 witnesses with loop-dipole profile (2, 2, 2) (c_1 = 0) and multi-face
       planar ribbon profiles (1, 2, 3) (c_1 = 1) and (1, 1, 4) (c_1 = 2).
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
import itertools
from math import comb
import random
import time


# ---------------------------------------------------------------------------
# Helpers: permutations, faces, double factorial, and Tietze group checks
# ---------------------------------------------------------------------------


def double_fact(k: int) -> int:
    if k <= 0:
        return 1
    res = 1
    for v in range(k, 0, -2):
        res *= v
    return res


def cyc_count(perm: list[int]) -> int:
    n = len(perm)
    vis = [False] * n
    c = 0
    for i in range(n):
        if not vis[i]:
            c += 1
            cur = i
            while not vis[cur]:
                vis[cur] = True
                cur = perm[cur]
    return c


def compute_faces(A: list[int], U: list[int]) -> tuple[list[int], list[list[int]], list[int]]:
    n_darts = len(A)
    ai = [0] * n_darts
    for i, x in enumerate(A):
        ai[x] = i
    F = [ai[U[x]] for x in range(n_darts)]
    vis = [False] * n_darts
    faces: list[list[int]] = []
    face_of = [0] * n_darts
    for d in range(n_darts):
        if not vis[d]:
            cyc = []
            cur = d
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                face_of[cur] = len(faces)
                cur = F[cur]
            faces.append(cyc)
    return F, faces, face_of


def ut_components(U: list[int], T: list[int]) -> list[list[int]]:
    n_darts = len(U)
    vis = [False] * n_darts
    comps = []
    for d in range(n_darts):
        if not vis[d]:
            comp = []
            st = [d]
            vis[d] = True
            while st:
                u = st.pop()
                comp.append(u)
                for w in (U[u], T[u]):
                    if not vis[w]:
                        vis[w] = True
                        st.append(w)
            comps.append(comp)
    return comps


def hypergraph_closure(seed: set[int], edges: list[frozenset[int]]) -> set[int]:
    known = set(seed)
    changed = True
    while changed:
        changed = False
        for e in edges:
            diff = e - known
            if len(diff) == 1:
                known.update(diff)
                changed = True
    return known


# ---------------------------------------------------------------------------
# Suite 1: Theorem 1 (Sharp shortest-Berge-cycle & rank-3-packing seed bound)
# ---------------------------------------------------------------------------


def shortest_berge_cycle_seed(verts: set[int], distinct_triples: list[frozenset[int]]) -> set[int]:
    """
    Find a shortest simple cycle C = (x_1, e_1, ..., x_k, e_k, x_1) in the bipartite
    incidence graph I(B_set) of a linear 3-uniform hypergraph with |E(I)| >= |V(I)|,
    and return S_1 = {x_1, ..., x_k} (k >= 3), asserting |cl(S_1)| >= 2*k.
    """
    v_list = sorted(verts)
    e_list = list(distinct_triples)
    adj: dict[tuple[str, int], list[tuple[str, int]]] = {("v", x): [] for x in v_list}
    for idx, e in enumerate(e_list):
        assert len(e) == 3
        adj[("e", idx)] = []
        for x in sorted(e):
            adj[("v", x)].append(("e", idx))
            adj[("e", idx)].append(("v", x))

    best_len = 10**9
    best_cycle: list[tuple[str, int]] | None = None

    for x0 in v_list:
        start = ("v", x0)
        dist = {start: 0}
        par: dict[tuple[str, int], tuple[str, int] | None] = {start: None}
        q = deque([start])
        while q:
            u = q.popleft()
            du = dist[u]
            if 2 * du + 1 >= best_len:
                break
            for w in adj[u]:
                if w not in dist:
                    dist[w] = du + 1
                    par[w] = u
                    q.append(w)
                elif par[u] != w:
                    anc_u = []
                    cu: tuple[str, int] | None = u
                    while cu is not None:
                        anc_u.append(cu)
                        cu = par[cu]
                    anc_w = []
                    cw: tuple[str, int] | None = w
                    set_u = set(anc_u)
                    while cw is not None and cw not in set_u:
                        anc_w.append(cw)
                        cw = par[cw]
                    assert cw is not None
                    idx_lca = anc_u.index(cw)
                    cyc = anc_u[: idx_lca + 1] + list(reversed(anc_w))
                    if len(cyc) < best_len:
                        best_len = len(cyc)
                        best_cycle = cyc

    assert best_cycle is not None and best_len % 2 == 0
    k = best_len // 2
    assert k >= 3, f"Linearity forbids 4-cycles in I(B_set); got k={k}"
    s1 = {node[1] for node in best_cycle if node[0] == "v"}
    assert len(s1) == k
    cl1 = hypergraph_closure(s1, e_list)
    assert len(cl1) >= 2 * k, f"Shortest Berge cycle closure had size {len(cl1)} < {2 * k}"
    return s1


def extract_f2_basis(edges: list[frozenset[int]]) -> list[frozenset[int]]:
    basis_vecs: list[int] = []
    chosen: list[frozenset[int]] = []
    for e in edges:
        mask = 0
        for v in e:
            mask |= 1 << v
        x = mask
        for b in basis_vecs:
            x = min(x, x ^ b)
        if x:
            basis_vecs.append(x)
            chosen.append(e)
    return chosen


def find_f2_sharp_half_seed(
    verts: set[int], edges: list[frozenset[int]], branch_hits: set[str] | None = None
) -> set[int]:
    """Constructive Theorem 1 algorithm over F_2: |S_0| <= floor(|verts| / 2)."""
    m = len(verts)
    if m == 0:
        return set()
    assert all(len(e) in (2, 3) and e <= verts for e in edges)
    basis = extract_f2_basis(edges)
    assert len(basis) == m, f"Expected F_2-rank {m}, got {len(basis)}"

    # Case 1: degree-1 row in basis
    deg: dict[int, list[frozenset[int]]] = {v: [] for v in verts}
    for e in basis:
        for v in e:
            deg[v].append(e)
    for v in sorted(verts):
        assert len(deg[v]) >= 1
        if len(deg[v]) == 1:
            if branch_hits is not None:
                branch_hits.add("thm1_case1_deg1_f2")
            ev = deg[v][0]
            s0 = find_f2_sharp_half_seed(verts - {v}, [e for e in basis if e != ev], branch_hits)
            assert hypergraph_closure(s0, edges) == verts
            assert len(s0) <= m // 2
            return s0

    # Case 2: size-2 support in basis
    pairs = [e for e in basis if len(e) == 2]
    if pairs:
        if branch_hits is not None:
            branch_hits.add("thm1_case2_pair_f2")
        s1 = {min(pairs[0])}
    else:
        # Case 3: two distinct 3-supports sharing 2 vertices
        s1 = None
        seen_pairs: dict[tuple[int, int], frozenset[int]] = {}
        for e in basis:
            a, b, c = sorted(e)
            for pr in ((a, b), (a, c), (b, c)):
                if pr in seen_pairs:
                    if branch_hits is not None:
                        branch_hits.add("thm1_case3_shared_pair_f2")
                    s1 = set(pr)
                    break
                seen_pairs[pr] = e
            if s1 is not None:
                break
        # Case 5: linear 3-uniform -> shortest Berge cycle in I(B_set)
        if s1 is None:
            if branch_hits is not None:
                branch_hits.add("thm1_case5_berge_cycle_f2")
            s1 = shortest_berge_cycle_seed(verts, basis)

    k1 = hypergraph_closure(s1, basis)
    assert len(k1) >= 2 * len(s1)
    u1 = verts - k1
    proj = [frozenset(e & u1) for e in basis if len(e & u1) >= 2]
    s0 = s1 | find_f2_sharp_half_seed(u1, proj, branch_hits)
    assert hypergraph_closure(s0, edges) == verts
    assert len(s0) <= m // 2
    return s0


def extract_q_basis_columns(
    row_ids: list[int], cols: list[dict[int, Fraction]]
) -> list[dict[int, Fraction]]:
    """Select |row_ids| Q-linearly independent columns via exact Fraction Gaussian elimination."""
    m = len(row_ids)
    r_pos = {r: i for i, r in enumerate(row_ids)}
    pivots: dict[int, list[Fraction]] = {}
    chosen: list[dict[int, Fraction]] = []
    for col in cols:
        vec = [col.get(r, Fraction(0)) for r in row_ids]
        if not any(vec):
            continue
        w = list(vec)
        for p_idx in sorted(pivots.keys()):
            if w[p_idx] != 0:
                factor = w[p_idx]
                p_vec = pivots[p_idx]
                for j in range(p_idx, m):
                    w[j] -= factor * p_vec[j]
        nz = next((j for j in range(m) if w[j] != 0), None)
        if nz is not None:
            inv = Fraction(1, 1) / w[nz]
            pivots[nz] = [x * inv for x in w]
            chosen.append({r: col[r] for r in row_ids if col.get(r, Fraction(0)) != 0})
            if len(chosen) == m:
                break
    return chosen


def compute_exact_nu3_q(verts: set[int], cols: list[dict[int, Fraction]]) -> int:
    """Exact maximum vertex-disjoint packing number nu_3(M_Q) of rank-3 exact-3-support triples."""
    by_supp: dict[frozenset[int], list[dict[int, Fraction]]] = {}
    for col in cols:
        supp = frozenset(r for r in verts if col.get(r, Fraction(0)) != 0)
        if len(supp) == 3:
            by_supp.setdefault(supp, []).append(col)
    t3_list: list[frozenset[int]] = []
    for supp, c_list in by_supp.items():
        if len(c_list) >= 3 and len(extract_q_basis_columns(sorted(supp), c_list)) == 3:
            t3_list.append(supp)

    def max_pack(idx: int, used: set[int]) -> int:
        if idx == len(t3_list):
            return 0
        best = max_pack(idx + 1, used)
        t = t3_list[idx]
        if not (t & used):
            best = max(best, 1 + max_pack(idx + 1, used | set(t)))
        return best

    return max_pack(0, set())


def find_q_berge_rank_seed(
    verts: set[int], cols: list[dict[int, Fraction]], branch_hits: set[str] | None = None
) -> set[int]:
    """
    Constructive Theorem 1 algorithm over Q:
      |S_0| <= floor((|verts| + nu_3(M_Q)) / 2) <= floor(2 * |verts| / 3).
    """
    m = len(verts)
    if m == 0:
        return set()
    v_sorted = sorted(verts)
    all_supps = [
        frozenset(r for r in verts if c.get(r, Fraction(0)) != 0)
        for c in cols
        if any(c.get(r, Fraction(0)) != 0 for r in verts)
    ]
    assert all(len(s) in (2, 3) for s in all_supps)
    nu3_here = compute_exact_nu3_q(verts, cols)

    basis_cols = extract_q_basis_columns(v_sorted, cols)
    assert len(basis_cols) == m, f"Expected Q-rank {m}, got {len(basis_cols)}"
    b_supps = [frozenset(c.keys()) for c in basis_cols]
    b_set = list(dict.fromkeys(b_supps))

    # Case 1: degree-1 row in basis multiset
    row_deg = {v: [] for v in v_sorted}
    for j, e in enumerate(b_supps):
        for v in e:
            row_deg[v].append(j)
    for v in v_sorted:
        assert len(row_deg[v]) >= 1
        if len(row_deg[v]) == 1:
            if branch_hits is not None:
                branch_hits.add("thm1_case1_deg1_q")
            j_only = row_deg[v][0]
            rem_basis = [c for idx, c in enumerate(basis_cols) if idx != j_only]
            s0 = find_q_berge_rank_seed(verts - {v}, rem_basis, branch_hits)
            assert hypergraph_closure(s0, all_supps) == verts
            assert len(s0) <= (m + nu3_here) // 2
            return s0

    # Case 2: size-2 support in basis
    pairs = [e for e in b_supps if len(e) == 2]
    used_case4 = False
    if pairs:
        if branch_hits is not None:
            branch_hits.add("thm1_case2_pair_q")
        s1 = {min(pairs[0])}
    else:
        # Case 3: two distinct 3-supports sharing 2 vertices
        s1 = None
        seen_p: dict[tuple[int, int], frozenset[int]] = {}
        for e in b_set:
            a, b, c = sorted(e)
            for pr in ((a, b), (a, c), (b, c)):
                if pr in seen_p:
                    if branch_hits is not None:
                        branch_hits.add("thm1_case3_shared_pair_q")
                    s1 = set(pr)
                    break
                seen_p[pr] = e
            if s1 is not None:
                break

        # Case 4: multiplicity-3 support in basis
        if s1 is None:
            counts: dict[frozenset[int], int] = {}
            for e in b_supps:
                counts[e] = counts.get(e, 0) + 1
            mult3 = [e for e, cnt in counts.items() if cnt >= 3]
            if mult3:
                assert counts[mult3[0]] == 3
                if branch_hits is not None:
                    branch_hits.add("thm1_case4_mult3_q")
                s1 = set(sorted(mult3[0])[:2])
                used_case4 = True
            else:
                # Case 5: linear B_set with multiplicities in {1, 2} -> shortest Berge cycle!
                if branch_hits is not None:
                    branch_hits.add("thm1_case5_berge_cycle_q")
                    if any(cnt == 2 for cnt in counts.values()):
                        branch_hits.add("thm1_case5_with_mult2_q")
                s1 = shortest_berge_cycle_seed(verts, b_set)

    k1 = hypergraph_closure(s1, b_set)
    if used_case4:
        assert len(k1) >= 3
    else:
        assert len(k1) >= 2 * len(s1)
    u1 = verts - k1
    proj_cols = []
    for c in basis_cols:
        pc = {r: val for r, val in c.items() if r in u1 and val != 0}
        if pc:
            assert len(pc) in (2, 3)
            proj_cols.append(pc)
    if used_case4:
        assert compute_exact_nu3_q(u1, proj_cols) <= nu3_here - 1
    s0 = s1 | find_q_berge_rank_seed(u1, proj_cols, branch_hits)
    assert hypergraph_closure(s0, all_supps) == verts
    assert len(s0) <= (m + nu3_here) // 2
    return s0


def verify_suite_1_theorem_1() -> None:
    print("[Suite 1] Verifying Theorem 1 (Shortest-Berge-cycle sharp 1/2 F_2 & nu_3-interpolated Q bounds)...")
    # 1. Numerical & double-factorial supermultiplicativity identities
    assert 3**5 == 243 < 256 == 2**8
    for n in range(1, 30):
        assert comb(12 * n, 2 * n + 2) * (3 ** (10 * n - 2)) <= 2 ** (28 * n)
        assert sum(comb(2 * n + 2, 2 * s) for s in range(n + 2)) == 2 ** (2 * n + 1)
        assert sum(comb(12 * n, 2 * s) for s in range(6 * n + 1)) == 2 ** (12 * n - 1)
    for a in range(0, 15):
        for b in range(0, 15):
            assert double_fact(2 * a - 1) * double_fact(2 * b - 1) <= double_fact(2 * (a + b) - 1)

    branch_hits: set[str] = set()

    # 2. Exact F_2 sharpness barriers at m = 4k (disjoint K_4^(3)) and m = 4k + 3
    for k in range(1, 4):
        m4 = 4 * k
        e4 = [
            frozenset(c)
            for j in range(k)
            for c in itertools.combinations(range(4 * j, 4 * j + 4), 3)
        ]
        s4 = find_f2_sharp_half_seed(set(range(m4)), e4, branch_hits)
        assert len(s4) == 2 * k == m4 // 2
        if k <= 2:
            for sub in itertools.combinations(range(m4), 2 * k - 1):
                assert len(hypergraph_closure(set(sub), e4)) < m4

        m_odd = 4 * k + 3
        b0 = 4 * k
        e_odd = list(e4) + [
            frozenset((b0, b0 + 1)),
            frozenset((b0 + 1, b0 + 2)),
            frozenset((b0, b0 + 1, b0 + 2)),
        ]
        s_odd = find_f2_sharp_half_seed(set(range(m_odd)), e_odd, branch_hits)
        assert len(s_odd) == 2 * k + 1 == m_odd // 2
        if k == 1:
            for sub in itertools.combinations(range(m_odd), 2 * k):
                assert len(hypergraph_closure(set(sub), e_odd)) < m_odd

    # 3. 455 random & linear-heavy F_2-basis trials across m = 3..32
    rng = random.Random(20261210)
    f2_tested = 0
    for m in [3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 19, 24, 32]:
        cands3 = [frozenset(c) for c in itertools.combinations(range(m), 3)]
        cands2 = [frozenset(c) for c in itertools.combinations(range(m), 2)]
        for trial in range(35):
            if trial % 3 == 0:
                rng.shuffle(cands3)
                up = set()
                pool = []
                for e in cands3:
                    a, b, c = sorted(e)
                    if (a, b) not in up and (a, c) not in up and (b, c) not in up:
                        pool.append(e)
                        up.update(((a, b), (a, c), (b, c)))
                pool.extend(rng.sample(cands3, min(len(cands3), 4 * m)))
            elif trial % 3 == 1:
                pool = rng.sample(cands3, min(len(cands3), 5 * m))
            else:
                pool = rng.sample(cands2, 1) + rng.sample(cands3, min(len(cands3), 5 * m))
            b = extract_f2_basis(pool)
            if len(b) == m:
                f2_tested += 1
                sd = find_f2_sharp_half_seed(set(range(m)), b, branch_hits)
                assert len(sd) <= m // 2

    # 4. Q-rank matrices: explicit multiplicity-2 linear Berge-cycle fixture (nu_3 = 0 -> <= m//2),
    #    nu_3 in {0, 1, 2, 3} det=-4 blocks, degree-1 / pair / shared-pair fixtures, + 120 random Q-matrices!
    cols_mult2_m6 = [
        {0: Fraction(1), 1: Fraction(1), 2: Fraction(1)},
        {0: Fraction(1), 1: Fraction(-1), 2: Fraction(2)},
        {2: Fraction(1), 3: Fraction(1), 4: Fraction(1)},
        {2: Fraction(2), 3: Fraction(-1), 4: Fraction(1)},
        {4: Fraction(1), 5: Fraction(1), 0: Fraction(1)},
        {4: Fraction(1), 5: Fraction(2), 0: Fraction(-1)},
    ]
    assert compute_exact_nu3_q(set(range(6)), cols_mult2_m6) == 0
    s_m6 = find_q_berge_rank_seed(set(range(6)), cols_mult2_m6, branch_hits)
    assert len(s_m6) <= 6 // 2 == 3

    # Explicit nu_3 in {0, 1, 2, 3} blocks + linear 8-vertex difference-set Berge block
    for k_nu3 in (0, 1, 2, 3):
        cols_mix: list[dict[int, Fraction]] = []
        for j in range(k_nu3):
            b = 3 * j
            cols_mix.extend(
                [
                    {b: Fraction(1), b + 1: Fraction(1), b + 2: Fraction(-1)},
                    {b: Fraction(1), b + 1: Fraction(-1), b + 2: Fraction(1)},
                    {b: Fraction(-1), b + 1: Fraction(1), b + 2: Fraction(1)},
                ]
            )
        off = 3 * k_nu3
        for a, b, c in [
            (0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 7), (5, 6, 0), (6, 7, 1), (7, 0, 2)
        ]:
            cols_mix.append({off + a: Fraction(1), off + b: Fraction(1), off + c: Fraction(2)})
        m_tot = off + 8
        assert compute_exact_nu3_q(set(range(m_tot)), cols_mix) == k_nu3
        s_mix = find_q_berge_rank_seed(set(range(m_tot)), cols_mix, branch_hits)
        assert len(s_mix) <= (m_tot + k_nu3) // 2

    # 120 random full-Q-rank {2, 3}-matrix trials across m in {3, 4, 5, 6, 7, 9, 12, 15}
    q_tested = 0
    for m_q in [3, 4, 5, 6, 7, 9, 12, 15]:
        cands3_q = list(itertools.combinations(range(m_q), 3))
        cands2_q = list(itertools.combinations(range(m_q), 2))
        for t_q in range(15):
            cols_rq: list[dict[int, Fraction]] = []
            for _ in range(3 * m_q):
                if t_q % 4 == 0 and cands2_q and rng.random() < 0.2:
                    sp = rng.choice(cands2_q)
                else:
                    sp = rng.choice(cands3_q)
                cols_rq.append({v: Fraction(rng.choice([-2, -1, 1, 2])) for v in sp})
            if len(extract_q_basis_columns(list(range(m_q)), cols_rq)) == m_q:
                q_tested += 1
                nu3_rq = compute_exact_nu3_q(set(range(m_q)), cols_rq)
                sd_rq = find_q_berge_rank_seed(set(range(m_q)), cols_rq, branch_hits)
                assert len(sd_rq) <= (m_q + nu3_rq) // 2

    # Also exercise Case 1, Case 2, Case 3 over Q explicitly
    cols_c123 = [
        {0: Fraction(1), 1: Fraction(1)},  # Case 2 pair
        {1: Fraction(1), 2: Fraction(-1), 3: Fraction(1)},
        {1: Fraction(2), 2: Fraction(1), 4: Fraction(-1)},
        {3: Fraction(1), 4: Fraction(1), 5: Fraction(1)},  # vertex 5 has deg 1 -> Case 1!
        {0: Fraction(1), 2: Fraction(1), 3: Fraction(2)},
        {0: Fraction(2), 3: Fraction(-1), 4: Fraction(1)},
    ]
    s_c123 = find_q_berge_rank_seed(set(range(6)), cols_c123, branch_hits)
    assert len(s_c123) <= 3

    cols_c3_direct = [
        {0: Fraction(1), 1: Fraction(1), 2: Fraction(1)},
        {0: Fraction(1), 1: Fraction(-1), 3: Fraction(1)},
        {2: Fraction(1), 3: Fraction(1), 4: Fraction(1)},
        {0: Fraction(1), 2: Fraction(-1), 4: Fraction(2)},
        {1: Fraction(1), 3: Fraction(2), 4: Fraction(-1)},
    ]
    s_c3d = find_q_berge_rank_seed(set(range(5)), cols_c3_direct, branch_hits)
    assert len(s_c3d) <= 2

    req_thm1 = {
        "thm1_case1_deg1_f2",
        "thm1_case2_pair_f2",
        "thm1_case3_shared_pair_f2",
        "thm1_case5_berge_cycle_f2",
        "thm1_case1_deg1_q",
        "thm1_case2_pair_q",
        "thm1_case3_shared_pair_q",
        "thm1_case4_mult3_q",
        "thm1_case5_berge_cycle_q",
        "thm1_case5_with_mult2_q",
    }
    assert req_thm1 <= branch_hits, f"Missing Theorem 1 branches: {sorted(req_thm1 - branch_hits)}"
    print(
        f"  Suite 1 passed ({f2_tested} F_2-bases + {q_tested} random Q-matrices & nu_3 suites; "
        "all 10 Theorem 1 branches hit)."
    )


# ---------------------------------------------------------------------------
# Suite 2: Lemma 1 & Theorem 2(1) (Unnamed Spanning-Forest + Motzkin Decoder)
# ---------------------------------------------------------------------------


def encode_planar_ribbon_motzkin(
    A: list[int], U: list[int], T: list[int], branch_hits: set[str] | None = None
) -> tuple[list[int], list[tuple[int, int]], str]:
    """
    Unnamed Theorem 2(1) encoder for any T in R_{n+1, 0}(G):
    Returns (D_F, Pi_F, motzkin_word) with |D_F| = 2(n+1) and len(motzkin_word) = 10n - 2.
    """
    n_darts = len(A)
    n = n_darts // 12
    F, faces, face_of = compute_faces(A, U)
    assert len(faces) == 2 * n + 2
    assert cyc_count([F[T[x]] for x in range(n_darts)]) == 5 * n + 1

    # Select a spanning forest F_tree of n + 1 inter-face bands of R(T) via union-find on faces
    parent = list(range(2 * n + 2))

    def find(u: int) -> int:
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    forest_bands: list[tuple[int, int]] = []
    for x in range(n_darts):
        y = T[x]
        if x < y:
            fx, fy = face_of[x], face_of[y]
            rx, ry = find(fx), find(fy)
            if rx != ry:
                parent[rx] = ry
                forest_bands.append((x, y))
    assert len(forest_bands) == n + 1, f"Expected n+1={n+1} forest bands, got {len(forest_bands)}"

    D_F = sorted(d for pr in forest_bands for d in pr)
    d_set = set(D_F)
    pos_df = {d: i for i, d in enumerate(D_F)}
    Pi_F = sorted((pos_df[x], pos_df[y]) for x, y in forest_bands)

    T_F = list(range(n_darts))
    for x, y in forest_bands:
        T_F[x], T_F[y] = y, x
    F_hat = [F[T_F[x]] for x in range(n_darts)]

    # Extract cycles of F_hat and restrict to D \ D_F
    vis = [False] * n_darts
    rem_cycles: list[list[int]] = []
    n_fhat_cycles = 0
    for d in range(n_darts):
        if not vis[d]:
            n_fhat_cycles += 1
            cyc = []
            cur = d
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                cur = F_hat[cur]
            rem_c = [x for x in cyc if x not in d_set]
            if not rem_c:
                if branch_hits is not None:
                    branch_hits.add("lemma1_saturated_fhat_cycle")
            else:
                m0 = min(rem_c)
                idx0 = rem_c.index(m0)
                rem_cycles.append(rem_c[idx0:] + rem_c[:idx0])
    assert n_fhat_cycles == n + 1
    rem_cycles.sort(key=lambda c: c[0])

    chars: list[str] = []
    for rc in rem_cycles:
        pos_rc = {d: i for i, d in enumerate(rc)}
        for i, d in enumerate(rc):
            td = T[d]
            if td == d:
                chars.append("0")
            else:
                assert td in pos_rc, "Non-forest band crossed between distinct contracted F_hat cycles!"
                chars.append("(" if i < pos_rc[td] else ")")
    motzkin = "".join(chars)
    assert len(motzkin) == 10 * n - 2
    return D_F, Pi_F, motzkin


def decode_planar_ribbon_motzkin(
    A: list[int], U: list[int], code: tuple[list[int], list[tuple[int, int]], str]
) -> list[int]:
    """Unnamed Theorem 2(1) round-trip decoder using ONLY (A, U) and (D_F, Pi_F, motzkin_word)."""
    D_F, Pi_F, motzkin = code
    n_darts = len(A)
    F, _, _ = compute_faces(A, U)
    d_set = set(D_F)

    T_rec = list(range(n_darts))
    T_F = list(range(n_darts))
    for ia, ib in Pi_F:
        x, y = D_F[ia], D_F[ib]
        T_rec[x], T_rec[y] = y, x
        T_F[x], T_F[y] = y, x

    F_hat = [F[T_F[x]] for x in range(n_darts)]
    vis = [False] * n_darts
    rem_cycles: list[list[int]] = []
    for d in range(n_darts):
        if not vis[d]:
            cyc = []
            cur = d
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                cur = F_hat[cur]
            rem_c = [x for x in cyc if x not in d_set]
            if rem_c:
                m0 = min(rem_c)
                idx0 = rem_c.index(m0)
                rem_cycles.append(rem_c[idx0:] + rem_c[:idx0])
    rem_cycles.sort(key=lambda c: c[0])

    ptr = 0
    for rc in rem_cycles:
        st: list[int] = []
        for d in rc:
            ch = motzkin[ptr]
            ptr += 1
            if ch == "0":
                T_rec[d] = d
            elif ch == "(":
                st.append(d)
            elif ch == ")":
                open_d = st.pop()
                T_rec[open_d] = d
                T_rec[d] = open_d
            else:
                raise AssertionError(f"Invalid Motzkin symbol {ch}")
        assert not st
    assert ptr == len(motzkin)
    return T_rec


# ---------------------------------------------------------------------------
# Suite 3: Lemma 1 & Theorem 2(2)-(3) (Unnamed Super-Face Dipole Closure Decoder)
# ---------------------------------------------------------------------------


def build_super_faces_from_pre(
    F: list[int], n_darts: int, D_pre: list[int], Pi_pre: list[tuple[int, int]]
) -> tuple[list[list[int]], dict[int, int]]:
    d_pre_set = set(D_pre)
    T_pre = list(range(n_darts))
    for ia, ib in Pi_pre:
        x, y = D_pre[ia], D_pre[ib]
        T_pre[x], T_pre[y] = y, x
    F_hat = [F[T_pre[x]] for x in range(n_darts)]
    vis = [False] * n_darts
    sfaces: list[list[int]] = []
    for d in range(n_darts):
        if not vis[d]:
            cyc = []
            cur = d
            while not vis[cur]:
                vis[cur] = True
                cyc.append(cur)
                cur = F_hat[cur]
            rem_c = [x for x in cyc if x not in d_pre_set]
            assert len(rem_c) >= 1, "Every super-face under F_pre must meet D \\ D_pre!"
            m0 = min(rem_c)
            idx0 = rem_c.index(m0)
            sfaces.append(rem_c[idx0:] + rem_c[:idx0])
    sfaces.sort(key=lambda c: c[0])
    sf_of: dict[int, int] = {}
    for u_idx, sf in enumerate(sfaces):
        for d in sf:
            sf_of[d] = u_idx
    return sfaces, sf_of


def encode_superface_dipole_closure(
    A: list[int],
    U: list[int],
    T: list[int],
    mod2: bool,
    branch_hits: set[str] | None = None,
):
    """
    Unnamed Theorem 2(2)-(3) encoder for any T in X_K(G):
    Returns (code, c_1, s_dip, nu3_val) where
      code = (D_pre, Pi_pre, tau_dart, sigma_cyc, E_adj, off_adj, F_seed, Pi_dip, off_seed).
    """
    n_darts = len(A)
    n = n_darts // 12
    F, faces, face_of = compute_faces(A, U)
    f_cnt = len(faces)
    assert f_cnt == 2 * n + 2

    # 1. Identify connected components of R(T) and select F_pre of size c_1
    r_adj: dict[int, list[tuple[int, int, int]]] = {i: [] for i in range(f_cnt)}
    for x in range(n_darts):
        y = T[x]
        if x < y:
            fx, fy = face_of[x], face_of[y]
            if fx != fy:
                r_adj[fx].append((fy, x, y))
                r_adj[fy].append((fx, x, y))

    f_vis = [False] * f_cnt
    r_comps: list[list[int]] = []
    pre_bands: list[tuple[int, int]] = []
    for f0 in range(f_cnt):
        if not f_vis[f0]:
            comp_f = []
            tree_edges: list[tuple[int, int, int, int]] = []
            f_vis[f0] = True
            q = deque([f0])
            while q:
                u = q.popleft()
                comp_f.append(u)
                for w, dx, dy in r_adj[u]:
                    if not f_vis[w]:
                        f_vis[w] = True
                        tree_edges.append((u, w, dx, dy))
                        q.append(w)
            r_comps.append(comp_f)
            if len(comp_f) >= 3:
                # Find a leaf of this spanning tree and omit its single incident tree band
                t_deg: dict[int, int] = {u: 0 for u in comp_f}
                for u, w, _, _ in tree_edges:
                    t_deg[u] += 1
                    t_deg[w] += 1
                leaf = min(u for u in comp_f if t_deg[u] == 1)
                kept = [(dx, dy) for u, w, dx, dy in tree_edges if u != leaf and w != leaf]
                assert len(kept) == len(comp_f) - 2
                pre_bands.extend(kept)

    assert len(r_comps) == n + 1
    c_1 = sum(1 for c in r_comps if len(c) == 1)
    assert len(pre_bands) == c_1
    if branch_hits is not None:
        branch_hits.add(f"c1_eq_{min(c_1, 2)}")

    D_pre = sorted(d for pr in pre_bands for d in pr)
    d_pre_set = set(D_pre)
    pos_dpre = {d: i for i, d in enumerate(D_pre)}
    Pi_pre = sorted((pos_dpre[x], pos_dpre[y]) for x, y in pre_bands)

    sfaces, sf_of = build_super_faces_from_pre(F, n_darts, D_pre, Pi_pre)
    f_hat = len(sfaces)
    assert f_hat == 2 * n + 2 - c_1

    # 2. Build tau_dart in {0, 1, 2, 3}^{D \ D_pre}
    tau_map: dict[int, int] = {}
    inter_in_sf: list[list[int]] = [[] for _ in range(f_hat)]
    for u_idx, sf in enumerate(sfaces):
        pos_sf = {d: i for i, d in enumerate(sf)}
        for i, d in enumerate(sf):
            td = T[d]
            if td == d:
                tau_map[d] = 0
            elif sf_of[td] == u_idx:
                if branch_hits is not None:
                    branch_hits.add("has_loop_band")
                tau_map[d] = 1 if i < pos_sf[td] else 2
            else:
                tau_map[d] = 3
                inter_in_sf[u_idx].append(d)

    rem_darts = sorted(set(range(n_darts)) - d_pre_set)
    tau_dart = [tau_map[d] for d in rem_darts]

    # 3. Identify the m_dip = n + 1 - c_1 super-face dipoles
    m_dip = n + 1 - c_1
    dip_pairs_set: set[tuple[int, int]] = set()
    for d in rem_darts:
        if tau_map[d] == 3:
            su, sw = sf_of[d], sf_of[T[d]]
            assert su != sw
            dip_pairs_set.add((min(su, sw), max(su, sw)))
    dipoles = sorted(dip_pairs_set)
    assert len(dipoles) == m_dip
    dip_of_sf: dict[int, int] = {}
    for p_idx, (su, sw) in enumerate(dipoles):
        dip_of_sf[su] = p_idx
        dip_of_sf[sw] = p_idx

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    comps_ut = ut_components(U, T)
    closed_ut = [c for c in comps_ut if all(T[d] != d for d in c)]
    assert len(closed_ut) == n + 1
    cyc_darts = {d for c in closed_ut for d in c}
    sigma_cyc = [1 if z in cyc_darts else 0 for z, _ in u_edges]

    # 4. Self-adjacent super-face dipoles E_adj
    E_adj: list[int] = []
    off_adj: list[int] = []
    adj_dipoles: set[int] = set()
    for idx_e, (z, uz) in enumerate(u_edges):
        if z in d_pre_set or uz in d_pre_set:
            continue
        sz, suz = sf_of[z], sf_of[uz]
        if sz != suz and dip_of_sf.get(sz, -1) == dip_of_sf.get(suz, -2):
            p_i = dip_of_sf[sz]
            if p_i not in adj_dipoles:
                adj_dipoles.add(p_i)
                E_adj.append(idx_e)
                x0 = inter_in_sf[sz][0]
                off_adj.append(inter_in_sf[suz].index(T[x0]))

    # 5. Build B_hat columns and cycle-triple propagation rules (r_dip in {0, 1, 2, 3})
    C = [U[T[d]] for d in range(n_darts)]
    init_dipoles = set(adj_dipoles)
    pairs_2: list[frozenset[int]] = []
    arrows_1to1: list[tuple[int, int]] = []
    triples_3: list[frozenset[int]] = []
    bhat_cols: list[dict[int, Fraction]] = []

    for comp in closed_ut:
        x0 = min(comp)
        pos_3 = [x0, C[x0], C[C[x0]]]
        dip_bands: list[tuple[int, int]] = []  # (p_idx, +1/-1 sign on d_p = e_{su} - e_{sw})
        for d in pos_3:
            if d in d_pre_set or tau_map[d] != 3:
                continue
            su, sw = sf_of[d], sf_of[T[d]]
            p_i = dip_of_sf[su]
            fa, fb = dipoles[p_i]
            sgn = 1 if (su == fa and sw == fb) else -1
            dip_bands.append((p_i, sgn))

        r_dip = len(dip_bands)
        if branch_hits is not None:
            branch_hits.add(f"rdip_eq_{r_dip}")
        col_vec: dict[int, Fraction] = {}
        for p_i, sgn in dip_bands:
            col_vec[p_i] = col_vec.get(p_i, Fraction(0)) + Fraction(sgn)
        col_vec = {k: v for k, v in col_vec.items() if v != 0}
        bhat_cols.append(col_vec)

        if r_dip == 1:
            init_dipoles.add(dip_bands[0][0])
        elif r_dip == 2:
            p1, p2 = dip_bands[0][0], dip_bands[1][0]
            if p1 != p2:
                pairs_2.append(frozenset((p1, p2)))
            else:
                # Either p1 in adj_dipoles or bridge-cancelled (col_vec == {})
                assert p1 in adj_dipoles or not col_vec
        elif r_dip == 3:
            d_list = [p for p, _ in dip_bands]
            dist_d = set(d_list)
            if len(dist_d) == 3:
                triples_3.append(frozenset(dist_d))
            elif len(dist_d) == 2:
                p_i = [dp for dp in dist_d if d_list.count(dp) == 2][0]
                p_j = [dp for dp in dist_d if d_list.count(dp) == 1][0]
                arrows_1to1.append((p_i, p_j))
                if p_i not in adj_dipoles:
                    assert p_i not in col_vec and set(col_vec.keys()) == {p_j}
            else:
                assert next(iter(dist_d)) in adj_dipoles

    def close_dips(s_in: set[int]) -> set[int]:
        k_set = set(s_in)
        ch = True
        while ch:
            ch = False
            for src, dst in arrows_1to1:
                if src in k_set and dst not in k_set:
                    k_set.add(dst)
                    ch = True
            for e2 in pairs_2:
                diff = e2 - k_set
                if len(diff) == 1:
                    k_set.update(diff)
                    ch = True
            for t3 in triples_3:
                diff = t3 - k_set
                if len(diff) == 1:
                    k_set.update(diff)
                    ch = True
        return k_set

    known = close_dips(init_dipoles)
    seed_dipoles: set[int] = set()

    # Reduction 0 (1 seed reveals >= 2 dipoles)
    while True:
        rem = set(range(m_dip)) - known
        if not rem:
            break
        pick = None
        for src, dst in arrows_1to1:
            if dst in rem:
                assert src in rem
                pick = src
                break
        if pick is None:
            for e2 in pairs_2:
                inter = e2 & rem
                if inter:
                    assert len(inter) == 2
                    pick = min(inter)
                    break
        if pick is None:
            for t3 in triples_3:
                inter = t3 & rem
                if len(inter) == 2:
                    pick = min(inter)
                    break
        if pick is None:
            break
        seed_dipoles.add(pick)
        nk = close_dips(known | {pick})
        assert len(nk) - len(known) >= 2
        known = nk

    rem_core = set(range(m_dip)) - known
    nu3_bhat = compute_exact_nu3_q(set(range(m_dip)), bhat_cols)
    if rem_core:
        if mod2:
            core_t3 = [t3 for t3 in triples_3 if t3 <= rem_core]
            extra = find_f2_sharp_half_seed(rem_core, core_t3)
        else:
            core_cols = []
            for col in bhat_cols:
                rc = {r: val for r, val in col.items() if r in rem_core and val != 0}
                if rc:
                    assert len(rc) == 3
                    core_cols.append(rc)
            extra = find_q_berge_rank_seed(rem_core, core_cols)
        seed_dipoles.update(extra)
        known = close_dips(known | extra)

    assert known == set(range(m_dip))
    s_dip = len(seed_dipoles)
    if mod2:
        assert s_dip <= m_dip // 2
        assert c_1 + s_dip <= (n + 1 + c_1) // 2
    else:
        assert s_dip <= (m_dip + nu3_bhat) // 2
        assert c_1 + s_dip <= (2 * (n + 1) + c_1) // 3

    # 6. Encode seed_dipoles as super-face subset F_seed + matching Pi_dip + off_seed
    assert not (seed_dipoles & adj_dipoles)
    F_seed = sorted(sf_u for p_i in seed_dipoles for sf_u in dipoles[p_i])
    pos_fseed = {sf_u: i for i, sf_u in enumerate(F_seed)}
    Pi_dip: list[tuple[int, int]] = []
    off_seed: list[int] = []
    for p_i in sorted(seed_dipoles):
        su, sw = dipoles[p_i]
        Pi_dip.append((pos_fseed[su], pos_fseed[sw]))
        x0 = inter_in_sf[su][0]
        off_seed.append(inter_in_sf[sw].index(T[x0]))
    # Sort Pi_dip alongside off_seed canonically
    paired_seed = sorted(zip(Pi_dip, off_seed), key=lambda kv: kv[0])
    Pi_dip = [kv[0] for kv in paired_seed]
    off_seed = [kv[1] for kv in paired_seed]

    # Verify combined offset-product bound <= 2^(5n + 1)
    prod_offsets = 1
    for idx_e in E_adj:
        z, _ = u_edges[idx_e]
        prod_offsets *= len(inter_in_sf[sf_of[z]])
    for ia, _ in Pi_dip:
        prod_offsets *= len(inter_in_sf[F_seed[ia]])
    assert prod_offsets <= 2 ** (5 * n + 1)

    code = (D_pre, Pi_pre, tau_dart, sigma_cyc, E_adj, off_adj, F_seed, Pi_dip, off_seed)
    return code, c_1, s_dip, nu3_bhat


def decode_superface_dipole_closure(A: list[int], U: list[int], code) -> list[int]:
    """Unnamed Theorem 2(2)-(3) round-trip decoder using ONLY (A, U) and code."""
    D_pre, Pi_pre, tau_dart, sigma_cyc, E_adj, off_adj, F_seed, Pi_dip, off_seed = code
    n_darts = len(A)
    F, _, _ = compute_faces(A, U)
    d_pre_set = set(D_pre)

    T_rec: list[int | None] = [None] * n_darts
    for ia, ib in Pi_pre:
        x, y = D_pre[ia], D_pre[ib]
        T_rec[x], T_rec[y] = y, x

    sfaces, sf_of = build_super_faces_from_pre(F, n_darts, D_pre, Pi_pre)
    f_hat = len(sfaces)

    rem_darts = sorted(set(range(n_darts)) - d_pre_set)
    assert len(rem_darts) == len(tau_dart)
    tau_map = {d: t for d, t in zip(rem_darts, tau_dart)}

    inter_in_sf: list[list[int]] = [[] for _ in range(f_hat)]
    pos_in_inter: list[dict[int, int]] = [{} for _ in range(f_hat)]
    for u_idx, sf in enumerate(sfaces):
        st: list[int] = []
        for d in sf:
            tv = tau_map[d]
            if tv == 0:
                T_rec[d] = d
            elif tv == 1:
                st.append(d)
            elif tv == 2:
                od = st.pop()
                T_rec[od] = d
                T_rec[d] = od
            elif tv == 3:
                pos_in_inter[u_idx][d] = len(inter_in_sf[u_idx])
                inter_in_sf[u_idx].append(d)
            else:
                raise AssertionError(f"Invalid tau value {tv}")
        assert not st

    def install_superface_band(x: int, y: int) -> bool:
        if T_rec[x] is not None:
            assert T_rec[x] == y and T_rec[y] == x
            return False
        su, sw = sf_of[x], sf_of[y]
        assert su != sw
        lu, lw = inter_in_sf[su], inter_in_sf[sw]
        assert len(lu) == len(lw) and len(lu) >= 1
        k = len(lu)
        iu, iw = pos_in_inter[su][x], pos_in_inter[sw][y]
        for t in range(k):
            dx = lu[(iu + t) % k]
            dy = lw[(iw - t) % k]
            if T_rec[dx] is not None or T_rec[dy] is not None:
                assert T_rec[dx] == dy and T_rec[dy] == dx
            T_rec[dx] = dy
            T_rec[dy] = dx
        return True

    u_edges = [(z, U[z]) for z in range(n_darts) if z < U[z]]
    for idx_e, off in zip(E_adj, off_adj):
        z, uz = u_edges[idx_e]
        sz, suz = sf_of[z], sf_of[uz]
        install_superface_band(inter_in_sf[sz][0], inter_in_sf[suz][off])

    for (ia, ib), off in zip(Pi_dip, off_seed):
        su, sw = F_seed[ia], F_seed[ib]
        install_superface_band(inter_in_sf[su][0], inter_in_sf[sw][off])

    changed = True
    while changed:
        changed = False
        for idx_e, (z, uz) in enumerate(u_edges):
            if not sigma_cyc[idx_e]:
                continue
            wz, wuz = T_rec[z], T_rec[uz]
            if wz is not None and wuz is not None:
                if install_superface_band(U[wz], U[wuz]):
                    changed = True

    assert all(v is not None for v in T_rec), "Super-face closure decoder left unassigned darts!"
    return [int(v) for v in T_rec]


# ---------------------------------------------------------------------------
# Fixtures, 4-colour link & P = 1 verifiers, and Suites 2, 3, 4
# ---------------------------------------------------------------------------


def check_trivial_group(num_gens: int, relators: list[list[int]]) -> bool:
    def red(w: list[int]) -> list[int]:
        st: list[int] = []
        for x in w:
            if st and st[-1] == -x:
                st.pop()
            else:
                st.append(x)
        while len(st) >= 2 and st[0] == -st[-1]:
            st.pop()
            st.pop(0)
        return st

    rels = [r for r in (red(x) for x in relators) if r]
    alive = set(range(1, num_gens + 1))
    ch = True
    while ch and alive:
        ch = False
        rels = [r for r in (red(x) for x in rels) if r]
        for r in sorted(rels, key=len):
            cnt: dict[int, int] = {}
            for x in r:
                cnt[abs(x)] = cnt.get(abs(x), 0) + 1
            hit = next(((i, x) for i, x in enumerate(r) if cnt[abs(x)] == 1 and abs(x) in alive), None)
            if hit is not None:
                idx, x = hit
                g = abs(x)
                tail = r[idx + 1 :] + r[:idx]
                sub = [-y for y in reversed(tail)] if x > 0 else tail
                alive.remove(g)
                nrels = []
                for r2 in rels:
                    nr: list[int] = []
                    for y in r2:
                        if y == g:
                            nr.extend(sub)
                        elif y == -g:
                            nr.extend([-z for z in reversed(sub)])
                        else:
                            nr.append(y)
                    fr = red(nr)
                    if fr:
                        nrels.append(fr)
                rels = nrels
                ch = True
                break
    return len(alive) == 0


def verify_4colour_spherical_links(A: list[int], U: list[int], C: list[int]) -> None:
    m2 = len(A)
    perms = [list(range(m2)), A, U, C]
    invs = []
    for p in perms:
        ip = [0] * m2
        for i, x in enumerate(p):
            ip[x] = i
        invs.append(ip)
    for omit in range(4):
        a, b, c = [k for k in range(4) if k != omit]
        q1 = [invs[a][perms[b][x]] for x in range(m2)]
        q2 = [invs[a][perms[c][x]] for x in range(m2)]
        q3 = [invs[b][perms[c][x]] for x in range(m2)]
        vis = [False] * m2
        n_comp = 0
        for d in range(m2):
            if not vis[d]:
                n_comp += 1
                st = [d]
                vis[d] = True
                while st:
                    u = st.pop()
                    for w in (q1[u], q2[u]):
                        if not vis[w]:
                            vis[w] = True
                            st.append(w)
        chi = 2 * m2 - 3 * m2 + cyc_count(q1) + cyc_count(q2) + cyc_count(q3)
        assert chi == 2 * n_comp


def all_matchings(items: list[int]):
    if not items:
        yield []
        return
    first = items[0]
    for i in range(1, len(items)):
        for sub in all_matchings(items[1:i] + items[i + 1 :]):
            yield [(first, items[i])] + sub


def int_det(mat: list[list[int]]) -> int:
    m = len(mat)
    if m == 1:
        return mat[0][0]
    if m == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    res = 0
    for c in range(m):
        if mat[0][c]:
            sub = [[mat[r][j] for j in range(m) if j != c] for r in range(1, m)]
            res += (-mat[0][c] if c % 2 else mat[0][c]) * int_det(sub)
    return res


def enumerate_loopfree_dipole_triples(A: list[int], U: list[int]):
    n_darts = len(A)
    n = n_darts // 12
    F, faces, face_of = compute_faces(A, U)
    num_fixed = 2 * n - 2
    records = []
    for M in all_matchings(list(range(2 * n + 2))):
        diffs = [len(faces[fa]) - len(faces[fb]) for fa, fb in M]
        s_abs = sum(abs(df) for df in diffs)
        if s_abs > num_fixed or (num_fixed - s_abs) % 2 != 0:
            continue
        rem_even = (num_fixed - s_abs) // 2
        for extra in itertools.product(range(rem_even + 1), repeat=n + 1):
            if sum(extra) != rem_even:
                continue
            ks = []
            ok = True
            for (fa, fb), df, ex in zip(M, diffs, extra):
                ka, kb = max(0, df) + ex, max(0, -df) + ex
                if len(faces[fa]) - ka < 1:
                    ok = False
                    break
                ks.append((ka, kb))
            if not ok:
                continue
            choice_lists = []
            for (fa, fb), (ka, kb) in zip(M, ks):
                fa_c, fb_c = faces[fa], faces[fb]
                k_act = len(fa_c) - ka
                opts = []
                for fix_a in itertools.combinations(fa_c, ka):
                    sa = set(fix_a)
                    la = [x for x in fa_c if x not in sa]
                    for fix_b in itertools.combinations(fb_c, kb):
                        sb = set(fix_b)
                        lb = [x for x in fb_c if x not in sb]
                        for off in range(k_act):
                            opts.append([(la[i], lb[(off - i) % k_act]) for i in range(k_act)])
                choice_lists.append(opts)
            for prod_choice in itertools.product(*choice_lists):
                T = list(range(n_darts))
                for pairs in prod_choice:
                    for x, y in pairs:
                        T[x], T[y] = y, x
                C = [U[T[x]] for x in range(n_darts)]
                bad = False
                c3 = 0
                for x in range(n_darts):
                    cx = C[x]
                    if cx == x or C[cx] == x:
                        bad = True
                        break
                    c3x = C[C[cx]]
                    if c3x == x:
                        c3 += 1
                    elif C[C[C[c3x]]] != x:
                        bad = True
                        break
                if bad or c3 != 6 * (n + 1):
                    continue
                comps = ut_components(U, T)
                if len(comps) != 2 * n or not all(len(c) == 6 for c in comps):
                    continue
                T0 = list(T)
                closed = []
                for c in comps:
                    fxs = [u for u in c if T[u] == u]
                    if fxs:
                        T0[fxs[0]], T0[fxs[1]] = fxs[1], fxs[0]
                    else:
                        closed.append(c)
                is_native = all(F[T0[F[T0[x]]]] == x for x in range(n_darts))
                B_bar = [[0] * (n + 1) for _ in range(n + 1)]
                for col, pt in enumerate(closed):
                    x = min(pt)
                    pos = {x, C[x], C[C[x]]}
                    for d in pt:
                        if d < T[d]:
                            sgn = 1 if d in pos else -1
                            fd, ftd = face_of[d], face_of[T[d]]
                            for row, (fa, fb) in enumerate(M):
                                if fd == fa and ftd == fb:
                                    B_bar[row][col] += sgn
                                elif fd == fb and ftd == fa:
                                    B_bar[row][col] -= sgn
                records.append((T, M, is_native, int_det(B_bar), B_bar, T0))
    return records


def build_standard_fixtures():
    # K_4 (n = 1)
    U1 = [x ^ 1 for x in range(12)]
    v_sets = [(0, 2, 4), (1, 6, 8), (3, 7, 10), (5, 9, 11)]
    A1 = None
    for signs in itertools.product([0, 1], repeat=4):
        cand = [0] * 12
        for (a, b, c), s in zip(v_sets, signs):
            if s == 0:
                cand[a], cand[b], cand[c] = b, c, a
            else:
                cand[a], cand[c], cand[b] = c, b, a
        if len(compute_faces(cand, U1)[1]) == 4:
            A1 = cand
            break
    assert A1 is not None

    # Cube Q_3 (n = 2)
    edges_cube = [(v, v ^ (1 << b)) for v in range(8) for b in range(3) if v < (v ^ (1 << b))]
    coords = [((1 if (v >> 0) & 1 else -1), (1 if (v >> 1) & 1 else -1), (1 if (v >> 2) & 1 else -1)) for v in range(8)]
    v_darts: list[list[tuple[int, int]]] = [[] for _ in range(8)]
    for idx_e, (v, w) in enumerate(edges_cube):
        v_darts[v].append((2 * idx_e, w))
        v_darts[w].append((2 * idx_e + 1, v))
    A_cube = [0] * 24
    for v in range(8):
        (d0, w0), (d1, w1), (d2, w2) = v_darts[v]
        vec0 = tuple(coords[w0][k] - coords[v][k] for k in range(3))
        vec1 = tuple(coords[w1][k] - coords[v][k] for k in range(3))
        cr = (
            vec0[1] * vec1[2] - vec0[2] * vec1[1],
            vec0[2] * vec1[0] - vec0[0] * vec1[2],
            vec0[0] * vec1[1] - vec0[1] * vec1[0],
        )
        if cr[0] * coords[v][0] + cr[1] * coords[v][1] + cr[2] * coords[v][2] > 0:
            A_cube[d0], A_cube[d1], A_cube[d2] = d1, d2, d0
        else:
            A_cube[d0], A_cube[d2], A_cube[d1] = d2, d1, d0
    U2 = [x ^ 1 for x in range(24)]

    # Simple n = 3 cubic chart (seed = 4: has both odd-det F_2 and even-det Q non-native dipole tables)
    r = random.Random(3004)
    tf = [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]
    for v in range(4, 8):
        a, b, c = tf.pop(r.randrange(len(tf)))
        tf.extend([(a, b, v), (b, c, v), (c, a, v)])
        for _ in range(6):
            i1 = r.randrange(len(tf))
            f1 = tf[i1]
            ed, er = (f1[0], f1[1]), (f1[1], f1[0])
            i2 = next(
                (
                    j
                    for j, f2 in enumerate(tf)
                    if j != i1 and ((f2[0], f2[1]) == er or (f2[1], f2[2]) == er or (f2[2], f2[0]) == er)
                ),
                None,
            )
            if i2 is None:
                continue
            f2 = tf[i2]
            z1 = [x for x in f1 if x not in ed][0]
            z2 = [x for x in f2 if x not in ed][0]
            if z1 != z2 and not any(z1 in t0 and z2 in t0 for t0 in tf):
                u, w = ed
                if (f1.index(w) - f1.index(u)) % 3 != 1:
                    u, w = w, u
                tf[i1] = (z1, z2, w)
                tf[i2] = (z2, z1, u)
    e2d = {}
    A3_s4 = [0] * 36
    for ti, (a, b, c) in enumerate(tf):
        d0, d1, d2 = 3 * ti, 3 * ti + 1, 3 * ti + 2
        A3_s4[d0], A3_s4[d1], A3_s4[d2] = d1, d2, d0
        e2d[(a, b)], e2d[(b, c)], e2d[(c, a)] = d0, d1, d2
    U3_s4 = [e2d[(b, a)] for (a, b), _ in sorted(e2d.items(), key=lambda kv: kv[1])]

    return (A1, U1), (A_cube, U2), (A3_s4, U3_s4)


def build_g3_l31_and_s3_charts() -> tuple[tuple[list[int], list[int]], tuple[list[int], list[int]]]:
    """
    Construct both explicit 36-dart connected cubic vertex-link duals of Proposition 1(1):
      - G_3 = (A_3, U_3) (face lengths [7, 9, 7, 9, 1, 1, 1, 1]): vertex-link dual of a
        closed orientable 3-tetrahedron one-vertex triangulation of L(3, 1) (D_{nat, S^3}(G_3) = empty)
        admitting a non-native loop-free planar-dipole 72-tetrahedron S^3 registration;
      - G'_3 = (A'_3, U'_3) (sorted face lengths (1, 1, 1, 1, 1, 1, 15, 15)): vertex-link dual of a
        closed orientable 3-tetrahedron one-vertex triangulation of S^3 (|D_{nat, S^3}(G'_3)| = 27)
        also admitting a non-native loop-free planar-dipole 72-tetrahedron S^3 registration.
    """
    all_perms = list(itertools.permutations(range(4)))

    def is_even(p):
        return sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0

    odd_perms = [p for p in all_perms if not is_even(p)]

    def flag_au(n_t: int, gluings):
        even_flags = [(t, p) for t in range(n_t) for p in all_perms if is_even(p)]
        fmap = {}
        for t1, f1, t2, f2, pm in gluings:
            ipm = [0] * 4
            for i, x in enumerate(pm):
                ipm[x] = i
            fmap[(t1, f1)] = (t2, tuple(pm))
            fmap[(t2, f2)] = (t1, tuple(ipm))

        def sw(fl, rk):
            t, p = fl
            if rk < 3:
                lst = list(p)
                lst[rk], lst[rk + 1] = lst[rk + 1], lst[rk]
                return (t, tuple(lst))
            t2, pm = fmap[(t, p[3])]
            return (t2, (pm[p[0]], pm[p[1]], pm[p[2]], pm[p[3]]))

        w_of_b = [sw(fl, 1) for fl in even_flags]
        b_of_w = {w: i for i, w in enumerate(w_of_b)}
        return [b_of_w[sw(fl, 2)] for fl in even_flags], [b_of_w[sw(fl, 3)] for fl in even_flags]

    # Unique first 1-tet 1-vertex S^3
    gl1 = None
    for pm01 in odd_perms:
        if pm01[0] != 1:
            continue
        for pm23 in odd_perms:
            if pm23[2] != 3:
                continue
            cand = [(0, 0, 0, 1, pm01), (0, 2, 0, 3, pm23)]
            A1, U1 = flag_au(1, cand)
            vis = {0}
            st = [0]
            while st:
                u = st.pop()
                for w in (A1[u], U1[u]):
                    if w not in vis:
                        vis.add(w)
                        st.append(w)
            if len(vis) == 12 and len(compute_faces(A1, U1)[1]) == 4:
                if any(abs(r[3]) == 1 for r in enumerate_loopfree_dipole_triples(A1, U1)):
                    gl1 = cand
                    break
        if gl1:
            break
    assert gl1 is not None
    pm01_base = gl1[0][4]

    gl2 = None
    for p_a in odd_perms:
        if p_a[2] != 0:
            continue
        for p_b in odd_perms:
            if p_b[1] != 2:
                continue
            for p_c in odd_perms:
                if p_c[3] != 3:
                    continue
                cand2 = [(0, 0, 0, 1, pm01_base), (0, 2, 1, 0, p_a), (1, 1, 1, 2, p_b), (0, 3, 1, 3, p_c)]
                A2, U2 = flag_au(2, cand2)
                vis = {0}
                st = [0]
                while st:
                    u = st.pop()
                    for w in (A2[u], U2[u]):
                        if w not in vis:
                            vis.add(w)
                            st.append(w)
                if len(vis) == 24 and len(compute_faces(A2, U2)[1]) == 6:
                    if any(abs(r[3]) == 1 for r in enumerate_loopfree_dipole_triples(A2, U2)):
                        gl2 = cand2
                        break
            if gl2:
                break
        if gl2:
            break
    assert gl2 is not None

    g3_l31 = None
    g3_s3 = None
    for p_d in odd_perms:
        if p_d[3] != 0:
            continue
        for p_e in odd_perms:
            if p_e[1] != 2:
                continue
            for p_f in odd_perms:
                if p_f[3] != 3:
                    continue
                cand3 = [gl2[0], gl2[1], gl2[2], (0, 3, 2, 0, p_d), (2, 1, 2, 2, p_e), (2, 3, 1, 3, p_f)]
                A3, U3 = flag_au(3, cand3)
                vis = {0}
                st = [0]
                while st:
                    u = st.pop()
                    for w in (A3[u], U3[u]):
                        if w not in vis:
                            vis.add(w)
                            st.append(w)
                if len(vis) == 36 and len(compute_faces(A3, U3)[1]) == 8:
                    recs3 = enumerate_loopfree_dipole_triples(A3, U3)
                    has_nonnat_det1 = any((not r[2]) and abs(r[3]) == 1 for r in recs3)
                    has_nat_det1 = any(r[2] and abs(r[3]) == 1 for r in recs3)
                    if has_nonnat_det1 and not has_nat_det1 and g3_l31 is None:
                        g3_l31 = (A3, U3)
                    elif has_nonnat_det1 and has_nat_det1 and g3_s3 is None:
                        g3_s3 = (A3, U3)
                    if g3_l31 is not None and g3_s3 is not None:
                        return g3_l31, g3_s3
    raise AssertionError("Failed to construct G_3 and G'_3")


def find_cube_loop_and_multiface_s3_witnesses(
    A_cube: list[int], U2: list[int]
) -> dict[tuple[int, ...], list[int]]:
    """Find explicit 48-tetrahedron S^3 tables on Q_3 with R(T) profiles (2,2,2), (1,2,3), and (1,1,4)."""
    F, faces, face_of = compute_faces(A_cube, U2)
    ai = [0] * 24
    for i, x in enumerate(A_cube):
        ai[x] = i
    u_edges = [(z, U2[z]) for z in range(24) if z < U2[z]]
    targets = {(2, 2, 2), (1, 2, 3), (1, 1, 4)}
    found: dict[tuple[int, ...], list[int]] = {}

    def p3(lst):
        if not lst:
            yield []
            return
        f0 = lst[0]
        for i in range(1, len(lst)):
            for j in range(i + 1, len(lst)):
                rest = [lst[k] for k in range(1, len(lst)) if k != i and k != j]
                for sub in p3(rest):
                    yield [(f0, lst[i], lst[j])] + sub

    path_cands = []
    for e2_idx, (z2, uz2) in enumerate(u_edges):
        for x2, ux2 in ((z2, uz2), (uz2, z2)):
            f_ux2, f_x2 = faces[face_of[ux2]], faces[face_of[x2]]
            for x1 in f_ux2:
                e1_idx = next(i for i, e in enumerate(u_edges) if x1 in e)
                if e1_idx == e2_idx:
                    continue
                for ux3 in f_x2:
                    e3_idx = next(i for i, e in enumerate(u_edges) if ux3 in e)
                    if e3_idx in (e1_idx, e2_idx):
                        continue
                    if face_of[ux2] == face_of[x2]:
                        cyc = f_x2
                        i1, i2, i3, i4 = cyc.index(x1), cyc.index(ux2), cyc.index(x2), cyc.index(ux3)
                        if len({i1, i2, i3, i4}) < 4:
                            continue
                        a, b = min(i1, i2), max(i1, i2)
                        if (a < i3 < b) ^ (a < i4 < b):
                            continue
                    path_cands.append(((x1, ux2), (x2, ux3), {e1_idx, e2_idx, e3_idx}))

    # Put same-face path loop-band candidates first so c_1 = 2 ((1, 1, 4)) is hit immediately!
    same_f = [c for c in path_cands if face_of[c[0][1]] == face_of[c[1][0]]]
    diff_f = [c for c in path_cands if face_of[c[0][1]] != face_of[c[1][0]]]
    rng77 = random.Random(77)
    rng77.shuffle(same_f)
    rng77.shuffle(diff_f)
    path_cands = same_f + diff_f
    for b1, b2, used_e in path_cands:
        rem_e = [i for i in range(12) if i not in used_e]
        for tp in p3(rem_e):
            opts = []
            for ea, eb, ec in tp:
                za = u_edges[ea][0]
                to = []
                for obc in ((eb, ec), (ec, eb)):
                    for sb in (0, 1):
                        zb = u_edges[obc[0]][sb]
                        for sc in (0, 1):
                            zc = u_edges[obc[1]][sc]
                            to.append(((U2[za], zb), (U2[zb], zc), (U2[zc], za)))
                opts.append(to)
            for c1, c2, c3 in itertools.product(*opts):
                T = list(range(24))
                for x, y in (b1, b2) + c1 + c2 + c3:
                    T[x], T[y] = y, x
                if cyc_count([F[T[d]] for d in range(24)]) != 11:
                    continue
                C = [U2[T[d]] for d in range(24)]
                if cyc_count([ai[C[d]] for d in range(24)]) != 11:
                    continue
                f_adj = {i: set() for i in range(6)}
                for d in range(24):
                    if T[d] != d:
                        f_adj[face_of[d]].add(face_of[T[d]])
                f_vis = set()
                csz = []
                for f0 in range(6):
                    if f0 not in f_vis:
                        comp = {f0}
                        st = [f0]
                        while st:
                            cf = st.pop()
                            for nf in f_adj[cf]:
                                if nf not in comp:
                                    comp.add(nf)
                                    st.append(nf)
                        f_vis |= comp
                        csz.append(len(comp))
                prof = tuple(sorted(csz))
                if len(prof) != 3 or prof not in targets or prof in found:
                    continue
                gen = [0] * 24
                for gi, ct in enumerate((c1, c2, c3), start=1):
                    for px, py in ct:
                        gen[px], gen[py] = gi, -gi
                rels = [[gen[d] for d in fc if gen[d] != 0] for fc in faces]
                if check_trivial_group(3, rels):
                    verify_4colour_spherical_links(A_cube, U2, C)
                    found[prof] = T
                    if len(found) == len(targets):
                        return found
    raise AssertionError(f"Found only profiles {sorted(found.keys())}")


def verify_suites_2_3_4() -> None:
    print("[Suites 2-4] Verifying Theorem 2 unnamed decoders and Proposition 1 S^3 hierarchy...")
    (A1, U1), (A_cube, U2), (A3_s4, U3_s4) = build_standard_fixtures()
    (A3_g3, U3_g3), (A3_gp3, U3_gp3) = build_g3_l31_and_s3_charts()
    cube_witnesses = find_cube_loop_and_multiface_s3_witnesses(A_cube, U2)

    motzkin_decoded = 0
    superface_decoded = 0
    branch_hits: set[str] = set()

    # 1. Exhaustive check on K_4 (n=1), Cube Q_3 (n=2), simple n=3 (seed=4), G_3 (L(3,1)), and G'_3 (S^3)
    recs_k4 = enumerate_loopfree_dipole_triples(A1, U1)
    recs_cube = enumerate_loopfree_dipole_triples(A_cube, U2)
    recs_s4 = enumerate_loopfree_dipole_triples(A3_s4, U3_s4)
    recs_g3 = enumerate_loopfree_dipole_triples(A3_g3, U3_g3)
    recs_gp3 = enumerate_loopfree_dipole_triples(A3_gp3, U3_gp3)

    # Confirm Proposition 1(2): all 168 tables in D(Q_3) are native with |det B_bar| in {0, 4, 8}
    assert len(recs_cube) == 168
    assert all(r[2] for r in recs_cube)
    assert {abs(r[3]) for r in recs_cube} == {0, 4, 8}

    for A, U, recs in (
        (A1, U1, recs_k4),
        (A_cube, U2, recs_cube),
        (A3_s4, U3_s4, recs_s4),
        (A3_g3, U3_g3, recs_g3),
        (A3_gp3, U3_gp3, recs_gp3),
    ):
        for T, _, _, dv, _, _ in recs:
            # Suite 2: Theorem 2(1) spanning-forest + Motzkin decoder works EVEN when dv == 0!
            m_code = encode_planar_ribbon_motzkin(A, U, T, branch_hits)
            assert decode_planar_ribbon_motzkin(A, U, m_code) == T
            motzkin_decoded += 1

            # Suite 3: Theorem 2(2)-(3) super-face dipole closure decoder on all full-rank tables
            if dv != 0:
                mod2 = dv % 2 != 0
                sf_code, c_1, s_dip, _ = encode_superface_dipole_closure(A, U, T, mod2=mod2, branch_hits=branch_hits)
                assert c_1 == 0
                assert decode_superface_dipole_closure(A, U, sf_code) == T
                superface_decoded += 1
                if mod2:
                    assert s_dip <= ((len(A) // 12) + 1) // 2

    # 2. Verify Q_3 loop-dipole (2,2,2) and multi-face (1,2,3), (1,1,4) 48-tetrahedron S^3 witnesses
    F_cube, _, _ = compute_faces(A_cube, U2)
    ai_cube = [0] * 24
    for i, x in enumerate(A_cube):
        ai_cube[x] = i
    for prof, T_w in sorted(cube_witnesses.items()):
        C_w = [U2[T_w[x]] for x in range(24)]
        vis_k = {0}
        st_k = [0]
        while st_k:
            u = st_k.pop()
            for w in (ai_cube[u], C_w[u]):
                if w not in vis_k:
                    vis_k.add(w)
                    st_k.append(w)
        assert len(vis_k) == 24
        assert cyc_count([ai_cube[C_w[x]] for x in range(24)]) == 11
        assert cyc_count([F_cube[T_w[x]] for x in range(24)]) == 11
        verify_4colour_spherical_links(A_cube, U2, C_w)

        mc = encode_planar_ribbon_motzkin(A_cube, U2, T_w, branch_hits)
        assert decode_planar_ribbon_motzkin(A_cube, U2, mc) == T_w
        motzkin_decoded += 1

        for m2_flag in (True, False):
            sfc, c1_w, _, _ = encode_superface_dipole_closure(
                A_cube, U2, T_w, mod2=m2_flag, branch_hits=branch_hits
            )
            assert c1_w == prof.count(1)
            assert decode_superface_dipole_closure(A_cube, U2, sfc) == T_w
            superface_decoded += 1

    # 3a. Verify Proposition 1(1) on G_3 (L(3,1) 1-vertex link dual, D_{nat, S^3}(G_3) = empty):
    F3, faces3, _ = compute_faces(A3_g3, U3_g3)
    assert [len(fc) for fc in faces3] == [7, 9, 7, 9, 1, 1, 1, 1]
    assert sum(1 for r in recs_g3 if r[2] and r[3] != 0) == 27
    assert {r[3] for r in recs_g3 if r[2] and r[3] != 0} == {-3}
    ai3 = [0] * 36
    for i, x in enumerate(A3_g3):
        ai3[x] = i

    nonnat_s3_hits = 0
    for T, M, is_nat, dv, _, T0 in recs_g3:
        if not is_nat and abs(dv) == 1:
            C = [U3_g3[T[x]] for x in range(36)]
            vis_k = {0}
            st_k = [0]
            while st_k:
                u = st_k.pop()
                for w in (ai3[u], C[u]):
                    if w not in vis_k:
                        vis_k.add(w)
                        st_k.append(w)
            assert len(vis_k) == 36
            assert cyc_count(A3_g3) == 12 and cyc_count(C) == 10
            assert cyc_count([ai3[C[x]] for x in range(36)]) == 16
            assert cyc_count([F3[T[x]] for x in range(36)]) == 16

            comps = ut_components(U3_g3, T)
            closed = [c for c in comps if all(T[u] != u for u in c)]
            gen = [0] * 36
            for gi, pt in enumerate(closed, start=1):
                x0 = min(pt)
                for d in (x0, C[x0], C[C[x0]]):
                    gen[d], gen[T[d]] = gi, -gi
            rels = [[gen[d] for d in fc if gen[d] != 0] for fc in faces3]
            assert rels == [
                [2, -3, -1, 3, -4],
                [1, 3, -2, 4, -3],
                [-3, 2, -4, -2, -1],
                [2, 4, -2, 3, 1],
                [-1],
                [1],
                [-4],
                [4],
            ]
            assert check_trivial_group(4, rels)
            verify_4colour_spherical_links(A3_g3, U3_g3, C)
            assert M == [(0, 1), (2, 3), (4, 5), (6, 7)] and dv == -1
            assert not all(F3[T0[F3[T0[x]]]] == x for x in range(36))
            C0 = [U3_g3[T0[x]] for x in range(36)]
            assert cyc_count([ai3[C0[x]] for x in range(36)]) == 14 != 18
            nonnat_s3_hits += 1
    assert nonnat_s3_hits == 1

    # 3b. Verify Proposition 1(1) companion S^3 chart G'_3 (|D_{nat, S^3}(G'_3)| = 27 < 28 = |X(G'_3) & D(G'_3)|):
    F3p, faces3p, _ = compute_faces(A3_gp3, U3_gp3)
    assert sorted(len(fc) for fc in faces3p) == [1, 1, 1, 1, 1, 1, 15, 15]
    ai3p = [0] * 36
    for i, x in enumerate(A3_gp3):
        ai3p[x] = i
    nat_s3_gp3 = 0
    nonnat_s3_gp3 = 0
    for T, _, is_nat, dv, _, T0 in recs_gp3:
        if abs(dv) == 1:
            Cp = [U3_gp3[T[x]] for x in range(36)]
            comps_p = ut_components(U3_gp3, T)
            closed_p = [c for c in comps_p if all(T[u] != u for u in c)]
            gen_p = [0] * 36
            for gi, pt in enumerate(closed_p, start=1):
                x0 = min(pt)
                for d in (x0, Cp[x0], Cp[Cp[x0]]):
                    gen_p[d], gen_p[T[d]] = gi, -gi
            rels_p = [[gen_p[d] for d in fc if gen_p[d] != 0] for fc in faces3p]
            assert check_trivial_group(4, rels_p)
            verify_4colour_spherical_links(A3_gp3, U3_gp3, Cp)
            assert cyc_count([ai3p[Cp[x]] for x in range(36)]) == 16
            if is_nat:
                nat_s3_gp3 += 1
            else:
                assert dv == -1
                assert not all(F3p[T0[F3p[T0[x]]]] == x for x in range(36))
                C0p = [U3_gp3[T0[x]] for x in range(36)]
                assert cyc_count([ai3p[C0p[x]] for x in range(36)]) == 14 != 18
                nonnat_s3_gp3 += 1
    assert nat_s3_gp3 == 27 and nonnat_s3_gp3 == 1

    req_t2 = {
        "lemma1_saturated_fhat_cycle",
        "c1_eq_0",
        "c1_eq_1",
        "c1_eq_2",
        "has_loop_band",
        "rdip_eq_0",
        "rdip_eq_1",
        "rdip_eq_2",
        "rdip_eq_3",
    }
    assert req_t2 <= branch_hits, f"Missing Suite 2-3 branches: {sorted(req_t2 - branch_hits)}"
    print(
        f"  Suite 2 passed ({motzkin_decoded} unnamed spanning-forest + Motzkin round-trip decodings, "
        f"including saturated F_hat cycles)."
    )
    print(
        f"  Suite 3 passed ({superface_decoded} unnamed super-face dipole closure round-trip decodings "
        f"across c_1 in {{0, 1, 2}}, loop bands, r_dip in {{0..3}}, F_2 sharp 1/2, and Q)."
    )
    print(
        "  Suite 4 passed (strict 4-tier S^3 hierarchy verified: n=3 non-native loop-free dipole 72-tet S^3 "
        "on both L(3,1) and 1-vertex S^3 link charts, and n=2 Q_3 (2,2,2)-loop, (1,2,3), (1,1,4) 48-tet S^3)."
    )


def main() -> None:
    t0 = time.time()
    verify_suite_1_theorem_1()
    verify_suites_2_3_4()
    dt = time.time() - t0
    print(f"\nALL CHECKS PASSED ({dt:.2f}s)")


if __name__ == "__main__":
    main()
