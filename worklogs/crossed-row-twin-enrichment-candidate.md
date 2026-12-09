# Crossed-row twin insertions: a different genus test

This is a candidate outside the fixed-row twin selector closed in
[the opposite-signed twin note](opposite-signed-twin-insertions-on-a-one-face-seed.md).
Its formal group presentation is trivial for a factorial family of
inputs. The required surface genus has not been established for a
large subfamily, so no sphere-count conclusion follows.

Use the alternating-path one-face sphere seed with M=I+A, where all
off-diagonal entries of A have odd row and even column. Double every
alpha and beta curve. Denote the alpha lanes X_i,Y_i. On beta_j
choose the selected segment immediately after its diagonal pair,
so the old word on either parallel beta lane is

    W_j = P_j X_j Y_j.

Here P_j is empty for odd j. For even j it uses only the odd-indexed
row pairs, with the order and signs inherited from the seed. Choose
consistent lane orientations so the displayed diagonal pair is
positive. Let pi be any permutation preserving parity. Insert a
positive crossing of X_i with the first beta lane pi(i), and a
negative crossing of Y_i with the second beta lane i. Every lane
receives one new crossing, for 2h additional crossings in total.

The resulting formal relations are

    P_j X_j Y_j X_{pi^{-1}(j)} = 1,
    P_j X_j Y_j Y_j^{-1} = 1.

For odd j the second relation kills X_j. Parity preservation then
makes the first kill Y_j. After all odd letters vanish, every P_j
for even j vanishes. The even second relations kill X_j, and the
remaining first relations kill Y_j. Thus the square presentation is
trivial for every parity-preserving pi. There are

    floor(h/2)! ceil(h/2)! = exp(h log h - O(h))

such permutations. Its abelianized matrix is unimodular. If the
enlarged capped ribbon surface has genus exactly 2h, the same
complete-system and group argument as in the twin note proves that
the resulting Heegaard manifold is S^3. The original seed has O(h)
crossings, and the marked filling/readout would then cost O(h).
The permutation is read from the new X-to-first-beta crossings using
the old marked base path. None of this proves the required genus.

## An explicit exterior permutation

Keep the twin note's side naming: a_i,b_i are the two outside alpha
flags and A_i,B_i their private counterparts; c_i,d_i,C_i,D_i are
the beta flags. Let p be the one outside face order of the seed, and
let r=product_i (A_i B_i)(C_i D_i), fixing the outside flags.
For one consistent choice of signs and lane positions the crossing
permutations are

    k_i^+ = (a_i c_{pi(i)} A_i C_{pi(i)}),
    k_i^- = (b_i D_i B_i d_i).

All these crossing permutations have disjoint supports. Apply them
and then r. On private flags the closed orbits follow

    A_i -> D_{pi(i)} -> A_{pi(i)}.

Hence there are exactly c(pi) closed private face cycles. The first
return t to the exterior flags is

    a_i -> c_{pi(i)},
    c_j -> d_{pi^{-1}(j)},
    d_i -> b_i,
    b_i -> a_{pi^{-1}(i)}.

Each pi-cycle of length ell gives one t-cycle of length 4ell. For
pi=id this is the former four-cycle (a_i c_i d_i b_i). The changed
region had 1+2h faces before insertion and has
c(pi)+cycles(p t) afterward. There are 2h new crossings, so the
target genus 2h is equivalent to

    c(pi) + cycles(p t) = 2h+1.

Unlike the fixed-row selector, its auxiliary white vertices now
follow permutation cycles. The earlier fixed-bouquet proof cannot
be applied without deriving a new decomposition. This is an exact
place to test the factorial input family, not a claim that the test
is often passed.

Root derived the parity presentation and exterior first-return
calculation. The diagram agent independently checked the group
argument; its geometric rotation conventions and the large-family
genus analysis remain under investigation. Algebraic adjacent inverse
letters are not assumed to bound a geometric bigon.
