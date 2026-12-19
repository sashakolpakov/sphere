# One-sided entropy and repeated refinement in the cubic mother

Compose rightmost first. Fix permutations $Y,Z$ of $n$ names and
a nonempty family of numerical roots $K^2=YKZ$. No group test is
assumed. The [universal symmetric action](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
has $Y^2=1$ and $Z$ fixed-point-free.

## One array suffices

Fix a reference $Q$ in the family. Write $\pi=Q^{-1}K$ and
let $C$ be any colouring such that $C\pi=C$ for every root, writing
$C\pi$ for $C\circ\pi$. Let $f,g$ be functions of $C$, and put
$$
                  a^K=fK,\qquad b=gZ.
$$
By the [relative square identity](relative-cycles-and-common-voltage-lifts-in-the-cubic-mother.md),
$\beta\pi=\gamma$ for $\beta=Q^{-1}\pi Q$ and $\gamma=Z^{-1}\pi Z$.
The lists $(C,a^K,b)$ have the same three pair marginals. Indeed
$a^K=a^Q\pi=a^Q\gamma$, while $C\pi=C$ and $b\gamma=b$.

Let $\mathcal M$ be the nonnegative real tables with those three
pair marginals in counts. Let $r_{cw}$ be the number of $v$ for
which $m_{cvw}>0$ somewhere in $\mathcal M$. The number of
distinct arrays $a^K$ is at most
$$
 \min\left\{\prod_i r_{C(i),b(i)},\quad
   \exp\left(n\max_{m\in\mathcal M}H_{m/n}(a\mid C,b)\right)\right\}.
                                                        \tag{1}
$$
Use natural logarithms. The first inequality restricts each site.
For the second, take a uniform distinct array and independently
a uniform site. Subadditivity bounds the array entropy by $n$
times the entropy of its entry conditional on the site. Retaining
only the two known labels $C,b$ in the conditioning increases this
bound. The random triple has law $m/n$ for some $m\in\mathcal M$.

For example, suppose that in every reference row the actual $v$
uniquely maximizes $u(c,v)+w(v,b)$ among the allowed values.
The total score is fixed by the pair marginals, so the array is
forced. This needs determinism in just one direction. Repetitions
and several different $b$'s for one $v$ cause no difficulty.

## Free closure for an involutory coefficient

Assume $Y^2=1$. Put $A_K=Z^{-1}K$ and $L=Z^{-1}YZ$.
Each $A_K$ is an involution since $Y=(KZ)A_K(KZ)^{-1}$.
As $A_K=A_Q\pi$, we have $A_Q\pi A_Q=\pi^{-1}$. Hence
$CA_K=CA_Q$ is common and invariant under every relative
permutation. Replacing $C$ by $(C,CA_Q)$ if necessary, assume
$CA_K=\tau C$ for a fixed involution $\tau$ of the colours.

Take $g=f$ in (1). Write $h=fA_K$, a known function of $C$.
Define a known pair and a pair specified by the single array $a^K$,
$$
        B=(fZ,hL),\qquad X^K=(a^K,a^K Z^{-1}).
$$
Then
$$
                         BA_K=X^K.                         \tag{2}
$$
Indeed $A_K Z A_K=L A_K Z$, so $A_K L A_K=Z A_K Z^{-1}$
and $hL A_K=fKZ^{-1}$. Within each branch of constant array
the colouring
$$
                        C'=(C,B,X^K)                       \tag{3}
$$
is common. Every $A_K$ there sends $(c,u,v)$ to $(\tau c,v,u)$.
In particular every relative permutation in that branch
preserves $C'$ pointwise on labels. This is the next round's
hypothesis. All cells, palettes and further choices of $f$ may
be determined within the current branch.

There is also an exact matching count for the intermediate
colouring $T=(C,a^K,b)$. For cells paired by a prescribed involution
on the palette let $F$ be the sum of $\log(s!)$ per distinct
pair of size-$s$ cells and $\log I(s)$ per self-paired cell,
where $I(s)$ counts all involutions on $s$ sites. For a uniform
involution $A$ pairing the $C$-cells as prescribed, the probability
of a given feasible array $bA=a^K$ is
$\exp(F(T)-F(C))$. Indeed the remaining choices are exactly the
involutions sending $(c,v,w)$ to $(\tau c,w,v)$. Imposing the
second coordinate in (2) reduces their log count by
$F(T)-F(C')$. This identity needs no independence assumption on
the numerical roots.

## A cumulative bound

Keep $Y^2=1$ and count roots for which $\langle K,Z\rangle$ is transitive.
The coefficients may have several joint orbits. Write $m$ for the
number of names moved by $Y$ and $z$ for the number fixed by $Z$.
Write $w$ for the number of names fixed by $(YZ)^2$ and put
$r=\min(m,n-z,n-2z+w)$, assuming the family is nonempty. Then
$$
 \log\#\{K:K^2=YKZ,\ \langle K,Z\rangle\text{ transitive}\}
 \le \tfrac14 r\log(\max(1,r))
    +\tfrac12 z\log(\max(1,z))+O(n).                       \tag{4}
$$
In particular the fixed-point-free chart costs at most
$(m/4)\log m+O(n)$ for $m>0$. In general the bound is at most
$((n+\min(z,w))/4)\log n+O(n)$. The degree counts names in
the action. Transferring to a tetrahedron count changes the scale.

First specify the fixed set of $A_K$ and make all its sites
singleton cells. This costs at most $n\log 2$ and leaves $m$
other sites. Mark $D=\operatorname{Fix} Z$ and its $A_K$-image
$J$ at cost at most another $n\log 2$. For $j=A_K i$ with $i\in D$
we have $A_K Zj=L A_K Zi=L j$. Thus all sites of $ZJ\cup LJ$
can also be made singletons for free. Moreover $Zj\in LJ$
for $j\in J$ implies $Wj\in J$ for $W=LZ$. Hence
$A_K Z(Wj)=L(Wj)=Zj$, forcing $ZWj=A_K Zj=L j$ and $W^2j=j$.
Since $W$ is conjugate to $YZ$, at most $w$ sites overlap.
There are at most $r$ sites outside the specified singleton sets.

Pin one site and its partner at cost at most $\log n$.
The resulting partition is closed under $A_K$ and has a
singleton. If it is nondiscrete, some
binary function $f$ of $C$ makes $B$ nonconstant inside a
cell. Otherwise $Z$ permutes the cells, as all $fZ$ are functions
of $C$. So does $A_K$ by the closure condition, hence so does
$K=ZA_K$. Transitivity and the singleton would force discreteness.
Choose such an $f$ deterministically and apply (3). Each round
strictly refines the partition, and a discrete partition
determines the root.

In one round specify, inside each cell $c$, the table of counts
of the pair $(B,X^K)$, with at most four rows and four columns.
The row sums are known, and by (2) the column sums are the row
sums in $\tau c$. If $r_c$ sites lie outside a largest row,
there are at most $(1+r_c)^{12}$ tables, by giving the other
three rows. The total of $\sum_c\log(1+r_c)$ along **any**
branch of all rounds is $O(n)$. Charge $\log(1+r_c)/r_c$
to each of those $r_c>0$ sites. Each charged site enters a
cell of size at most $r_c$. At its next charge the new minority
is at most $3r_c/4$. Reading charges backwards, their sum per
site is bounded by
$\sum_{j\ge0}\log(1+(4/3)^j)/(4/3)^j<\infty$.

Conditional on these tables take a uniform distinct array $a^K$.
For a uniform independent site, denote the table entropies by
$$
        u=H(X^K\mid C,B),\qquad v=H(B\mid C).
$$
By (2), $u\le H(X^K\mid C)=v$. The entropy increment of (3)
for **each** array with these tables is $u+v$.

If $Z$ has no fixed points, the coordinate sets
$\{i,Z^{-1}i\}$ cover every site twice. Thus
$$
  \log\#\{\text{arrays with these tables}\}
    \le \tfrac12\sum_i H(X^K(i))
    \le \tfrac n2 u\le \tfrac n4 (u+v).                   \tag{5}
$$
For the first inequality expand each pair by the entropy chain
rule in a common order. Conditioning each term on all preceding
coordinates only decreases it, and each coordinate occurs twice.
For the second, replace the conditioning on the exact site by
its $C,B$ labels. At fixed points add one singleton copy to
the cover, costing an extra $\tfrac12\sum_{Zi=i}H(a^K(i))$.
As the fixed sites form a union of cells, this extra is at
most $z/2$ times the entropy increment of (3) for a uniform
fixed site. Indeed on this set $X^K=(a^K,a^K)$, and its
conditional entropy given $C,B$ is at most the whole increment.

The main increments sum to at most $(r/n)\log r$ when $r>0$,
because every initially nonsingleton cell has size at most $r$
and at most $r$ sites lie in those cells. The increments on the
fixed sites sum to at most $\log z$ when $z>0$. Empty sets
contribute zero. At each node divide probability equally over
the feasible table choices, then equally over the distinct arrays
for the chosen tables. Every leaf has negative log probability
bounded by the right side of (4), proving the count. In
particular specifying an unknown table at every round requires
only a linear total allowance, even for very uneven refinements.

For a sharper family-dependent estimate when $z=0$, retain the
saving $n(v-u)/4$ in (5) at each round. This is $n/4$ times
the conditional mutual information of the two pair labels given
the old cell. Equation (1) supplies a separate bound before
specifying the tables. None of these estimates forces the
cumulative array entropy to be linear for all passing families.

[Finite checks of the identities, refinements and entropy inequalities](verify_one_sided_cubic_entropy.py)
