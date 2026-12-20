# Four-element packets for all eight local tests

The joins of [the Gaussian packets](gaussian-packets-in-the-four-column-arrays.md)
have a characteristic-two variant satisfying all eight local tests in
[the six-involution mother](four-column-arrays-in-the-six-involution-mother.md).
It gives $\exp(\Omega(n^2\log n))$ pairs of arrays before the group
test. A binary character survives in this version.

Use the field $K=\mathbb F_4$, columns $a\in K$, and set
$W=K^r$, $W'=K^{r-1}$, $n=4^{r+1}$. Write $\sigma$ for componentwise
squaring. In (2) and (3) of the Gaussian construction take $b=a$,
and use inner coordinates
$$
              A_a=t+a s+a^2,\qquad B_a=t+a s .
$$
Use the same disjoint sets defining $w$ but restrict the directions
$f$ to nonzero vectors of $\mathbb F_2^{r-1}$. These give
$2^{r-1}-1$ different directions over $K$, so the same greedy count
with sets of size 16 gives the asserted rate. The last coordinates
of an $A$ row determine $s,t$, and the quadratic coefficient of its
first coordinates is $w$. Every pair of columns still recovers its
packet by (2).

Use the two anchor families from the Gaussian construction, with
distinct values of $s$ in $K$, and the same tree of coordinate lines.
All directions $z$ can be taken to be unit coordinate vectors. In
the trades replace $y+a x$ by $y+a x+a^2$. At a fixed symbol of a
column, either the inner packet or the trade has three comparison
matchings indexed by the other columns $b$. In the slope coordinate
they are translations by $a+b$. Their pairwise differences generate
the additive group of $K$, with two cycles for each comparison.
The line is therefore connected and plane. The argument joining
whole lines applies verbatim.

## The other four triples of involutions

On either shore the entire row now has the form
$$
                      T+a S+a^2 h ,
$$
where $T,S,h\in W\times K$ and $\sigma(h)=h$. Indeed on $A$ use
$$
 T=(Y+t w,t),\quad S=(X+s w,s),\quad h=(w,1).
$$
Before a trade on $B$ use the same $T,S$ with $h=0$, and after
a trade use $h=(z,0)$ on its new rows. Equality of entries in
columns $b,c$ gives
$$
              \Delta T=bc\,\Delta h,\qquad
              \Delta S=(b+c)\,\Delta h.                      \tag{1}
$$
For the complementary triple omitting $a$, all three matchings
preserve
$$
                    T+a S+\sigma(S)+a^2 h .                 \tag{2}
$$
Indeed $bc+a(b+c)+(b+c)^2=a^2$ when $a,b,c$ are distinct
elements of $K$. This follows by adding the three pair products
of the elements of $K\setminus\{a\}$, whose sum is $a^2$.

Within a packet, (2) reads
$$
         (Y+a X+\sigma(X)+\lambda w,\lambda),
         \qquad \lambda=t+a s+s^2+a^2 h_{\rm last}.
$$
Each $\lambda$ therefore has one row for each $s$ on each shore.
The three matchings act on $s$ by additions of the three distinct
nonzero $b+c$, so again the triple is connected and plane. Before
the trades, a given value $(u,\lambda)$ of (2) selects one packet
per $X$, since $Y+\lambda w$ is a bijection at fixed $X$.

For fixed anchor $s$ the old $B$ row has $t=\lambda+a s+s^2$
and $Y'=u+a X'+\sigma(X')$. Thus the same packet indexing by $X'$
and the same preservation of first-axis lines apply to this triple.
On the chosen line $X'=X_0+xz$, $Y'$ runs in a single coset,
since $\sigma(z)=z$. In the local coordinate on the coset the
old and new values of (2) use $y+a x+x^2$ and $y+a x+x^2+a^2$.
For either value there is one row at each $x$, and (1) on the
trading packet again gives the three translations by $b+c$.
This proves that the complementary triples make exactly the same
tree joins. Consequently each of the eight triples has $n$
connected components on $n$ sites of each shore and $n+2$
alternating circuits per component.

## Character

Select one matching $s_{bc}$ and label only its edges by
$\Delta h$ in the additive group of $W\times K$. On any alternating
circuit involving it and a different matching $s_{uv}$ with a
shared column, let the sums of the differences on the two types
be $x,y$. Then $x+y=0$ and $(b+c)x+(u+v)y=0$ by (1). Hence
$x=y=0$. This assignment kills all returns. Its last coordinate
is one on the chosen matching, and the other five matchings
already connect all rows by the two full families of lines in the
two remaining columns. Thus the assignment is not a vertex
difference. This also identifies a restriction to avoid when
changing this construction.

[The verifier](verify_four_element_packets.py) checks all eight
families and the recovery of the directions.
