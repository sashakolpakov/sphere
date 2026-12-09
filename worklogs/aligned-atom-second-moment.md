# A quadratic atom potential with an endpoint reserve

This proves a counting-side estimate for the aligned atom refinement of the
[cap construction](increasing-packets-with-linear-funnel.md). It does not
identify atom mass with material lookup degree or with tetrahedron cost.

Start with increasing leaves of K singleton atoms. At a height-j merge each
child run has A=K-j+1 atoms. Pair the corresponding left and right runs and
choose an integer a uniformly in

    ceil(A/3) <= a <= floor(2A/3).

Cut the left run after atom a and the right run after atom A-a. Form the two
parent runs by the usual left-packet, cap, right-packet rule. In each parent
run fuse the last left atom, its new cap and the first right atom into one
atom. Both parent runs have A-1 atoms. For K=20h and 1<=j<=h all four pieces
have at least two atoms before the fusion. No cut goes through an old atom.

Use the number of original entries in an atom as its mass. At any complete
construction level let S be the sum of squared masses of all atoms. Let P
be the sum of the squared masses of the first and last atoms of all runs.
These are distinct atoms under the size assumption. Set Phi=S+3P.

For one pair of runs, use L_i and R_i for the masses of their atoms. The
two fusions consume the random interior atoms

    X = (L_a, R_(A-a+1))

and the two fixed endpoint atoms

    Y = (L_A, R_1).

The new first/last atoms are the retained endpoints L_1 and R_A, and the
two random atoms

    Z = (L_(a+1), R_(A-a)).

For positive integer masses x,y,

    (x+y+1)^2 - x^2 - y^2
      = 2xy+2x+2y+1 <= 3x^2+3y^2+1.

Consequently the exact endpoint identity and a bound on the total change are

    P' = P - sum(Y_i^2) + sum(Z_i^2),
    S' <= S + 3 sum(X_i^2) + 3 sum(Y_i^2) + 2.

The endpoint reserve cancels the possibly large deterministic endpoint cost:

    Phi' <= Phi + 3 sum(X_i^2) + 3 sum(Z_i^2) + 2.

Let m be the number of allowed central cuts. For a fixed child configuration
each atom can be selected at most once among the possible values of a in
each of X and Z. No independence between X and Z is needed. Summing over all
run pairs at this construction level gives

    E[Phi_next | current child words]
        <= Phi + (6/m) S + number_of_new_caps
        <= (1+6/m) Phi + number_of_new_caps.

Since A>=20, m>=A/4. At every level there are exactly 2^h runs in total
across the partial construction forest and exactly 2^h new caps. Initially
S=K*2^h and P=2*2^h. Iterating the conditional bound gives

    E Phi_final
       <= exp(24h/(K-h+1)) * (K+h+6)*2^h.

For K=20h this is O(n), where n=2^h(K+h). In particular

    E sum_final_atoms |atom|^2 = O(n).

At least half the construction choices have squared-mass sum at most twice
this upper bound. The number m_j of options at level j depends only on j,
not on any previous choices. Thus independent uniform choices give the
uniform distribution on construction codes. The ordinary permutation
decoder recovers those codes, so restricting to this half loses only a
constant factor in the exp(Omega(n log h)) count.

Equivalently, on that subfamily the sum over all entries x of the size of
x's final atom is O(n). A bound of material cost by this quantity would be
useful, but is a separate unproved geometric/combinatorial statement. The
endpoint reserve is essential to the proof above: fixed run endpoints are
fused with probability one, so an argument assigning probability O(1/K) to
every fusion would be incorrect.

## A direct continuous comparison

There is a continuous majorant for this particular recurrence, without
importing a width potential from an interval-pairing algorithm. Let

    F'(t) = 24 F(t)/(K-t) + 2^h,
    F(0) = (K+6)*2^h.

On the interval [j-1,j] its coefficient is at least 24/(K-j+1), so
variation of constants gives

    F(j) >= (1+24/(K-j+1)) F(j-1) + 2^h.

It therefore dominates the conditional-expectation recurrence at every
integer level. Its explicit solution is

    F(t) = (K/(K-t))^24 *
           [F(0) + 2^h integral_0^t ((K-u)/K)^24 du].

Since h=K/20, the amplification through the entire construction is at most
(20/19)^24, an absolute constant. This is a comparison equation for the
proved random atom process. It neither asserts convergence to a continuum
model nor prices a singularity of the three-dimensional filling. That
price still requires a bound relating actual transfer cells to the atom
potential or a separate relative-ball replacement.
