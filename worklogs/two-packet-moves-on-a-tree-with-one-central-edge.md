# Two packet moves, one central cycle and paired leaves suffice

Use the [cycle-power criterion](cycle-powers-and-a-switched-tree-in-the-free-mother.md)
with rightmost-first products. In the count one can restrict to
the following family.

* On $4n$ sites the tree $T$ has one central edge of fibre size
  $2n$. All other edges are leaves of fibre size four.
* The permutation $r$ acts on the central fibre by $p$ itself.
  It swaps opposite leaves in pairs and has square $p$ there.
  Thus $\sigma$ fixes the central edge and pairs all leaves
  across the two centres.
* Use just two forward moves of the first kind, one on every
  site and one on all leaf sites. Pin the initial and final
  inverse arrows of $q$ and $q'=qp^{-1}$ respectively.

For each positive multiple $n$ of four fix one pair $t,q$ by
the explicit rule below, so $S=qt^{-1}$ is fixed too. One fixed
renaming puts $S$ into numerical order. Write $B_n$ for the
largest count of passing $r$ at a single second endpoint $q'$ and
choice of central cycle, under these restrictions. Put $B_n=0$
at other sizes. Then for absolute constants
$$
          S_N \le C^N\max_{1\le n\le1536N}(1+B_n),
          \qquad B_n\le C_1^n S_{512n}.                         \tag{1}
$$
In particular an unbounded logarithmic rate per $n$ for this one
family is equivalent to the unrestricted growth question.
For a fixed bipartite plane map **every** registration has the
same two endpoints, independently of whether its group is trivial.
The first endpoint is even independent of the map at a given size.

## The positive words to be preserved

On $n$ sites fix a transitive pair $U,V$ each consisting entirely
of four-cycles and satisfying
$$
                c(U)+c(V)+c(U^{-1}V)=n+2 .
$$
Vary a conjugator $\phi U\phi^{-1}=V$. Give each $U$
cycle one generator. The relations are the positive products in
forward order around the cycles of $\phi$, using the generator
of the current site.

This is the
[fixed bipartite plane map registration](double-square-registrations-of-a-fixed-bipartite-plane-map.md#a-factorial-stock-passing-both-planar-checks).
For the reverse sphere comparison it is exactly the
[uniform four-cycle positive return problem](uniform-four-cycles-in-the-positive-return-mother.md).
Indeed if the two generators there act by $U_{\rm old},V_{\rm old}$,
take
$$
 U=U_{\rm old},\quad V=V_{\rm old}^{-1}U_{\rm old}V_{\rm old},
 \quad \phi=V_{\rm old}^{-1}.
$$
The reversed cyclic words give an isomorphic group by inverting
every generator and every relation. The cited reverse bound uses only
$U,V$ with all cycles of length four.

## Two fixed matchings along a path

Here $a\le b$ means $|a|+|a^{-1}b|=|b|$ for transposition length.
In every four-cycle of $U$ choose one of its two noncrossing
perfect matchings. Do the same independently in every four-cycle
of $V$. These two systems partition the sites into alternating
circuits, allowing double edges. If there is more than one circuit,
some four-cycle of one list meets two distinct circuits. Otherwise
every circuit would be invariant under both $U,V$, contradicting
transitivity. The two local pairs of that four-cycle therefore
belong to different circuits. Changing to the other noncrossing
choice joins those circuits, since both new pairs connect their
two paths. Continue until one circuit remains.

Remove one matching edge of the $V$ list, and relabel the $n$
sites along the resulting path. In these names the two matchings
are now
$$
 \begin{split}
 \alpha&=(1\,2)(3\,4)\cdots(n-1\,n),\\
 \beta &=(2\,3)(4\,5)\cdots(n-2\,\,n-1)
                     \quad\text{fixing }1,n.
 \end{split}
$$
We have
$$
        \alpha\le U,\qquad\beta\le V,\qquad
        |\alpha|+|\beta|=n-1,\qquad o(\alpha,\beta)=1,            \tag{2}
$$
where $o$ counts joint orbits. Indeed each local noncrossing
choice is a prefix of its four-cycle, still so after removing
one transposition. This relabelling depends only on $U,V$.
In the new names choose any full cycle $X$ with $U,V\le X$ by the
[transposition construction](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
Set $L=X^{-1}$.

## The packet permutations

Make four copies $D_i,E_i,A_i,B_i$ of the $n$ sites. Put
$$
 \begin{array}{c|cc}
   &\text{central and leaf cycles}&\text{remaining action}\\\hline
   t &(D_i\,A_i)(E_i)&B_i\mapsto B_{\beta i}\\
   q &(E_i\,B_i\,D_i)&A_i\mapsto A_{\alpha i}.
 \end{array}
$$
These $t,q$ depend only on $n$. The first is an involution and
the second has only two- and three-cycles. Set $S=qt^{-1}$. On $D\cup E$ let $p$ act by
$D_i\mapsto E_i\mapsto D_{Li}$, a single cycle of length $2n$.
On $A,B$ let it act as $U,V$ respectively. Only $r$ varies, by
$$
  r|_{D\cup E}=p|_{D\cup E},\qquad
  rA_i=B_{\phi i},\qquad
  rB_i=A_{U\phi^{-1}i}.
$$
Thus the two moves have exactly the required permutation product
$p$. On the leaves, one $U$ cycle and its corresponding $V$ cycle
together give one $r$ cycle of twice their common length.

Every $t,q$ orbit containing a site contains all four copies
of its index. The remaining actions join indices by $\alpha,\beta$.
Hence $t,q$ are transitive. Moreover
$$
                   c(t)+c(q)=5n-|\alpha|-|\beta|=4n+1 .
$$
The permutation Euler inequality forces $S$ full, and $q\le S$
follows from $t=S^{-1}q$.

For the other endpoint $q'=qp^{-1}$ we have $S^{-1}q'=tp^{-1}$.
The first returns to $D$ of the two permutations are visible in
$$
  \begin{array}{c|l}
      tp^{-1} &D_i\to E_{Xi}\to A_{Xi}\to D_{U^{-1}Xi}\\
      qp^{-1} &D_i\to B_{Xi}\to D_{V^{-1}Xi}.
  \end{array}
$$
On $B$ the first acts as $\beta V^{-1}$. The second fixes $E$
pointwise and acts on $A$ as $\alpha U^{-1}$. Thus by the four
prefix conditions
$$
 \begin{split}
 c(tp^{-1})&=(n+1-c(U))+(c(V)+|\beta|),\\
 c(qp^{-1})&=(n+1-c(V))+n+(c(U)+|\alpha|).
 \end{split}
$$
Their sum is $4n+1$ by (2), proving $q'\le S$.

The $t,p$ orbits are $D\cup E\cup A$ and the single $V$ cycles
on $B$. Similarly the $q,p$ orbits are $D\cup E\cup B$ and
the single $U$ cycles on $A$. This gives exactly the claimed tree.
After switching, the core component has the central edge and all
the $A$ edges in parallel, and each $B$ edge is a component of
its own.

## The quotient and the count

Use $u=r^{-1}qr$ and $K=t^{-1}u$. In the window equations (2)
of the [criterion](cycle-powers-and-a-switched-tree-in-the-free-mother.md#from-labels-to-a-tree)
the central generator is one and each $B$ generator is the
inverse of its paired $A$ generator. Directly
$$
 \begin{array}{c|cc}
 z & uz & Kz\\\hline
 A_i & E_{X\phi i}& E_{X\phi i}\\
 E_i & D_{Li} & A_{Li}\\
 D_i & A_{\phi^{-1}i}&D_{\phi^{-1}i}.
 \end{array}
$$
On $B$ the permutation $u$ preserves every $V$ cycle because
$\alpha$ preserves every $U$ cycle. So each $B$ contribution
$x_{e(z)}x_{e(uz)}^{-1}$ is one. On $E$ all contributions are also one, as $D,E$ share
the central cycle. On $A$ the first return of $K$ is $\phi$,
so the products are exactly the positive words in the $U$ labels.
The $D$ cycles give their inverses up to cyclic starting point.
This proves equality of the groups over arbitrary targets.

For (1) use the reverse comparison for $D_n$ in the cited
uniform four-cycle count. Up to renaming, at most $\exp(O(n))$ pairs
$U,V$ occur because both can be written as noncrossing prefixes
of one numbered full cycle. Fix one representative per pair and
make all choices including $X$ before varying $\phi$. Put
$S$ in numerical order by starting at $D_1$ and advancing by $S$.
This last renaming depends only on $n$, since the path numbering
already made $q,t$ independent of $U,V$. Different
$\phi$ now give different $r$ since their actions are
read directly on $A$. This proves the first inequality of (1).
For the other direction use the
[packet transfer](open-chains-of-matchings-and-four-permutation-substitutions.md#packets).
Use the full probe set at both endpoints. Three packet lists
of length $4\cdot4n$ and two probe lists of length $2\cdot4n$
have total length $64n$, with
at most exponential marking cost, and the transfer uses eight
tetrahedra per position. This proves the second inequality.

[Checks of the four lists, windows and literal positive words](verify_two_packet_central_edge.py)
