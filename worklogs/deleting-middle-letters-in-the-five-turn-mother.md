# Deleting middle letters in the five-turn mother

Here is a deletion that respects the permutation equation. Each
deletion costs one fixed site of the unknown permutation. It does
change the cycle test. We give the exact test, then show how it
combines with binary rank. A [second counting argument](an-exponential-bound-for-all-middle-letter-deletions.md)
gives an exponential bound for this entire family.

Use arbitrary $\pi,\sigma$ on $n$ names, and a set $D$ of retained
names with complement $E$. Put $d=|D|$, $e=|E|$. The label test
over arbitrary groups is
$$
   x_i x_{\sigma^{-1}\pi i}^{[\sigma^{-1}\pi i\in D]} x_{\pi i}=1.
                                                                    \tag{1}
$$
On $3n$ sites $v_i,u_i,w_i$ put $t_i=u_{\sigma i}$ and define
$$
 \begin{aligned}
 Wv_i&=w_{\sigma^{-1}\pi i},& Ww_i&=v_{\pi i},& Wu_i&=u_{\sigma\pi i},\\
 C_L&=\prod_{i\in L}(v_i\ w_i\ t_i),& Q&=C_E W,&
 Q_*&=C_{D\cup E}W .
 \end{aligned}
$$
Require transitivity of $W,C_E$ and the individual transpositions
$(v_i\ t_i)$ for $i\in D$, and
$$
                        c(W)+c(Q)=2n+2.                            \tag{2}
$$
Equivalently, take the incidence graph on cycles of $W$ with a
vertex of degree three for each triple of $C_E$. Use the cyclic
orders of $W,C_E$ and require the rotation equality on each
connected component. The $d$ extra edges between the indicated
$v_i,t_i$ must join these components as a tree. Indeed
$c(C_E)=n+2d$, so (2) requires at least $d+1$ components by the
rotation inequality. Transitivity gives the reverse inequality.

Let $N_{n,e}$ count simultaneous conjugacy classes passing
(1) and (2) with the required transitivity. For absolute $K$,
$$
                      N_{n,e}\le K^n S_{20(3n+e)}.                 \tag{3}
$$
With just nonsingularity modulo two in place of the group
condition, at fixed $w=|\pi^3|=n-c(\pi^3)$ the number of classes
is at most
$$
                            K_1^n n^{5w}.                         \tag{4}
$$
The estimate below also gives a determinant formula when $\pi^3=1$.
The [unrestricted-order calculation](an-exponential-bound-for-all-middle-letter-deletions.md)
removes the factor $n^{5w}$ from (4).

## The fixed sites

In the first order of the [five-turn transfer](five-turn-equations-in-the-free-mother.md)
add a site $p_i$ for each $i\in E$. Extend old permutations by
fixed points. Use
$$
 \begin{aligned}
 T&=\prod_i(v_i\ u_i\ w_i),&
 F&=\prod_i(v_i\ t_i),&
 \Delta&=\prod_{i\in E}(p_i\ w_i),\\
 U&=1,& W'&=\Delta W,&
 Z&=\prod_{i\in D}(v_i\ t_i)\prod_{i\in E}(t_i\ p_i),\\
 G&=\prod_{i\in E}(v_i\ p_i\ t_i),&
 R&=Z^{-1}G=F,& V&=RW' Z .
 \end{aligned}
$$
The [rearranged equation](two-incidence-trees-for-the-five-turn-equations.md)
is
$$
           W' T (W')^{-1}=G^{-1} Z T^{-1} Z^{-1} T .
$$
Both sides have triples $(v_j,\Delta w_{\sigma^{-1}j},t_j)$.
For the right side, $G^{-1} Z=F$. Following the first three
steps $T,Z^{-1},T^{-1}$ from $v_j$ gives $w_{\sigma^{-1}j}$
or $p_{\sigma^{-1}j}$ according to the mask. From that successor
the same steps give $v_j$, and from $t_j$ they give $t_j$.
The final $F$ gives precisely the displayed triples. At $w_i$
for $i\in E$ the steps return to $w_i$.

Let $h$ label $T$. The latter fixed positions give
$h_{p_i}=h_{w_i}h_{w_i}^{-1}=1$ since $W'p_i=w_i$.
The positions $t_j$ give all $h_{u_i}=1$. The first two labels
around the displayed triple are now
$h_{v_j}h_{w_{\sigma^{-1}j}}^{-[\sigma^{-1}j\in D]}$
and its inverse. The preimages of the first two sites under $W'$
are $w_{\pi^{-1}j},v_{\pi^{-1}j}$. Hence $h_{w_i}=x_i$,
$h_{v_i}=x_i^{-1}$ and (1) give the exact remaining system.

The coefficient orbits reduce to the stated transitivity test
on deleting each $p_i$ between its predecessor and $w_i$ in $W'$.
The $Z,R$ orbits on each changed pair include $p_i$, so each such
deletion links all three of $v_i,w_i,t_i$. The two permutations
$Z,R$ have length $n$ each in transpositions, $|W'|=|W|+e$,
and $|V|=|Q|+e$ since $V$ is conjugate to $GW'$ and deleting the
$p_i$ there gives $Q$. Thus the five-turn count is exactly (2).
Marking the roles recovers $W,T,F$ and the subset $E$, hence
$\sigma,\pi$ up to joint renaming. This proves (3).

## An exact identity on the partial permutations

Write
$$
     \alpha=\pi\sigma,\qquad \beta=\sigma^{-1}\pi^2,\qquad
     \alpha\beta=\pi^3,\qquad a=c(\alpha),\quad b=c(\beta).
$$
Thus $c(W)=a+b$, by first return on the $v$ sites and on
the $u$ sites separately. Retain just the arrows of $\beta$
whose targets belong to $D$. This is equivalent at fixed $\pi,D$
to retaining $\sigma|_D$, since $\beta^{-1}=\pi^{-2}\sigma$.
The group condition only uses these arrows. In fact the rows at
$\pi i$ are
$$
                 x_{\pi i} x_{\beta i}^{[\beta i\in D]}
                            x_{\pi^2 i}=1.                         \tag{5}
$$

Write $p=c(\pi)$ and $h$ for the number of even cycles of $\pi$.
Let $s$ be the number of complete cycles of the partial $\beta$,
and $o$ the number of joint orbits of $\pi$ and the retained arrows,
traversing arrows in both directions. Then
$$
                     z=e-b+s-o+1\ge0.                             \tag{6}
$$
Indeed $\langle\pi,\sigma\rangle$ is transitive by (2) and the
coefficient transitivity requirement. Form a bipartite graph on
the $o$ orbits and the $b-s$ interrupted cycles of $\beta$.
Use one edge per remaining path of $\beta$, including isolated
sites, from its orbit to the cycle containing the path. Each path
has one initial site in $E$, so the graph has $e$ edges.
It is connected by transitivity, and $z$ is its cycle rank.

Every $\pi$ cycle meets $D$, since otherwise its indicator solves
the binary equations. The number of orbits of $C_D,Q_*$ is
$o+j$ for some $0\le j\le h$. To see this, observe
$$
          Q_*v_i=u_{\pi i},\qquad Q_*u_i=v_{\pi i},\qquad
          Q_*w_i=w_{\pi i}.
$$
Thus over each $\pi$ cycle the $w$ orbit is joined to at least
one alternating $v,u$ orbit by a retained triple. There is
only one such alternating orbit for odd length, and two for
even length. Joining the two when necessary costs at most $h$
joins. The triples now join exactly the cycles linked by
$i\longleftrightarrow\sigma i$ for $i\in D$, proving the assertion.

Use $2g\ge0$ for the deficit in the rotation inequality for
$C_D^{-1},Q_*$. Their product is $Q$, so
$$
         c(Q)=2d-2p-h+2(o+j)-2g .
$$
Combining with (2) and (6) gives the exact identity
$$
                    2(g+z)=2(s-p)+(a-b)-h+2j.                    \tag{7}
$$

## The rank bound

On binary vectors take $P_f x(i)=x_{f i}$. With $D_0$ the diagonal
indicator of $D$, (5) has matrix
$$
              I+P_\pi+P_{\pi^2}-(I-P_\beta D_0).
$$
The second parenthesis has kernel dimension $s$, with one freely
chosen constant per complete cycle. The first three terms have
rank $p+w$. Indeed, on a $\pi$ cycle the homogeneous recursion
$x_i+x_{\pi i}+x_{\pi^2 i}=0$ is periodic of period three, with
two free values on cycles of length divisible by three and zero
otherwise. If there are $k$ such cycles, the rank is
$n-2k=p+w$. Hence $s\le p+w$. Moreover $|a-b|\le w$ by
$\alpha\beta=\pi^3$, and $h\le w$ since every even cycle contributes
at least one to $|\pi^3|$. In particular
$$
                        2(g+z)\le 3w+h\le 4w .                    \tag{8}
$$
When $\pi^3=1$, necessarily $s=p$, $g=z=0$.

In that equality case integral unimodularity actually excludes
all fixed sites of $\pi$. To see this, negate the first three
terms in the displayed binary formula when passing to the integer
matrix, taking an overall sign as needed. The signed integer
matrix is $I-P_\beta D_0-\Delta_0^t L\Delta_0$, where $\Delta_0$
takes sums on $\pi$ cycles, and $L$ is diagonal with entries one
on triples and three on singletons. The absolute determinant is
$$
                       \det(L)\det(H)^2,
$$
where $H$ counts intersections of the $p$ complete $\beta$ cycles
with the $p$ cycles of $\pi$. Indeed the left and right kernels
of $I-P_\beta D_0$ have the same integral basis of complete-cycle
indicators. Its nonzero Smith factors are all one by eliminating
along the paths and deleting one row and column on each complete
cycle. In unimodular coordinates using these kernel bases, the
rank-$p$ update must supply all $p$ missing rows and columns.
Its contribution is the absolute determinant of $H L H^t$,
as also follows by expanding in minors. Thus every $\pi$ cycle
must be a genuine triple on a pass.


## Counting without naming the orbits

First record the pair $C_D^{-1},Q_*$, up to simultaneous conjugacy.
There are at most $K_2^n n^{2g}$ possibilities. Here is a direct
encoding argument for the rotation estimate. In each connected
bipartite graph of the two cycle lists take a spanning tree. The
unused edges connect the circuits in the dual graph, since a cut
of circuits is an even edge set in the original graph and cannot
lie in a tree. Delete a dual spanning tree chosen among the unused
edges. Each deletion merges two distinct circuits, leaving one
circuit per component. The original spanning forest and $2g$ extra
edges remain by the cycle count. Record the rooted ordered forest
with marked positions of the $4g$ extra ends and pair them in at
most $(4g)^{2g}$ ways, interpreting the empty case as one. The
deleted edges each split a circuit when put back in reverse order,
so their ends are paired noncrossingly in the recorded circuits.
Their positions and parentheses cost $O(n)$ bits, as do the forest,
marks, component order and choices of roots. Here $g=O(n)$
independently of the numerical hypotheses.

Mark roles $v,u,w$. The $w$ sites give all of $\pi$, with $D$
marked by the moving sites of $C_D$. Its triples identify $v_i$
from $w_i$ for every $i\in D$. Since $Q_*^2v_i=v_{\pi^2 i}$,
this identifies all $v$ sites except possibly one parity class
per even cycle of $\pi$. Send one image per missing class at cost
at most $n^h$. Then $Q_*v_i=u_{\pi i}$ identifies the $u$ sites,
so $C_D$ gives $\sigma|_D$. We have recovered the entire partial
action up to renaming.

To complete it, use the graph of (6). At each orbit vertex take
a representative of its partial action, ordered however we wish
locally. Its paths are distinguishable by their initial sites.
At each interrupted-cycle vertex the paths have the cyclic order
in which the final cycle reads them. With these orders the graph
can be encoded by a rooted spanning tree and $z$ leftover edges.
Send the anonymous orbit records in tree traversal order, marking
the parent path at nonroot orbits. At such a vertex list the
children in the chosen local order of the remaining paths, with
marks for the omitted edges. At a cycle vertex read the cyclic
order starting at the parent. Use an orbit as root. Pair the
leftover ends in at most $(2z)^z$ ways, again one way if empty.
The other information costs $O(n)$ bits besides the orbit records,
since all sizes and path counts have linear total. The first
encoding above can be given orbit by orbit in this order with the
same bound, as its deficits and numbers of exceptional even cycles
add over the orbits. Connecting each path end to the next start
recovers $\beta$, and $\sigma=\pi^2\beta^{-1}$.

This gives at most $K_3^n n^{2g+h+z}$ possibilities. By (8)
the exponent is at most $5w$, proving (4). No separate factorial
is paid for ordering isomorphic components.

[Checks of the word substitution and the two rotation counts](verify_quintic_drop.py).
