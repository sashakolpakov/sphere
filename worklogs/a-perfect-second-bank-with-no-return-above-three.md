# A perfect second bank with no return above three

Use rightmost-first composition and the data $D,h_0,h_1,p_0,p_1$
of the [full numerical cycle](a-full-numerical-cycle-for-two-positive-lists.md).
For $k\ge1$ put
$$
               m=3k+1,\qquad n=4m-3=12k+1,\qquad d=4n .
$$
Count passing $A$ at these fixed data, now requiring
$$
      A:1^2\,2^n\,3^{8k},\qquad B=AD^{-1}:2^{2n}.
$$
Take both combined pages $E=h_0 Dp_0D^{-1}$ and
$F=h_1 Dp_1D^{-1}$ to be perfect matchings whose factors have
disjoint supports. Require the star of the
[perfect second bank](a-perfect-involution-on-the-second-bank-of-the-full-cycle.md). The alternating
polygons of $h,B$ may be required to have sizes
$$
                         4^{3k}\,8^1\,32^1\,36^{k-1}.
$$
With $I_k^{3,2}$ the maximum over fixed data and $J_k^{\rm cub}$
the simultaneous class count of the
[two cubic generators](two-cubic-generators-with-one-fixed-site-each.md),
$$
       J_k^{\rm cub}\le 2^{3d} I_k^{3,2},
                 \qquad I_k^{3,2}\le 1152d S_{48d}.
$$
In particular these restrictions retain the unrestricted growth
problem. The second inequality is the full numerical cycle bound.

## Parallel arrows giving a tree after a simultaneous split

Let $u,v$ be the two cubic generators, of type $3^k1$ on $m$
names. In the connected plane difference pair $u,v^{-1}uv$
take two copies of the $u$ cycles as vertices. Each site $t$
is an arrow with positive slot $t$ and negative slot $vt$.
The cyclic orders are $u$ on the positive shore and $u^{-1}$
on the negative shore. The order through both ends has first
return $uv^{-1}u^{-1}v$ on positive slots.

Connect two distinct arrows whenever their slots are consecutive
at a common vertex, remembering a witnessing corner. This graph
is connected, because the cyclic neighbours at each vertex
connect its incident arrows. Root any spanning tree of the
arrows at the unique fixed slot $o$ of $u$.

For each child arrow $t$ with parent $s$, add three names
$\alpha_t,\beta_t,\gamma_t$, extending $v$ to $V$ by the disjoint
triples
$$
                  (\alpha_t\ \beta_t\ \gamma_t).
$$
Keep each $\gamma_t$ fixed in the new name permutation $U$.
Insert $\alpha_t$ beside $t$ in the old $u$ order and $\beta_t$
beside $vt$ in the same old order, on the following side.

* At the common corner insert the new incidence of $t$ between
  the slots of $t$ and $s$. Thus the new incidence is $\alpha_t$
  if the corner is positive and $\beta_t$ if negative.
* At the opposite end insert the other incidence on the **same**
  side of its old slot in the $u$ order, before at both or after
  at both. Since the negative rotation is reversed, this gives
  opposite sides in the two vertex rotations. At a singleton
  the two sides use the same cyclic gap, with before and after
  positions understood separately.

This inserts an arrow $\alpha_t\to\beta_t$ parallel to the
old arrow $t\to vt$. The other two arrows of the new triple
end at, or start from, the private singleton $\gamma_t$.
All are interpreted in the incidence graph of $U,V^{-1}UV$.
In particular, the extra occurrence of $\alpha_t$ at the negative
shore and that of $\beta_t$ at the positive shore are leaf
contacts.

Specify an attachment of each inserted incidence to an old slot
in its $u$ cycle. At the common corner attach to the **parent**
slot. At the opposite end attach to the old slot of the child.
Within each gap $i\to ui$ merge the positive insertions
$\alpha$ and negative insertions $\beta$ so that all attached to
$i$ precede all attached to $ui$. This can always be done.
Indeed, on each shore separately, in the $u$ order there are
at most two insertions in the gap, first the parallel of the
arrow at $i$, then that of the arrow at $ui$. A violation
would require both to attach to the other slot, making each
arrow the parent of the other. At a singleton all insertions
attach to its unique slot. Merge the two sorted lists preserving
their respective orders, including the before and after sides
at a singleton.

For the plane check first omit the leaves. Each parallel copy
is next to its original in both rotations, on opposite sides.
It adds one incidence and one cycle of the difference product.
Indeed for an old incidence $t$ a new incidence $e$ inserted
after $t$ in both unreversed shore orders $p,q$ is fixed by
$q^{-1}p$ on the old $t$ position, with $e$ replacing $t$ in
the remaining product. For insertion before both, $e$ itself
is fixed and the product on old sites is unchanged. This
argument works successively since each arrow has at most one
parallel. Reinsert the leaves at the indicated places. Each
adds one vertex and one incidence, leaving the difference cycle
count unchanged by first return. Thus $U,W=V^{-1}UV$ are
transitive together and
$$
                   c(U)+c(W)+c(UW^{-1})=n+2.
$$

Let $P$ cycle each old slot together with its attached insertions
in $U$ order, fixing all $\gamma_t$. These are consecutive blocks
of $U$, so $P\le U$ in transposition length. Put
$$
                   Q=V^{-1}P^{-1}V\le W^{-1}.
$$
The graph on $P$ cycles and their copies with arrows $i\to Vi$
is now a tree. Its $m$ old arrows are disjoint edges, since
there is exactly one old slot per nonprivate block. The parallel
arrows join these edges according to the chosen spanning tree,
by the attachments at the two ends. The other $2(m-1)$ arrows
add leaves. Thus $PQ$ is full and $|P|+|Q|=n-1$. For example
expand the $Q$ cycles into trees of transpositions. On contracting
the $P$ vertices, these transpositions join their cycles by a
tree and hence join at every step.

The positive $V$ words on the $U$ cycles give exactly the old
presentation up to elimination. Each new triple solves for the
letter of $\gamma_t$, appearing nowhere else, and the old words
stay unchanged. The expanded length of an old $u$ cycle $C$ is
$$
               3|C|-{\bf1}_{o\in C}-{\bf1}_{vo\in C}.
$$
Indeed every old arrow except the root gives one insertion at
each end. Since $vo\ne o$ by connectivity and $m>1$, the old
cycles now have lengths $2,8,9^{k-1}$. All and only the new
$\gamma_t$ are fixed by $U$.

## Four sites per expanded name

Use sites $a_i,b_i,c_i,d_i$ for each expanded name $i$. Set
$$
\begin{aligned}
 &D a_i=c_i,\quad D c_i=b_{Qi},\quad D b_i=d_i,\quad D d_i=a_{Pi},\\
 &B=\prod_i(c_i\ a_{Vi})(b_i\ d_{Vi}), \qquad A=B D,\\
 &E=\prod_i(d_i\ a_{Ui})(c_i\ b_{W^{-1}i}),\qquad
 F=\prod_i(d_i\ a_i)(c_i\ b_i).
\end{aligned}
$$
Then $D^4a_i=a_{PQi}$ gives a full order. The matching $B$
centralizes both $E,F$ and interchanges their $a,d$ and $b,c$
parts. Both $E,F$ are noncrossing, since
$$
\begin{aligned}
 c(DE)&=c(PU^{-1})+c(QW)+c(UW^{-1})=2n+1,\\
 c(DF)&=c(P)+c(Q)+n=2n+1.
\end{aligned}
$$
Use $h_0$ equal to $E$ on $a,d$ and $h_1$ equal to $F$ on
$b,c$, fixing other sites. Set $p_j=A^{-1}h_j A$. Then
$D p_j D^{-1}=Bh_jB$ is the remaining part of its combined
page. Cycling the factors gives $c(p_j h_j D)=2n+1$ as required.
For the star, $ED,FE$ act transitively on $a,b$ by $U,W$ and
the exchanges between those lists. On $c$ they preserve each
$W$ cycle, and on $d$ every $U$ cycle, since $Q\le W^{-1}$
and $P\le U$. Each such cycle is a leaf.

The odd $A$ cycles are those of $V$ on $a$ and $V^{-1}$ on
$b$. All other cycles are the transpositions
$(d_i\ c_{V^{-1}Pi})$, using $V Q=P^{-1}V$. As in the
perfect second bank calculation the $B$ words on the $h$ pairs
give freely
$$
      x_{a_i}=x_{d_i}=z_i,\qquad x_{b_i}=x_{c_i}=z_{Vi}^{-1}
$$
with $z$ constant on $U$ cycles. The $h,B$ polygons have four
times the sizes of these cycles. The new transposition words
are $z_i z_{Pi}^{-1}=1$, already true. The other words are
precisely the $V$ words and their inverses up to cyclic shifts.
This proves the group assertion.

Finally recover $a$ as the odd $A$ cycles in the support of
$h_0$, then $c_i=D a_i$, $b_i=h c_i$, $d_i=D b_i$. Read
$U,V$ by $h d_i=a_{Ui}$ and $A a_i=a_{Vi}$. Delete the
$V$ triples meeting $\operatorname{Fix}(U)$, restricting $V$
and taking first returns of $U$. This gives $u,v$ up to names
with no record of the tree or of the corner choices. Once
$D$ is numerical, the two noncrossing matchings cost at most
$2^{2d}$ possibilities and their submatchings $h_j$ cost
at most $2^d$. They determine the $p_j$. This proves the bound.

[Checks of the parallel construction, words and inverse](verify_positive_three_two.py)

## Two fixed near-matchings on a path

There is a further universal form just on the names, before
using the four sites. Set $N=2n-1=24k+1$. On $0,\dots,N-1$
fix
$$
 p=(1\ 2)(3\ 4)\cdots(N-2\ N-1),\qquad
 q=(0\ 1)(2\ 3)\cdots(N-3\ N-2).
$$
Count $v_*$ with the following requirements at fixed $u_*,w_*$
and a fixed even site $e$.

* $u_*,w_*$ form a transitive plane difference pair,
  $p\le u_*$ and $q\le w_*^{-1}$.
* $v_*$ has type $3^{8k}1$, fixes $e$, preserves parity, and
  $v_*^{-1}p v_*=q$, $v_*^{-1}u_*v_*=w_*$.
* The positive $v_*$ words on $u_*$ cycles give the trivial
  group.

For the maximum $R_k$ over fixed coefficients,
$$
               J_k^{\rm cub}\le 2^{O(N)} R_k,
                   \qquad R_k\le576 S_{24N}.
$$
The second bound follows from the
[positive return mother](free-mother-actions-with-one-list-of-positive-returns.md).
A renaming at these fixed data must centralize $u_*,w_*$
and fix $e$, so is the identity. For the first bound, there
are exponentially many choices of $u_*,w_*$ up to simultaneous
conjugacy by the connected plane condition. For example split
a spanning tree off their incidence graph. Record the ordered
tree, the slots for nontree ends and a noncrossing matching
of those ends in tree contour order. The last matching is
noncrossing since contracting the tree preserves the face
count, giving the maximal split count on a single order.
Each of the two prefixes costs at most $4^N$ choices by
noncrossing on individual cycles. The ordered pair of prefixes
determines the numerical naming by following the path from
the fixed site of $p$. Recording $e$ costs at most $N$ choices.

To construct the path use the $n$ names with $U,V,P,Q,W$ above.
Let $j$ be the fixed point of $V$. Double each slot $i$ as
$i,i'$ in the order of $U$, except for $j$, which stays
single. Use $v_*$ acting by $V$ on the unprimed and by its
restriction on the primed names. Let $u_*$ be the doubled
order and $w_*=v_*^{-1}u_*v_*$. This replaces every incidence
but one in the plane pair by parallel copies and preserves
connectivity and planarity. The nonpin words have simply
been repeated and the pin stays once.

Match $i'$ to $Pi$ for $i\ne j$, fixing $Pj$. This is a prefix
of $u_*$ since $P\le U$. Indeed before omitting $j'$ the product
of this matching with the doubled rotation has
$c(P)+c(P^{-1}U)=n+c(U)$ cycles by restriction to each parity.
Thus all transpositions split, and omitting one transposition
and its primed endpoint preserves noncrossing. Its conjugate
by $v_*^{-1}$ matches $i'$ to $Q^{-1}i$, fixing $Q^{-1}j$.
Being a matching it is a prefix of both $w_*$ and $w_*^{-1}$.
Before omission the two matchings together form a single
alternating polygon, since their product on the unprimed
sites is $PQ$, full. Omitting $j'$ gives a path with the
unprimed sites as the larger parity class. Name this path
starting at the fixed site of the first matching, giving
exactly $p,q$ and $e$ as claimed. Recover $U,V$ by first
returns of $u_*,v_*$ to the even sites. The inverse above
now recovers the original cubic pair.

In this last test write $a$ for the action on the even sites
$2i$, $0\le i<n$, and $b$ for the action on the odd sites
$2i+1$, $0\le i<n-1$, artificially setting $b(n-1)=n-1$.
The matching conjugation is simply
$$
                     a=S b,\qquad S=(0\ 1\ \cdots\ n-1).
$$
Indeed $a(i)=b(i)+1$ for $0\le i<n-1$ and $a(n-1)=0$.
Thus the variable is equivalently a factorization of the one
fixed order as $ab^{-1}$ with both factors of type $3^{4k}1$,
still subject to the other conjugation and group tests.
