# Two factorial costs in the universal square of the flag mother

Take $\Gamma=A_4*_{C_3}S_3$ and the
[universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md).
On $n$ names use rightmost-first products and write $c$ for
cycle count, $o$ for joint orbit count. Require
$$
  D^2=YDZ,\qquad o(Y,Z)=1,\qquad cY+cZ+c(Y^{-1}Z)=n+2.
$$
For the count we require only nonsingularity of the exponent
matrix of $\langle x_i\mid x_i x_{Di}=x_{Zi}\rangle$ over one
field. A trivial group gives nonsingularity over every field.

## The estimate

Put
$$
  s=ZD,\qquad d=c(Y^{-1}Z),\qquad u=cD,\qquad e=cs,\qquad
  q=o(D^3,s^2).
$$
Then
$$
        R=u+e-1-q\ge0,\qquad
        K=\min\{d-u,\ n-d-R\}\ge0 .                              \tag{1}
$$
At prescribed $n,K$, the number of simultaneous conjugacy
classes **including the coefficients** is at most
$$
                             C^n K! .                            \tag{2}
$$
With coefficients fixed and names retained, one image identifies
a simultaneous relabelling by transitivity. This extra factor $n$
fits in the exponential.

The first cost $d-u$ is the cycle difference in the
[two incidence matrices](two-incidence-matrices-for-the-unrestricted-twisted-square.md).
The second uses a different Schreier action and is at most
$cY+cZ-2$. It subtracts the entire quantity $R$ from that
budget. More precisely, let $u_*$ count cycles of $D$ whose
length is prime to three and $e_o$ count odd cycles of $s$.
With a trivial group we also have
$$
                  R\ge\max\{0,u_*-1,e_o-1\}.                  \tag{3}
$$

## A rank inequality on the common power orbits

Write $(P_g x)_i=x_{gi}$. Reindexing the exponent rows at
$Di$ and changing sign gives
$$
              M=I+P_s-(I+P_D+P_{D^2}).
$$
Use the $q$-dimensional space of **row** vectors constant on
the joint orbits of $D^3,s^2$. Multiplication on the right by
$I+P_s$ sends this space to functions constant on the $s$
cycles. Multiplication by $I+P_D+P_{D^2}$ sends it to functions
constant on the $D$ cycles. Those two image spaces are contained
in spaces of dimensions $e,u$ intersecting in the constants,
since $\langle D,s\rangle$ contains both coefficients. Thus
injectivity implies $q\le u+e-1$. Furthermore in characteristic
two the first sum vanishes on the odd cycles of $s$, giving
$q\le u+e-e_o$. In characteristic three the second sum vanishes
on the $u_*$ cycles, giving $q\le u+e-u_*$. This proves (3).

This test also forces a forest among the cycles common to
$D^3$ and $s^2$. Put a vertex for each $D$ cycle and each
$s$ cycle, and for each cycle identical in the two powers
draw an edge joining its two containing cycles. The indicator
of that common cycle maps under $M$ to the difference of
the two cycle indicators, with coefficients
$2/\gcd(2,l_s)$ and $3/\gcd(3,l_D)$ respectively, for the
two containing lengths $l_s,l_D$. At any one vertex its
coefficient is the same on all incident edges. Alternating
signs on a circuit of this bipartite graph therefore give a
left kernel vector. This also excludes parallel edges.

## Counting with both power pairs

Apply the [two-power counting lemma](two-orbit-counts-for-the-unrestricted-twisted-cube.md#counting-a-pair-of-permutations-and-their-roots)
to $U,V$ and $A=U^\alpha,B=V^\beta$. For a transitive root
pair the exponent of $n$ after the exponential factor is
$$
             n+o(A,B)+1-c(BA^{-1})-cU-cV.                       \tag{4}
$$
It counts the remaining pairs after two list contractions plus
the power-cycle arrows outside an orbit tree.

* Take $(U,V)=(D,Z)$ with $(\alpha,\beta)=(1,1)$.
  Since $Y=D^2 Z^{-1}D^{-1}$ is conjugate to $DZ^{-1}$,
  we have $c(BA^{-1})=cY$. Formula (4) gives $d-u$.
* Take $(U,V)=(D,s)$ with $(\alpha,\beta)=(3,2)$. Now
  $s^2 D^{-3}=ZY^{-1}$ and $c(BA^{-1})=d$. Formula (4)
  gives $n+q+1-d-u-e=n-d-R$.

Either pair determines the full triple. For prescribed $K$
partition the count according to the smaller cost. Applying
$n^K\le\exp(n)K!$ then gives (2).

## Polynomial bounds near equal coefficients

Assume nonsingularity over both binary and ternary fields.
Put $\ell=n-d$, the transposition distance from $Y$ to $Z$,
and write
$$
 A=D^3,\quad B=s^2,\quad \lambda=cA-q,\quad \mu=cB-q,\qquad
 t=u-u_*,\quad v=e-e_o .
$$
The permutation inequality for $A,B$ gives
$\lambda+\mu\le\ell$. Moreover $cA=u+2t$ and $cB=e+v$.
Substituting these into the characteristic two and three bounds
in (3) gives respectively
$$
                   2t\le v+\lambda,\qquad v\le t+\mu .
$$
Consequently $t\le\lambda+\mu$, $v\le\lambda+2\mu$.
Joining power cycles by the two roots gives a connected graph
on the $q$ orbits. It uses $2t+v$ arrows after cutting each
bundle into a path, so
$$
                     q\le 1+2t+v\le 1+4\ell .
$$

For $\ell>0$ the count is at most $(2n)^{O(\ell)}$. Up to
relabelling, give $A$ by its at most $1+5\ell$ cycle lengths,
then $BA^{-1}$ by $\ell$ transpositions. To recover the roots
give one image per power cycle of $A$ and $B$ since each root
commutes with its power. Both counts of cycles are at most
$1+5\ell$. This uses $O(\ell)$ names and lengths. At fixed
coefficients give one more image for the relabelling.

For $\ell=0$ the inequalities force $t=v=0$ and $A=B$ full.
Both roots commute with this full cycle and hence are powers of
it. Thus $D,Z$ commute and $D=Z^2$ by the square equation.
In fact $Z$ must be full and $A=Z^6$ full, so $\gcd(n,6)=1$.
This gives uniqueness of the numerical candidate. This
common-power argument uses the same square and cube as the
[sparse return calculation](common-power-cycles-at-a-sparse-square-cube-defect.md)
in the periodic action. Here the rank constraints on **both**
power decompositions work directly with the universal square.

## Consequence for the two possible growth rates

In any class with $K\log(2n)=O(n)$ the contribution is
exponential. This allows the cheaper choice to vary with the
unknown action, even at a single fixed pair of prefixes.
In the [universal matching version](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
$Y$ is involutive and $Z$ has cycles of length two or three.
Thus $d\le n/6+2$, and the prescribed lengths of $D$ give
$u\ge n/21$. The first cost alone is at most $5n/42+2$.

If the normalized logarithm of the sphere count is unbounded,
the universal comparison therefore requires a subsequence of
fixed coefficient problems with superexponentially many passing
solutions **at one set of values** $d,u,e,q$ per size, with
both
$$
       \frac{(d-u)\log n}{n}\longrightarrow\infty,\qquad
       \frac{(n-d-R)\log n}{n}\longrightarrow\infty .
$$
Indeed selecting the largest parameter class loses at most a
polynomial, and the comparison changes the size by bounded
factors and the counts by at most exponential losses. The
inequalities leave room for both costs to be proportional to $n$.

[Checks of the power costs, both characteristics and the forest](verify_universal_square_power_costs.py)
