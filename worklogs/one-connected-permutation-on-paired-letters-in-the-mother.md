# One connected permutation on paired letters in the mother group

Use rightmost-first products. Take $m$ pairs of letters $A_i,B_i$,
let $J$ swap the two letters of every pair, and choose just one
permutation $U$ on these $2m$ letters. Count it up to simultaneous
renaming of the indices. Require $\langle U,J\rangle$ transitive.
Each $U$ cycle must contain both kinds of letter.

Use the following first returns on the index set $[m]$.

* $\alpha$ and $\beta$ are the cyclic orders obtained by keeping
  only the $A$ and only the $B$ letters in $U$, respectively.
* $a$ is the first return of $JU$ to the $A$ letters.
  Let $k=c(JU)-c(a)$ and $q=a^{-1}\alpha\beta$.

Write $v=c(U)$. The tests are
$$
 \begin{aligned}
      c(q)+k&=m-v+2, \\
      G(U)&=\langle x_i,y_i\mid x_i=z(U A_i),\
                y_i x_i=z(U B_i)\ (1\le i\le m)\rangle=1,\qquad
            z(A_i)=x_i,\quad z(B_i)=y_i,\\
      o(a,q)&=1 .
 \end{aligned}                                                       \tag{1}
$$
Here $o$ counts joint orbits. Let $D_m$ count the passing classes.
For the unmarked inventory one has
$$
                   D_m\le 192m S_{24m},\qquad
        S_N\le C^N\max_{m\le C N}D_m .                               \tag{2}
$$
Thus the superexponential lower bound requires only an unbounded
$\log(1+D_m)/m$. In this criterion there is no choice of how to
attach the components of a graph. Only one connected action is used.

## Choosing a full cycle in the converse construction

Choose a permutation $\rho$ which is full and satisfies
$$
                     c(\rho a)+c(\rho a q)=m+c(q).
$$
Start with the two permutations $a^{-1},q$. While the first has
several cycles, multiply both on the left by the same transposition
joining two cycles of the first and splitting one of the second.
Such a pair exists by joint transitivity. This property persists
since the two ends now belong to the same cycle of the new first
permutation, so the new orbit equivalence still contains the old
ones. If $T$ is the accumulated multiplier, then $\rho=T a^{-1}$
is full. The $c(a)-1$ steps split the second each time, and they
also merge cycles each time when started from the identity, since
they merge even when started from the coarser partition of $a^{-1}$.
Hence $c(T)=m-c(a)+1$ and $c(Tq)=c(q)+c(a)-1$, as desired.

Use the [packet calculation](assembling-three-site-runs-from-gap-components.md)
with empty marked gaps and this $\rho$. More explicitly take a full
successor $t$ on $4m$ positions in packets $S_i,A_i,B_i,C_i$,
with packet successor $h=\rho$. Extend $U$ by fixing the $C$ sites,
put $L=\prod(A_i\,B_i\,C_i)$ and define
$$
            H=L\rho_C U,\qquad \widehat H|_S=1,\qquad
            \widehat H|_{A,B,C}=H .
$$
Use $p=t^{-1}\widehat H$ in the ordinary list. Its $S$ equations
kill the $S$ variables. Its $C$ rows eliminate the $C$ variables.
The other rows are exactly $G(U)$.

On the $A,C$ sites the return $P$ of $H$ goes from $A_i$ to
$C_{a i}$ and from $C_i$ to $A_{\rho i}$. Indeed a step ending
in an $A$ of $U$ continues at the corresponding $B$, and a step
ending at a $B$ exits at its $C$. There are $k$ discarded cycles.
In the packet calculation $R=1$, and $Q'$ acts by $q$ on the
$A$ sites, fixing $C$. Thus
$$
 \begin{aligned}
      c(p)&=v+m,\\
      c(\widehat H)&=m+k+c(\rho a),\\
      c(t\widehat Ht^{-2}\widehat H)&=c(\rho a q).
 \end{aligned}
$$
These sum to $4m+2$ by (1). Number from a packet start. Reading
$\widehat H=tp$ recovers $U$ from $L^{-1}H$ on the $A,B$ sites.
The [ordinary bound](one-ordinary-permutation-and-cyclic-products-in-the-mother.md)
therefore gives $D_m\le L_{4m}\le192m S_{24m}$.

## Embedding the whole ordinary count

Conversely, take any ordinary list $Q$ on $m$ names with full
successor $P$, and set
$$
                     U A_i=B_{P i},\qquad U B_i=A_{Q i}.
$$
Then $JU$ acts by $P$ and $Q$ on the two kinds of letter.
Consequently $o(U,J)=o(a,q)=1$,
$a=P,\ k=c(Q),\ v=c(PQ)$ and
$\alpha=QP,\ \beta=PQ,\ q=P^{-1}Q P^2 Q$.
This gives precisely the ordinary cycle equation.
Eliminating $x_i=y_{P i}$ gives $y_i y_{P i}=y_{P Q i}$,
the ordinary group with $y_i$ equal to the inverse of the old
letter at $P^{-1}i$. Up to naming, the pair $P,Q$ is recovered
by reading $JU$. Only the origin in $P$ remains, so $L_m\le mD_m$.
This proves the second inequality of (2).

## A commutator bound at few changes of letter type

Let $\ell$ count the transitions $B\to A$ in $U$ and let
$|\pi|=m-c(\pi)$ be transposition length. Then
$$
                 |(\beta\alpha)^{-1}\alpha\beta|
                              \le 2\ell-2 .                         \tag{3}
$$
To see this begin with the separate orders $\alpha$ and $\beta$
on their own sites. In a cycle with $s$ transitions $B\to A$
mark the $2s$ starts of monochromatic runs. At each run end the
separate orders go to the second following start, while $U$
goes to the first. Left multiplication by the backward cycle of
the starts restores the true order. The total transposition
distance is $2\ell-v$.

Now multiply every intermediate permutation on the left by $J$.
Initially its return on $A$ is $\beta\alpha$ and it has no cycle
missing $A$. One transposition either switches two return targets
or leaves the return unchanged. When the number of cycles missing
$A$ changes, the return stays unchanged. Indeed switching two arrows
on the same excursion from $A$ can only detach a closed excursion,
and joining an excursion to a cycle missing $A$ inserts a detour.
A switch entirely off the excursions also has no effect. It follows
that $|a^{-1}\beta\alpha|+k\le2\ell-v$.
Since $|a^{-1}\alpha\beta|=v+k-2$, the triangle inequality proves
(3).

Consequently the count at fixed $\ell,v$ is at most
$$
                   C_1^m (2\ell-2)!\,v!.
$$
Fix $\alpha$ up to naming at exponential cost. The possible
commutators in (3) number at most $C_2^m(2\ell-2)!$. For example,
permutations at distance $j$ are counted by the degree-$j$
elementary symmetric sum of $1,\ldots,m-1$, by inserting names
one at a time. These sums are at most $2^m m^j\le (2e)^m j!$.
The commutator prescribes $\beta^{-1}\alpha\beta$, leaving at
most $|C_{S_m}(\alpha)|$ choices of $\beta$. Match its cycles to
those of $\alpha$ in at most $v!$ ways. Rotations and interleavings
in the matched cycles cost exponentially many possibilities since
their total size is $2m$. Finally divide by
$|C_{S_m}(\alpha)|/m$ since a simultaneous renaming preserving the
full data is determined by one image, by transitivity of $U,J$.
In particular $\ell=O(m/\log(2m))$ permits only exponential growth,
even assuming just the cycle equation in (1) and connectivity.

[Checks of the two constructions and commutator estimate](verify_internal_permutation.py)
