# Integral skew corrections: exact reductions and the remaining half

The target is an integral matrix T with T-T^t=K for the signed chord
intersection matrix in
[the doubled-leaf source](linear-first-disk-system-for-doubled-leaf-matchings.md),
with a short addition/subtraction circuit. The linear prefix circuit for K
does not by itself give such a circuit for T. A subsequent
[batching argument](batched-integral-corrections-for-chord-intersections.md)
constructs an integral correction in O(g log g / log log g) operations
for every chord diagram and in O(g) for a superexponential family.

## General chords reduce to the all-open-then-all-close case

Name the g chords in increasing order of their first endpoints p_i; let q_i
be their last endpoints. Put U_ij=1 if i<j, and V_ij=1 if q_i<q_j. Define
X_ij=1 if p_i<q_j. Then the signed crossing matrix is exactly

    K = V-U^t + X^t-X.                                    (1)

For example when p_i<p_j<q_i<q_j the right side is +1, while nested
and separated pairs give zero. The diagonal also vanishes. Algebraically
this follows by expanding the signed endpoint formula B U_endpoints B^t+I
and using 1_(q_i<p_j)=1-1_(p_j<q_i).

The operators X and X^t have O(g) integral circuits: every column of X
is a prefix in first-endpoint order, so a difference array and one prefix
scan suffice, and the transpose is another prefix scan.

Thus if T_perm-T_perm^t=V-U^t, then

    T = T_perm-X

solves the general chord problem at only O(g) extra cost. The permutation
problem already occurs literally when all first endpoints precede all
second endpoints. Its obvious triangular correction is the two-dimensional
dominance matrix

    (T_perm)_ij=1_(i<j and q_i<q_j).

Formula (1) removes the interval-containment bookkeeping but does not solve
that dominance problem.

## An involutive closing order reduces the dimension by half

Let g=2h and let P be a fixed-point-free permutation involution matrix.
For closing order P the permutation skew form is

    K_perm=P U P-U^t.

Orient each pair of P and put its difference row in the h-by-g matrix B.
Then B^t B=I-P. Put

    K_small=B U B^t+I_h,

the ordinary signed chord matrix of these h pairs in the original order.
If C-C^t=K_small, there is the explicit INTEGRAL correction

    T_perm=P U+B^t C B.                                   (2)

To check it, write S=P-I=-B^t B. Since U+U^t=J-I and SJ=JS=0,

    P U P-U = S U-U^t S + (S U S-S),
    S U S-S = B^t K_small B.

Adding U-U^t gives exactly the skew part of (2). Applying P,U,B and B^t
costs O(g) additions or wire changes, so this is a genuine half-size
reduction with no division by two. This closing-order class has
(g-1)!! members, hence factorial entropy. However K_small is an arbitrary
chord problem of size h; the reduction alone does not prove a faster
asymptotic bound. Repeatedly restricting the smaller problem to an easy
class must be paid for in the source count.

## A different algebraic form that would be immediately cheap

For an arbitrary permutation P,

    T_fast=P U,       K_fast=P U-U^t P^t

has an O(g) integral correction by definition. The second skew form has
P on only one side of U. It is DIFFERENT from the conjugated form
P U P^t-U^t in (1). If an independent two-disk or packet construction
realizes K_fast with a recoverable factorial source, this supplies its
homological correction immediately. No such geometric identification
for the ordinary one-disk chord family is asserted here.

These are genuinely g! DIFFERENT skew matrices, not just g! descriptions
of a smaller family. Write (P U)_ij=1_(sigma(i)<j). The ith row sum is

    sum_j (K_fast)_ij = (g-sigma(i))-(i-1),

because sigma permutes all values and the transposed term contributes
exactly i-1 ones. Hence sigma(i)=g+1-i-row_sum_i(K_fast). The skew form
alone recovers the entire permutation. This is an explicit factorial
family of fast integral corrections, with the source-realization issue
kept separate.

## Why a quoted counting speedup does not yet fill the gap

I checked the original
[JaJa--Mortensen--Shi dominance paper](https://users.umiacs.umd.edu/~josephj/dominance-2004.pdf).
Its Lemma 4 encodes a small coordinate block in one RAM word and answers
the residual query by a global table of numerical counts. That operation
does not evaluate a sum of arbitrary formal input weights. It therefore
does not give the integral addition circuit required here.

The relevant distinction is explicit in
[Patrascu's group-model definition](https://people.csail.mit.edu/mip/papers/sum2D/sum2D.pdf):
weights are arbitrary group elements, and only additions and subtractions
of them are permitted; computations on the fixed coordinates are free.
The existence of a faster word-RAM counting algorithm must not be counted
as a faster formal-weight circuit without an additional construction.

Finally, at the matrix level T exists exactly when one supplies a symmetric
integral lift S congruent to K modulo two: then T=(S+K)/2, while any T gives
S=T+T^t. This isolates the parity data missing from the fast full-K circuit.
Even when the final matrix has integer entries, an exact division by two
inside an arithmetic circuit is not automatically an integral elementary
handle slide. No geometric move or circuit-size saving is inferred from
that identity alone.
