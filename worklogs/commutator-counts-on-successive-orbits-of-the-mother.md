# Counting by commutators on successive orbits

Use rightmost-first permutations and $[x,y]=x^{-1}y^{-1}xy$.
For **any** nonempty set $\mathcal X\subset S_n$ put
$$
 K=\max_{x\in\mathcal X}|\{[x,y]:y\in\mathcal X\}|.
$$
There is an absolute constant $c$ such that
$$
            |\mathcal X|\le 2^{cn} K^{2\log^* n}.              \tag{1}
$$
Here $\log^* n$ counts base-two logarithms down to at most one.
The set need not be a group. The bound includes sets whose
commutators have full support.

In the [universal involution chart](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
of the flag mother take a family $\mathcal B$ at fixed $Y,Z$ with
$BYB=ZBZ^{-1}$. Use $\mathcal X=Y\mathcal B$. For $x=YB,y=YC$,
$$
 [x,y]=(BYC)^2=R^{-1}ZRZ^{-1}R^{-1},\qquad R=CB.               \tag{2}
$$
The last equality is the [coupled square identity](two-coupled-squares-for-products-in-the-involution-chart.md).
Thus $K$ counts squares of mixed products with a fixed first
matching, maximized over that matching. Their cycles can be
arbitrary. As soon as $\log K=O(n/(1+\log^*n))$, the count
is exponential. At $\log K=O(n)$ the bound is
$2^{O(n(1+\log^* n))}$. A stronger test retaining the separate
costs on smaller permutation sets is given below.

For the lower bound, every distinct value in one such row with
**both roots passing** supplies at least one distinct passing
root for that first matching. The universal transfer loses a
factor of at most $48n$ at $6n$ tetrahedra. An actual large row
is needed for this conclusion.

## One step

Maintain a nonempty subfamily $\mathcal A\subseteq\mathcal X$.
Use $p$ disjoint nonempty parts of the original set of names.
For $y,y'\in\mathcal A$, the change $y'y^{-1}$ fixes all points
outside the parts and permutes the parts preserving internal
coordinates. That is, number each part of size $d$ by
$1,\ldots,d$ and require a change to take number $i$ to number
$i$ in the image part. Start with all singleton parts.

For any integer $L\ge2$ one may retain a subfamily at a factor
of loss at most
$$
              L^{2p}2^{2p}K^2                                  \tag{3}
$$
with the invariant on at most $p/(L+1)$ new parts.
Choose $a\in\mathcal A$ and act on the $p$ parts by $ya^{-1}$.
This representation of the list is injective by the invariant.
Use the [short cycle rank estimate](long-alternating-cycles-for-extensions-of-the-cubic-mother.md#a-rank-estimate-for-cycle-lengths)
to choose $b\in\mathcal A$ and at least $|\mathcal A|/L^{2p}$
values of $y$ for which $yb^{-1}$ has no cycles of lengths
$2,\ldots,L$ on the parts. The two relative orders $u^{-1}v$
and $vu^{-1}$ are conjugate.

For completeness take the $L$ roots of
$\sum_{j=0}^L(-1)^j t^{L-j}/j!$ and set $D$ diagonal with those
entries. Their power sums are $1,0,\ldots,0$ through degree $L$
by the logarithmic derivative. The trace of $D^{\otimes p}$
times the permutation of tensor factors by $u^{-1}v$ is the
product of these power sums over cycles. The matrix on $u,v$
has rank at most $L^{2p}$ by separating the two operators.
Its diagonal is one. A row basis therefore covers all columns
by its supports, proving the estimate.

Restrict to a common support on the parts at a loss of at most
$2^p$. Every change between survivors now fixes the complementary
parts pointwise. Choose any survivor $d$ and put $h=db^{-1}$.
Its cycles on the common support all have length greater than
$L$. If the support is empty the surviving family is a singleton.

For nonempty support keep a largest class with fixed values of
$$
                         [b,y],\quad [d,y].
$$
There are at most $K^2$ classes. These readings determine
$y^{-1}h y$, since $y^{-1}b y=b[b,y]$ and likewise for $d$.
Thus every new change $y'y^{-1}$ centralizes $h$. Only the
readout $y^{-1}h y$ itself has to be fixed.

On the parts, each new change carries each cycle of $h$ onto
another of the same length, respecting order up to a rotation.
For each cycle choose an origin once. Fix one remaining $y_0$.
Keep a largest subclass with the rotations of $yy_0^{-1}$ fixed
on each source cycle. This costs at most the product of the
cycle lengths, at most $2^p$. Changes between these survivors
preserve the cyclic coordinates since the two rotations from
each source coincide. Take the union of the old parts around
each cycle as a new part, with coordinates given by cyclic
position followed by the old coordinate. The old parts on
each cycle have equal sizes by the invariant applied to $h$.
This proves (3) with no charge for prescribing an arbitrary
partition of the names.

## Cost of the iteration

Stop with $p\le n/\log_2(2n)$, when $p!$ costs at most $n$
bits. Otherwise take
$$
                L=2^{\lceil 2\sqrt{n/p}\rceil}.
$$
The logarithms of the first two factors of (3) cost
$O(\sqrt{np})$ per step, hence $O(n)$ in total by geometric
decrease. Writing $u=\sqrt{n/p}$ we have $u'\ge u 2^u$ at
a nonterminal step with nonempty support. Starting at one,
this reaches $\sqrt{\log_2(2n)}$ in at most $\log^* n$ steps
for $n\ge2$, since the target is at most $n$. This gives
(1) with exponent $2\log^* n$. At $n=1$ the claim is immediate.

In particular it suffices to charge, along the actual sequence
of restrictions, the sum of
$$
      \log_2 |\{y^{-1}h y : y\text{ still present}\}|.           \tag{4}
$$
Use the largest class of this readout at each step. If the sum
is linear, the original count is exponential. Conversely the
sum is at least $\log_2|\mathcal X|-O(n)$ on every sequence
with the stated retention factors. The choices of $b,d$ can
depend on all previous restrictions.

## Commutators supported on few names

There is an independent estimate using the order-six condition.
Suppose $Z^6=1$ and no more than $s$ names are moved by any
value in (2). Then
$$
             \log_2|\mathcal B|
                  \le 6n+ \tfrac12\min(n,63s)\log_2 n.   \tag{5}
$$
This does not require transitivity. More generally the same
estimate holds if only the pairs for which the order of $CB$
is coprime to $21$ obey the support bound.

Indeed for $p=3,7$ use the matrix
$\det(I-\zeta_p P_C P_B)$ on pairs $B,C$ with $\zeta_p$
a primitive $p$-th root of unity. It has rank at most
$\binom{2n}n\le4^n$ by expanding in minors, since the terms
of size $j$ in the determinant use the trace on the $j$th
exterior power, with at most $\binom nj^2$ coordinates.
The product of the two entries has rank at most $16^n$
by tensoring the separated expressions. Its diagonal is
nonzero and it vanishes precisely when some cycle of $CB$
has length divisible by $3$ or $7$. Choose a row with at least
$|\mathcal B|/16^n$ nonzero entries.

For that reference $B$, $ZRZ^{-1}=R(BYC)^2R$ and the Hamming
triangle inequality give
$$
                 |\operatorname{supp}R^{63}|\le 63s
$$
by six successive squarings as in the coupled square proof.
Every surviving $R$ has order coprime to $63$, so this bounds
its entire support. Each $C$ therefore differs from $B$ on at
most $m=\min(n,63s)$ names. Mark the set of differences.
It is invariant under both involutions, since the common arrows
and their reverses agree. On the marked set give the smaller
end of each transposition as a subset and its destination as
a name. This uses at most $n+m+(m/2)\log_2 n$ more bits, proving
(5). In particular, for $s=0$ the sharper $16^n$ bound follows
without any marks.

[Finite checks of the two commutator identities, cycle filter,
centralizer restriction and successive part coordinates](verify_commutator_orbit_bound.py).
