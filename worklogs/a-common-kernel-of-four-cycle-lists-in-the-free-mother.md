# A common kernel of four cycle lists in the free mother

Use rightmost-first composition in the six-return mother $F_3$.
Take a contracted pass on arrows $I,U,V,W$, so that the three pairs
of $U,V,W$ are connected plane and the positive group with one
letter per site and one relator per cycle is trivial. In particular
$c(U)+c(V)+c(W)=n+2$, and the three cycle-indicator lists jointly
have rank $n$ over every field. Only the group assertions below need
more than these plane and rank hypotheses.

Write $\partial_P$ for summation on the cycles of $P$, $o$ for
joint orbit counts, and put
$$
 X=U^{-1}W,\qquad Y=V^{-1}W,\qquad D=VU^{-1},
 \qquad (\delta_U f)_i=f(Ui)-f(i).
$$
In particular $D$ acts on the target names. Over every field,
$$
 \begin{aligned}
 K&=\ker\partial_U\cap\ker\partial_V\cap
             \ker\partial_X\cap\ker\partial_Y\\
  &=\{\delta_U f : f\text{ constant on }\langle D,W\rangle
                                          \text{ orbits}\},\\
 \dim K&=o(D,W)-1.                                               \tag{1}
 \end{aligned}
$$

## Three integrations

Given $d\in K$, there is $f$ with $d=\delta_U f=\delta_V f$.
Indeed every $D$-invariant $f$ has equal differences since
$f(Ui)=f(Vi)$. They sum to zero on both lists and the kernel
consists of constants. The image has dimension
$c(D)-1=n-c(U)-c(V)+1$, exactly the dimension of the common kernel
by connectedness of the $U,V$ incidence graph.

Similarly there is $W$-invariant $g$ with $d=\delta_U g$.
These differences sum to zero on $U$ and on $X$ since
$g(UXi)=g(Wi)=g(i)$. They fill the common kernel by the same
dimension count using the connected plane pair $U,X$.
There is also $W$-invariant $h$ with $d=\delta_V h$.

Now $f-g,h-f,g-h$ are constant on the cycles of $U,V,W$
respectively, and sum to zero. The only dependencies of the
three lists are the two differences of the three totals, by
full rank and the cycle sum. Thus all three functions are
constant and $f$ itself is $W$-invariant. Conversely such an
$f$ works in all three calculations. This proves (1).

## Splitting parallel sites

Let $S$ be a nonempty subset of a single common $U,V$ cycle
intersection, $s=|S|$. Let $J$ be the common cyclic order on
$S$, extended by the identity. This order agrees from either
bank by plane restriction. Put
$$
                        P=U J^{-1},\qquad Q=V J^{-1}.
$$
The pair $P,Q$ has $s$ orbits, one through each element of $S$.
In fact $c(P)=c(U)+s-1$ and similarly on the other side, with
unchanged difference cycle count. The Euler inequality gives
at least $s$ orbits, and adjoining $J$ restores transitivity.

Make a bipartite graph $H$ on the $X,Y$ cycles met by $S$, with
one edge per site of $S$ joining its two cycles. Its cycle rank
is exactly
$$
                     \beta(H)=o(P,Q,W)-1.                       \tag{2}
$$
Indeed edge circulations, oriented from the first bank to the
second, are precisely the vectors in $K$ supported on $S$.
For such a vector the potential $f$ in (1) has zero differences
outside $S$. For $i\in S$ this gives $f(Ui)=f(Ji)=f(Vi)$
by following the respective cycle to the next selected site.
The same equalities hold outside $S$, so $f$ is invariant by
$P,Q,W$. Conversely every such potential works, since
$U=PJ$ and $V=QJ$. Constants are the kernel, proving (2).
In particular if $o(D,W)=1$ then $H$ is a forest for every
such $S$.

## The exact product at four common cycles

Suppose $S$ is contained in a single cycle of **each** of
$U,V,X,Y$. Now $\beta(H)=s-1$, so (2) says $W$ preserves
every one of the $s$ orbits of $P,Q$. Each orbit carries a
contracted pass on $I,P,Q,W$.

To verify the last claim, each of $P,W$ and $Q,W$ has at least
$s$ components and adjoining $J$ restores transitivity. Thus
each has exactly those same $s$ components. The positive group
of $P,Q,W$ is trivial, since splitting an old cyclic word into
consecutive pieces gives a quotient. Each separate group is
trivial by killing the letters in other components. On a
component of size $m$, positive rank and the two dependencies
of the totals give at least $m+2$ cycles in all. Their total
is $n+2s$, so each attains equality. The pair $P,Q$ is plane
on every component by the Euler calculation above. The other
two pairs are also plane. For instance $P^{-1}W=JX$ has
at most $c(X)+s-1$ cycles, and at least $c(X)+s-1$ because
$X=J^{-1}P^{-1}W$ joins $s$ cycles of $P^{-1}W$ in distinct
components. This gives equality in the Euler bound for $P,W$.
The argument for $Q,W$ is identical.

Conversely take any disjoint list of $s$ contracted passes
$I,P,Q,W$ and select one site per pass. Let $J$ cycle the
selected sites in any order. Then $I,PJ,QJ,W$ is a contracted
pass with all four common cycles. The cycle counts and plane
equalities reverse directly. The marked $P$ cycles merge and
so do the $Q$ cycles. The $P^{-1}W$ and $Q^{-1}W$ cycles through
the marks merge under left multiplication by $J^{-1}$.
All three pairs become transitive.

For the group, in a connected plane pair $P,W$ every positive
cycle word follows from all the others. To see this use the
bipartite incidence graph with rotations $P,W^{-1}$, reading
each edge letter positively at its first end and negatively at
its second. The words at the second bank are inverse relators.
Root a spanning tree at the omitted word. Eliminate the tree
edge letters from the leaves up using the nonroot words. This
joins the cyclic lists along their tree edges. At the root the
remaining edge ends are paired without crossings by plane
equality, so adjacent inverse letters cancel until the root
word is empty. Thus the omitted word follows. Apply this
separately in each original $P,W$ pair to recover the marked
$P$ word from all unmarked words and the $W$ list. Recover
the marked $Q$ words in the same way. The new presentation
therefore still kills every letter.

[Checks](verify_four_cycle_kernel.py) test both kernel formulas
and the restrictions at the four common cycles, including
products of different sizes.
