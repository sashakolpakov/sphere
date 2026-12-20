# A partial permutation in the braid word mother

This gives a family where the full group calculation uses only
directed paths. The count of passing classes in the family is at
most exponential. The argument uses a transitive identity product
on one sixth of the sites, with a fixed number of factors.

## The action and the stabilizer

In the [free mother on two generators](matching-cycles-of-the-braid-word-in-the-free-mother.md)
take $W=UVU(VUV)^{-1}$. Use $6m$ sites
$A_i,B_i,C_i,D_i,E_i,F_i$ indexed by $1\le i\le m$.
Fix arbitrary permutations $P,S$ on the indices, and $G$ on
the $2m$ sites of types $C,F$. Put
$$
 \begin{aligned}
 U:\quad&A_i\to B_i\to C_i\to A_{S i},\qquad
          D_i\to E_i\to F_i\to D_{P i},\\
 V={}&G\prod_i(E_i\,A_{S i}).
 \end{aligned}
$$
Assume joint transitivity. With $c$ counting cycles, the tests are
$$
 c(U)+c(V)+c(W)=6m+2,\qquad
          i\mapsto j\text{ if }G F_i=C_j
          \text{ has no directed cycles}.                      \tag{1}
$$
Precisely these actions have an admissible first table and a
trivial filled stabilizer as in the paired-table test.

Indeed with $K=VU$ the equations $x_i x_{K i}=x_{U i}$ at
$A,D,C,F$ respectively give
$$
  x_{A_i}=1,\qquad x_{D_i}=x_{E_i},\qquad
  x_{C_i}=x_{E_i}^{-1},\qquad x_{F_i}=1.
$$
The $B$ rows solve for $x_{B_i}$. Each $E$ row either identifies
$x_{E_i}$ with $x_{E_j}$ along the indicated partial permutation
$\delta$, or kills $x_{E_i}$ at the end of a path. The exact
square group is therefore free on the directed cycles of $\delta$.

If this group is trivial, $(U,W)$ is transitive. Otherwise give
distinct integers $h_i$ to its different orbits and set
$x_i=h_{K i}-h_i$. These solve the additive equations since
$K^2=(W^{-1}U) K U$. They cannot all vanish since $U,K$ are
transitive. This proves the equivalence by the paired-table test.

## Factoring the count through path endpoints

Assume $\delta$ has no directed cycles. Write $L,T$ for its
sets of starts and terminals and $\Phi:L\to T$ for the path
bijection, including isolated sites. The remaining $F$ arrows
of $G$ specify an injection $\gamma:T\to [m]$ by
$G F_i=F_{\gamma i}$. Put $B=\gamma(T)$,
$b=|L|=|T|$, and let $a$ count the directed cycles of $\gamma$.
For $i\notin B$ write $\pi i$ for the endpoint obtained by
following $\gamma$ from $i$ until leaving $T$.

Close the paths of $\delta$ to obtain a permutation $\Delta$,
using $\Phi^{-1}$ from each terminal. Close the paths of
$\gamma$ similarly and invert the resulting permutation to
obtain $\xi$. Thus $\xi i=\gamma^{-1}i$ for $i\in B$ and
$\xi i=\pi i$ otherwise. Put $\rho_0=\Delta\xi$.

For $J=P,S$ define $\widehat J$ on $L$ by taking the first
return of $J\Delta^{-1}$ to $L$, then extend by the identity
elsewhere. Let $d_J$ be the number of cycles of $J\Delta^{-1}$
missing $L$, and $j=\widehat J\Phi^{-1}:T\to L$. In formulas
we use $p,s$ respectively. Equivalently at a terminal $i$
start with $Ji$ and keep applying $J\delta^{-1}$ until a
path start is reached.


Define bijections $\eta,\theta$ from $[m]$ to
$\{C_i:i\in L\}\cup\{F_i:i\notin B\}$ by
$$
  \eta(i)=G C_i,\qquad
  \theta(i)=
   \begin{cases}
     F_i&i\notin B,\\
     C_{p\Phi s j}&i=\gamma j.
   \end{cases}
$$
Finally set
$$
        \tau=\eta^{-1}\theta,\qquad
        \rho=\widehat P\widehat S\Delta\xi .
$$
Then
$$
          c(G)=a+c(\rho\tau^{-1}),\qquad
          c(W)=d_P+d_S+c(\tau).                                 \tag{2}
$$

For the first formula follow $G$ from a $C$ site. Its image is
$\theta(\tau^{-1}i)$. When $\theta$ gives $F_j$, the path
through the $F$ sites returns at $C_{\delta\pi j}$.
Otherwise $\theta(\gamma j)$ already gives the return at
$C_{p\Phi s j}$. These are exactly the two parts of $\rho$
because $\Delta\xi(\gamma j)=\Phi^{-1}j$ and
$\delta\pi j\notin L$. The cycles missing $C$ are those of
$\gamma$.

For the second formula use $W=U(KVK^{-1})^{-1}$. The conjugate
has pairs $B_{S i},G F_i$ and acts by $G$ on the copy
$C_i\leftrightarrow E_i,F_i\leftrightarrow D_{P i}$.
Thus $W$ follows $C_{\delta i}\to C_{S i}$ and
$E_{\delta i}\to E_{P i}$ on the domain of $\delta$. The
closed cycles here contribute $d_S,d_P$. The other passages
are as follows.

* From $F_i$ with $i\notin B$ go directly to $D_{P i}$.
  From $F_{\gamma j}$ go to $C_{S j}$ and follow the $C$
  arrows to $C_{s j}$. Now go to $A_{S s j}$. The pairs
  $A_{S k}\to B_{S k}$ continue to $A_{S\delta k}$ when
  $\delta k$ exists and to $D_{P\gamma k}$ otherwise.
  Thus the final site here is $D_{P\gamma\Phi s j}$.
* From $D_{P i}$ for $i\notin B$ go directly to
  $F_{\eta^{-1}(F_i)}$. From $D_{P\gamma k}$ first go to
  $E_{P k}$, follow the $E$ arrows to $E_{p k}$, then go to
  $F_{\eta^{-1}(C_{p k})}$.

Hence the return on $F$ is $\tau$. The path condition rules
out any cycles confined to $A,B$. This proves (2).


## A shortest transitive product

Use $|J|=m-c(J)$. Since $c(U)=c(P)+c(S)$ and $c(V)=3m+c(G)$,
equations (1) and (2) give
$$
 |\tau|+|\rho\tau^{-1}|+(|P|-d_P)+(|S|-d_S)=m-2+a.             \tag{3}
$$
Also $c(\Delta)=b$ and $c(\xi)=m-b+a$, so
$|\Delta|+|\xi|=m-a$.

For $J=P,S$ let $o_J$ count the joint orbits of $J,\Delta$,
and $z_J$ the cycles of $\widehat J$ on $L$ alone. Write
$2g_J=m+2o_J-c(J)-c(\Delta)-c(J\Delta^{-1})\ge0$.
As $c(J\Delta^{-1})=d_J+z_J$,
$$
                 |J|-d_J=|\widehat J|+2(z_J-o_J)+2g_J .
$$
In each joint orbit choose one representative from every
$\widehat J$ cycle there on $L$ and make these representatives
a single cycle. Write $D_J$ for the product of these cycles.
Each orbit meets $L$, so $|D_J|=z_J-o_J$. The orbits of
$\Delta,\widehat J,D_J$ are precisely those of $\Delta,J$.

Now use the identity product
$$
 D_P D_P^{-1} D_S D_S^{-1}
 \widehat P\widehat S\Delta\xi\ \tau^{-1}\ (\rho\tau^{-1})^{-1}=1.
$$
Its factors act transitively. Indeed their joint orbits preserve
$P,S,\Delta,\xi,\tau$, hence the paths of $\delta,\gamma$
and the indices in the arrows of $G$ by $\eta=\theta\tau^{-1}$.
An invariant proper nonempty part would therefore contradict
transitivity on the original six types.

The sum of the ten lengths is $2m-2-2g_P-2g_S$ by (3).
A transitive identity product needs at least $2m-2$, by
[the transposition argument](two-factorizations-on-the-diagonal-of-the-free-mother.md#why-equality-gives-potentials-over-every-group).
Consequently $g_P=g_S=0$, with equality in the ten-factor bound.


## Counting and recovering the action

A transitive identity product of any fixed number $k$ of factors
with length sum $2m-2$ has only exponentially many simultaneous
classes. Use $km$ incidences $(i,j)$ for sites and factors.
Rotate through factors at each site in application order, and
rotate the sites of each factor by that permutation. The product
of these two rotations has $m$ cycles since its return to the
first factor is the identity. Together their three cycle counts
are $km+2$, and they act transitively. Thus the
[exponential count for rotation pairs](pinned-twisted-squares-with-equal-coefficients.md#counting-rooted-registrations)
applies. Marking factor types costs at most $k^{km}$.

Read $\Delta,\xi$ from the ten factors. Mark $L$ to cut
$\Delta$ into $\delta$ paths. This also gives $T$, so
$\gamma$ is $\xi^{-1}$ restricted to $T$. To recover $J=P,S$
use $g_J=0$ and record the simultaneous class of $(J,\Delta)$
on each of its now known orbits. This too costs only exponentially
many choices in total. Mark the path starts in each local record.
Choose $D_J$ in the construction by a deterministic rule on the
local record with these marks, for example using the least
numbered representative of the marked pair and then the least
site in each return cycle in increasing order. Thus the local
record determines its own copy of $\Delta,\widehat J,D_J$.
Transporting it back to the corresponding known orbit costs
at most its size in choices since those three permutations
act transitively there. The product of the sizes is at most
exponential. Finally $\eta=\theta\tau^{-1}$ gives all remaining
arrows of $G$. This proves the claimed bound without any
assumption on path lengths or the cycle lengths of $P,S,G$.

[Checks of the elimination, returns, and length identity](verify_braid_partial_permutation.py)
