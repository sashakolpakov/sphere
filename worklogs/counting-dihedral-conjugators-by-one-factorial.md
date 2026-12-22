# One factorial for the excess in the mother group

Use the [binary gradient lemma](binary-gradients-and-dihedral-pieces-in-the-flag-mother.md)
with the same notation. On $m$ names let $S,\mathcal C$ be
transitive together. The internal pieces are the $a$ orbits of
$B,\mathcal C$. Two involutions $M,N$ act within the pieces and
$SMS^{-1}=N$. Their fixed points are allowed. Write
$$
 \begin{gathered}
 b=o(S,M),\qquad t=o(M,N),\qquad h=t-a-b+1,\\
 p=o(\mathcal C),\qquad e=m+1-p-cS .
 \end{gathered}
$$
Here $o$ denotes orbit count and $c$ cycle count. Let $k$ be the
dimension over $\mathbb F_2$ of the arrays constant on $M$ cycles
with sum zero on each $S$ cycle. Assume that the internal pieces,
including $M,N$, cost $O(m)$ bits up to naming.

**Bound.** The number of simultaneous conjugacy classes with
$k+1-a\le d$ is at most
$$
                              C^m d! .                         \tag{1}
$$
It suffices to have $e+\beta\le d$ under the gradient test. In that
test, for functions $f$ constant on $\mathcal C$ orbits with
$f\circ S-f$ constant on $M$ cycles, the functions $f\circ B-f$
span a space of dimension at most $\beta$. Indeed the possible
$S$ differences before imposing $M$ constancy have codimension
$e$ in the space of arrays with zero sum on $S$ cycles. After
imposing it they have dimension at most $a-1+\beta$, since
$B$-invariant functions in the domain are constant on the $a$
pieces and global constants disappear. Hence $k+1-a\le e+\beta$.

## Turning singletons into leaves

Write $f_0$ for the number of $M$ fixed points and $b_0$ for the
number of $S,M$ components without one. Then
$$
                    k=cM-cS+b_0 .
$$
Indeed in the binary incidence matrix of $S$ cycles against $M$
cycles, a left dependency is constant on every component and zero
on components meeting a singleton column.

For each fixed $i$ add a fresh site $i'$ fixed by the extended
$S_+$. Replace the singleton of $M$ by the pair $(i,i')$ in
$M_+$. Put $N_+=S_+ M_+ S_+^{-1}$. It pairs $Si$ with $i'$.
Thus $S_+,M_+$ have $b$ components, and
$$
                     t_+=o(M_+,N_+)=t-f_0+q,
          \qquad q\ge b-b_0 .
$$
Indeed the overlay of $M,N$ has $f_0$ alternating paths, counting
isolated vertices as paths, by counting missing ends of either
colour. Its alternating circuits are untouched. The paths close
into $q$ circuits by the new pairs, at least one inside each
$S,M$ component with fixed points. Each new vertex stays in the
component of both $i$ and $Si$.

Apply the [signed rotation code](switching-ends-on-the-full-clock-of-the-cubic-mother.md#a-signed-permutation-count)
to $R=S_+$, paired by $M_+$. The proof there only needs connectedness
of each component and the two involutions on its ends. In the sum
over components the vertex, edge and dual vertex counts are
$cS+f_0,cM,t_+$ respectively. Hence the total number of surplus
pairs in the code is
$$
 \gamma=2b-cS-f_0+cM-t_+=k+b-t-(q-b+b_0).
$$
The marks on the new sites let us remove the leaves afterwards.
With ordered sizes and one choice of a plus copy per site, the
cost for all these components is $C_1^m\gamma!$ since the product
of the individual factorials is at most the factorial of the sum.

Glue the two lists of pieces along their common $M,N$ orbits.
These $t$ orbits are the edges of a connected bipartite graph on
$a+b$ pieces. Indeed connectivity follows from $S,\mathcal C$.
Choose a rooted ordered tree in the graph. Order all pieces by
that traversal and use their encoded local port orders for children.
Mark tree ports and each parent port. The $h$ unused ports on each
shore cost $h!$ to pair. One image per port determines the entire
identification there by transitivity of $M,N$, so all such choices
together cost at most $2^m$. This is the
[incidence code](binary-gradients-and-dihedral-pieces-in-the-flag-mother.md#the-code).
Now
$$
         h+\gamma=k+1-a-(q-b+b_0)\le k+1-a .
$$
This proves (1) and also permits the smaller parameter $h+\gamma$
throughout. The same estimate applies to numerical extensions of
a prescribed transitive $S,\mathcal C$, with a factor at most $m$
to recover the prescribed names. In the general permutation estimate
(8) of the gradient lemma one can accordingly replace the factor
$m^{2(e+\beta+r)}$ by $(e+\beta+r)!$, leaving the internal cost
$m^{2r+\ell}$ unchanged.

## Switching both matchings in the universal branch

In the [unrestricted matching test](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
take $V=Y$, $S=Z^{-1}$, $M=BVB$, $N=B$ with $V,B$ involutions.
The equation is $SMS^{-1}=B$. Assume transitive $S,V$ and binary
rigidity of the pair relations. For any submatchings $H$ of $M$
and $G$ of $V$, use
$$
        S'=S H G,\qquad M'=G M G,\qquad N'=B .
$$
Then $S'M'S'^{-1}=B$. The internal pieces of $B,V$ are alternating
paths and circuits, so the two masks and both involutions in the
new equation cost only exponentially many choices. They recover
$S=S'G H$.

For $f$ constant on $V$ orbits, $f\circ S'-f$ is constant on $M'$
pairs precisely when $f\circ S-f$ is constant on $M$ pairs.
Indeed precompose the former with $GH$ to obtain
$f\circ S-f\circ H$. The change is constant on $M$ pairs in
characteristic two. For the original gradients put
$x_i=f(Bi)-f(i)$. On a pair $j=Bi$, constancy says
$x_{Si}=f(Mi)-f(i)=x_i+x_{VBi}$, since $SM=BS$. Here $x$ is
constant on $B$ pairs and zero at fixed sites. Using
$VB S^{-1}=B S^{-1} B$ gives $x_i+x_{S^{-1}Bi}=x_{S^{-1}i}$,
the binary pair relations. Thus $x=0$. A function invariant under
$S',V$ is therefore also invariant under $B$, hence $H$ and $S$,
and is constant. This proves transitivity of $S',V$ as well as
the gradient test with $\beta=0$.

Consequently (1) applies with
$$
         d=\min_{H,G}\big(m+1-cV-c(S H G)\big)
$$
as the parameter of each pass, or with the smaller optimized
$h+\gamma$. The switched coefficients need not satisfy any cycle
equality. In particular when the nonloop edges of $V$ on $S$ cycles
form a tree and the original coefficients satisfy cycle equality,
take $H=1$ and $G$ all loops. To check this, put $l=m-cV$.
The tree has $cS-1$ edges. Applying these after $G$ merges cycles on
different original tree components at every step. Thus
$c(SG)=c(SV)+cS-1=l+1$ and the parameter vanishes. This handles
arbitrarily many loops. A [three-layer action](a-linear-excess-under-switches-in-the-involution-mother.md)
shows why the optimized incidence excess alone need not be small.

[Checks of the leaf counts, switches and binary gradients](verify_dihedral_leaf_switches.py).
