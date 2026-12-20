# Locating the unknown cosets in the two-star tree test

In the [tree substitution in the free mother](triangular-returns-and-edge-differences-on-a-tree.md)
take a set $H$ containing $0$ and a disjoint set $S$, with
$g=|H|+|S|\ge3$. Put $B=S\cup\{0\}$. Let $C$ be cyclic on
$H$ and $W$ cyclic on $B$, both fixing the complement.
The product $CW$ is full. Take any $\sigma\preceq CW$ for
transposition length. We give a way to generate candidates
using one partial bijection. The remaining locations are forced
by the quotient test over the field of two elements.

On $S$ make the undirected graph with edges
$$
                   \{j,\sigma j\},\qquad j,\sigma j\in S,\quad j\ne \sigma j.
$$
Here both ends must be in $S$. Let $R$ be any vertex cover
and $r=|R|$. If $L$ counts passing $K$ at fixed $C,W,\sigma$,
then for an absolute constant $A$,
$$
                    L\le A^g r!,\qquad L\le 48g S_{6g}.           \tag{1}
$$
The second inequality is the unmarked inverse in the tree test.
The first holds already for binary passes subject to the numerical
coefficient conditions. In particular exchanging all the leaves
of the two stars across the partition, with arbitrary fixed
points and arbitrary numbers of cycles of $p$, gives at most
exponentially many passes. The same bound holds at
$r=O(g/\log g)$. To get an unbounded rate from this family it
is necessary to use the internal arrows of $\sigma$ on $S$.

## The two cyclic restrictions

Write $p=\sigma K^{-1}$, $\alpha=K^{-1}=\sigma^{-1}p$ and
$v=\alpha W\alpha^{-1}$. In particular the order of factors
in $v=\sigma^{-1}p W p^{-1}\sigma$ matters. The conditions are
$$
    \langle C,p,v\rangle\text{ transitive},\qquad
                       c(Cp^{-1})+c(vp)=g+1.                     \tag{2}
$$
Use $p|_T$ for the permutation of first returns to $T$.
Condition (2) says precisely that

* each $p$ cycle meets $H$ or $\alpha B$, and exactly one meets both,
* $p|_H\preceq C|_H$ and
  $\alpha^{-1}(p|_{\alpha B})\alpha\preceq W^{-1}|_B$ on $B$.

Indeed let $a,b$ count $p$ cycles hitting the two sets
respectively and put $m=c(p)$. Transitivity is just coverage
and at least one common cycle. Outside $H$ the $p$ cycles
missing it give $m-a$ cycles in $Cp^{-1}$. First return on
the other cycles gives $C|_H (p|_H)^{-1}$. Hence
$$
                c(Cp^{-1})\le m-a+|H|+1-a,
$$
with equality exactly at the first prefix. Likewise
$c(vp)\le m-b+|B|+1-b$ with equality at the second.
Since $a+b\ge m+1$ and $|H|+|B|=g+1$, equality in the sum
gives both prefixes and a unique common cycle, and conversely.

Thus up to an exponential inventory we know the cycles of $p$
as cyclic lists of slots with the following data.

* Each $h\in H$ has a specified slot $u_h$.
* Each $i\in B$ has a specified slot $A_i$ for $\alpha i$.

To encode this, store both noncrossing restrictions, choosing
one cycle in each for the common cycle. Overlay these two
cycles in their cyclic orders allowing coincidences. The rest
of the cycles each have only one kind of mark. Store the slot
counts and locations of marks with two bits per slot, using
canonical starts of marked cycles and recording the alignment
on the common one. These choices cost $O(g)$ bits, including
both choices of noncrossing partitions. This uses only the
two restrictions in (2).


## The remaining bijection

Let $P$ be the successor permutation of the slots. The remaining
unknown is a bijection $i\mapsto u_i$ from $S$ onto the slots
without an $H$ mark. For $i\in B$, write $j(i)$ for the label
at $A_i$. The required equations are
$$
         u_{j(i)}=A_i,\qquad P u_i=u_{\sigma j(i)}.                \tag{3}
$$
Any solution gives $p=u^{-1}Pu$ and $K=p^{-1}\sigma$.
Equations (3) give exactly the specified $\alpha$ locations
and therefore (2).

Take $y_h=1$ on $H$. The group test has letters $y_i$ for
$i\in S$ and one more letter $d$, with precisely the equations
$$
                  d y_i=y_{j(i)}^{-1} y_{\sigma j(i)}
                                      \qquad(i\in B).             \tag{4}
$$
Indeed $a$ in the tree test is $y$, and the $W$ coordinate
is $d$ on $B$. Each other $W$ coordinate is a free singleton
eliminated by its own equation. Substituting $K^{-1}i=j(i)$
gives (4). This is a full group test with no choice of base paths.

## Reconstruction from a partial bijection

Store the positions $u_j$ for $j\in R$. This costs at most
$\binom{|S|}{r}r!$ choices. Also store one bit per $i\in B$
for whether $\sigma j(i)=j(i)$. Such a bit directly gives
$u_i=P^{-1} A_i$ when set.

Call the labels in $H\cup R$ initially known. Set $d$ and
the $y$ of these labels to one in (4). Each row now identifies
two labels, identifies a label with the identity, or is void.
To see this, write $j=j(i)$ and $k=\sigma j$.

* If $j=k$, the row pins $i$. Its position is supplied by the bit.
* If $j\ne k$ and $j$ is initially known, then $j$ is read
  at $A_i$ and $k$ is specified. The edge is $i$ to $k$.
  From either location recover the other by $P u_i=u_k$.
* Otherwise $j\ne k$ and $j$ is outside the initially known
  set. The cover forces $k$ to be initially known. The edge
  is $i$ to $j$. From $u_i$ read $k$ at $P u_i$, compute
  $j=\sigma^{-1}k$ and set $u_j=A_i$. Conversely from $u_j$
  the mark $A_i$ there specifies $i$, and $u_i=P^{-1}u_k$.

The last step works even before knowing which row has this
unknown $j$. Whenever a newly located label $j$ is at a marked
slot, the mark itself names the row to inspect. In particular
the procedure needs no list of edges as additional data.

Every component of the identification graph must reach a
pinned label. Otherwise sending precisely the labels in one
unpinned component to the nonzero element of $C_2$ solves
the original equations nontrivially. Thus starting from the
specified positions and repeatedly applying the rules recovers
all labels on any binary pass. Inconsistent records and
stalled records can be discarded. This proves the first
inequality of (1).

Finally, each component of the graph defining $R$ is a path,
an isolated vertex or a cycle. On a path of $m$ vertices one
can use $\lfloor m/2\rfloor$ labels, and on a cycle of length
$m\ge3$ one can use $\lceil m/2\rceil$. Two opposite arrows
between the same labels need only one endpoint. Thus even
when all of $S$ is active one may use $r\le 2|S|/3$.

[Checks of the cyclic restrictions, the quotient, and reconstruction without the hidden labels](verify_two_star_locations.py)
