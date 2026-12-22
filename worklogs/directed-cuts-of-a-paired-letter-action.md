# Directed cuts of a paired-letter action

Use the [contact permutations](the-contact-permutations-of-a-paired-letter-action.md)
and rightmost-first products. For an action $U$ write
$J(A_i)=B_i$, $J(B_i)=A_i$, $\alpha=[U]_A$, $\beta=[U]_B$,
$a=[JU]_A$, $n=\alpha\beta$, $r=na^{-1}$ and $k=c(JU)-c(a)$.
Brackets take first returns, in each case reindexed on pair names.
Put
$$
    \chi(U)=c(r)+k+c(U)-m_U,
$$
where $m_U$ is the number of pairs. Require full binary rank in
$x_i=z(UA_i),\ y_i+x_i=z(UB_i)$ with $z(A_i)=x_i,z(B_i)=y_i$.
This excludes cycles missing either type. The contact theorem applied
componentwise gives
$$
     \chi(U)=2u-2g,\qquad u=o(U,J),\quad g\ge0,
$$
where $g$ is the defect of the pair $D r_A,J$ with $D=U\alpha_A^{-1}$.
For permutations $P,Q$ on $t$ sites this defect is
$(t+2o(P,Q)-cP-cQ-c(PQ))/2$. We say plane when it vanishes.

Consider a connected passing action and a partition of **whole cycles**
into two nonempty shores, with all $m>0$ crossing pairs directed from
the first shore to the second. That is, the new $A_h$'s are on the
first shore and their $B_h$'s on the second. Delete them, obtaining
hosts $U,V$ with $u,v$ components respectively. We prove the following.

* Both hosts have full binary rank and are plane on every component.
* The group of the gluing is trivial if and only if both hosts have
  trivial group.
* For two connected hosts the number of relative matchings on
  fixed named positions is at most $2m\,4^{2m}$.
* In general a gluing can be recorded up to naming by an **ordered**
  list of the connected marked hosts and $O(m)$ additional bits.
  The ordering is part of the record. Choosing the positions on
  the hosts, including multiplicities, costs $O(m_U+m_V+m)$ bits.

The statement for disconnected hosts concerns actions up to renaming.
It does not charge only exponentially many **labelled** bijections
between indistinguishable components.

## The hosts and the group

Temporarily work with multiplicative group equations. Every run of
erased $A_h$'s before a surviving letter $Y$ has all its $x_h=z(Y)$.
Substitution restores all the old first-shore equations. A run of
erased $B_h$'s after a surviving letter $Z$ on the second shore
can likewise be eliminated from the end, successively replacing
$y_h$ by the next value times $x_h^{-1}$. Each original cycle retains
a letter since both types were present before deletion. Thus the
binary matrix after the eliminations is block triangular with the
two host matrices on its diagonal. Both are invertible. In particular
no host cycle is monochromatic. Killing all first-shore generators gives
the group $G(V)$ as a quotient of the glued group. If $G(U)=1$
then the first-shore equations already kill those generators, so
$G$ of the gluing equals $G(V)$.

Conversely suppose the glued group is trivial. Its dual group is
trivial by the [free-mother transposition](group-labels-on-the-contact-equation-in-the-mother.md).
This reverses the cut. Hence $G(U^*)$ is also trivial by the same
quotient argument. The cycle equality on each host component, proved
below using only binary rank, now gives $G(U)=1$ by transposition
on those components. Here each disconnected presentation is the
free product of its component presentations.

## Contacts at all letters

A contact on $U$ at an arbitrary letter $Y$ specifies inserting
$A_h$ before $Y$. Introduce two dummy indices $I_h,L_h$.
In computing $a$, retain $I_h$ just before $JY$ in $JU$.
In computing $\alpha$, retain $L_h$ just before $Y$ in $U$.
Leave $\beta$ unchanged. Use the insertion order for both lists
at repeated positions. Call the resulting permutations
$\widetilde a,\widetilde\alpha,\widetilde\beta$, extending them by
the identity on omitted sites. Put
$$
   \widetilde r=\widetilde\alpha\widetilde\beta\widetilde a^{-1},
   \qquad R=[\widetilde r]_{I,L}.
$$
Use $M$ to exchange $I_h,L_h$. Let $b_U$ count cycles of $JU$
missing all $A$'s but meeting at least one new $I$. Then
$c(\widetilde r)=c(r)+b_U$. Indeed each ordinary step of $r$ first
reads the new $I$'s in reverse excursion order and then reads the
$L$'s in forward order. The extra cycles read only $I$'s in reverse.

The defect of $R,M$ is at most $g$. First take one position per
letter. The positions before $B_i$ alone give precisely the original
contact pair, identifying $I_{B_i}$ with $A_i$ and $L_{B_i}$ with
$B_i$. Write $R_0$ for its rotation. Adding the positions before
$A_i$ puts $L_{A_i}$ just before $A_i$ in $R_0$. For an excursion
$$
                   B_{i_1},\ldots,B_{i_t}, A_j
$$
of $JU$ with a maximal nonempty string of $B$'s,
the new $I$'s go immediately after $A_j$ in the order
$I_{A_{i_t}},\ldots,I_{A_{i_1}}$. The permutation $R_0J$ has
the consecutive subsequence $A_{i_1},\ldots,A_{i_t},B_j$
since $R_0 J A_i=U B_i$. In its cyclic order, a new slot before
$A_{i_s}$ enters immediately before $A_{i_s}$, and those after
$A_j$ immediately after $B_j$, prior to pairing them.
Thus the inserted pairs are nested, each splitting one cycle.
For a closed all-$B$ excursion the $A_{i_s}$ constitute a whole
$R_0J$ cycle. The reverse $I$ cycle is a separate new vertex.
The first new pair joins the two cycles and every subsequent pair
splits one. These statements follow by initially fixing the new
slots in the exchange and applying the new transpositions one
at a time. Hence the defect does not change. Replacing one position
by several copies makes parallel pairs since the $L$ order is forward
and the $I$ order backward, so also preserves defect. Restriction
to a subset of pairs cannot raise it. To see this, deleting one
edge either joins two product cycles or splits one, and a deletion
separating a component splits a product cycle. Empty rotation cycles
may then be discarded.

On $V$ insert $B_h$ just after $Z$. Use $V_h$ after $Z$ in $JV$
for the extended $a$, and $W_h$ after $Z$ in $V$ for the extended
$\beta$ (retaining $B$ letters). As before write $b_V$ for the
number of newly met hidden cycles. The contact rotation on this
shore is the inverse of the first construction on $V^*=JV^{-1}J$,
pairing $V_h$ with $W_h$. Use the reversed insertion order on the
dual positions before $JZ$. In the dual the first $A$ order is
the old inverse $B$ order and $JV^*=(JV)^{-1}$. Thus the extended
$n,a$ are the inverses of the old extended $n,a$, respectively.
On the retained contacts the products $\widetilde n^{-1}\widetilde a$
and $\widetilde a\widetilde n^{-1}$ have identical first returns.
Indeed these read the same cyclic lists of steps, starting at
opposite phases, and each dummy is fixed by one of the two steps.
The binary matrix of $V^*$ is the transpose of the one for $V$,
up to exchanging types. Also $\chi(V^*)=\chi(V)$. Thus the
second contact pair has defect at most the host defect.

## The circuit calculation

Take the disjoint unions of the two hosts' extended permutations.
Let $\widetilde n=\widetilde\alpha\widetilde\beta$. At a matched
contact $h$ the modifications to the extended permutations are
$$
  \widetilde a'=\widetilde a\prod_h(I_h\,V_h\,h),\qquad
  \widetilde n'=\widetilde n\prod_h(L_h\,h\,W_h).
$$
Here extend old permutations by fixing $h$. At the $JU$ cut the
continuation after $I_h$ becomes the continuation after $V_h$,
through the bypassed $B_h$. The one after $V_h$ now goes through
$A_h$ and continues after $I_h$. This proves the first formula,
including consecutive cuts. For the second, right multiply
$\widetilde\alpha$ by the exchanges of $L_h,h$ and
$\widetilde\beta$ by those of $W_h,h$. The former commute with
$\widetilde\beta$.

Every modified $\widetilde a'$ cycle meeting either kind of dummy
contains a real $A$ letter. It suffices to note that a cycle
entering $V$ via $I_h$ either reaches a real $A$ in $V$ or passes
another $V$ contact, going next to a new $A$. Similarly in
$\widetilde n'$ each $L_h$ reaches $h$ and each $W_h$ goes into
the first host where it reaches a real site or another $L$.
Consequently deletion gives exactly the two new permutations
$a',n'$ and the new hidden count is $k_U+k_V-b_U-b_V$.
Since the two dummy sets are disjoint and fixed by the opposite
factor, the product $\widetilde n'(\widetilde a')^{-1}$ contracts
to $n'(a')^{-1}$ without deleting a cycle.

In the middle of this last product the two three-cycles give
$(L_h\,h\,V_h\,I_h\,W_h)$. Suppress $h$, then cyclically
reorder the remaining factors. On the dummies the first returns of
$\widetilde a^{-1}\widetilde n$ and $\widetilde n\widetilde a^{-1}$
agree by the same opposite-phase observation. Hence the change relative to
$c(\widetilde r)$ is the one caused by multiplying
$\widetilde r$ by $X=\prod_h(L_h\,V_h\,I_h\,W_h)$.
It suffices to count the change on the first return to the
contacts. Transport the rotation on $V$ contacts to the slots of
$R$ by identifying $W_h$ with $I_h$ and $V_h$ with $L_h$,
writing $T$ for this transported rotation. In these coordinates $X$
goes by the identity from the first shore to the second and by $M$
on the way back. Thus the new count there is $c(RMT)$. Cancelling
the two hidden corrections gives the exact formula for the glued
action $P$,
$$
       \chi(P)=\chi(U)+\chi(V)+c(RMT)-cR-cT-m.                  \tag{1}
$$

## Equality and the record

Write $g,h$ for the host defects, $u',v'$ for $o(R,M),o(T,M)$
and $g',h'$ for their defects. Every host component is touched by
connectedness. Put $e=o(R,T,M)$. Make a graph with one vertex
per host component and one per joint orbit of $R,T,M$. Each of
the $u'+v'$ contact components gives an edge from its host to its
joint orbit. The graph is connected since every crossing pair
connects its hosts via its joint orbit. Hence
$$
                    e\le1+u'+v'-u-v .
$$
Put $W=RMT$. The Euler inequality for permutations whose product
is the identity gives
$$
 \begin{aligned}
 4m+2e &\ge c(RM)+cM+c(MT)+c(W^{-1})\\
       &=4m+2+2(u'+v'-u-v)+2(g-g'+h-h')
 \end{aligned}
$$
by (1) and $\chi(P)=2$. In particular equality holds, and the
graph is a tree. For clarity, the Euler inequality on $t$ points
for $s$ factors is $\sum c\le(s-2)t+2e$ on $e$ joint orbits.
Expand each factor into a minimum list of transpositions.
At least $t-e$ transpositions join previously separate components,
hence join cycles in the accumulating product. The same number
of splits is necessary to return to the identity.

To see that the original defects vanish, apply the two-factor
Euler inequality to $RM,T$. Since $M$ can join at most
$cT-v'$ components in addition, we get
$$
 cT+1-v+(u'-u)+(g-g')+h\ \le\ o(RM,T)
       \ \le\ e+cT-v'.
$$
The first inequality follows by substituting (1) into
$c(RM)+cT+cW\le 2m+2o(RM,T)$. This forces $h=0$.
Using $R,MT$ instead gives $g=0$.

For connected hosts, $o(RM,T)\le cT$ now gives $u'=1$,
and symmetrically $v'=1$. There is equality for $R,MT$
with $o(R,MT)=cR$. Consequently
$cW+c(MT)=2m+cR$, or $|W|+|W^{-1}R|=|R|$
in transposition length. Thus $W$ is a noncrossing prefix of
$R$ with at most $4^{2m}$ possibilities. Then $T=MR^{-1}W$ is
known on the fixed slots. Identifying it with the actual contacts
of the second host requires an isomorphism of transitive pairs
$T,M$, determined by one image. This proves the labelled bound.

In general each joint orbit of the tuple
$(RM,M,MT,W^{-1})$ costs exponentially many choices in its size
up to naming, by equality. Here is a direct code. On an orbit with
$t$ sites write the four factors as $s_j$. Make a permutation $F$
on $4t$ slots $(i,j)$ acting by $s_j$ in layer $j$, and $H$
advancing the layer at each $i$, in the order giving the identity
product. Then $F,H$ are transitive and $cF+cH+c(FH)=4t+2$.
Such a pair has an exponential code. Choose a tree in the bipartite
graph of its cycles, with slots as edges, and retain its slots.
The cyclically ordered tree is encoded by an ordinary rooted
ordered tree and one choice of vertex type. On a tree the product
has one cycle, by removing leaves. On restoring non-tree slots
one at a time its cycle count must increase by one each time, since
each new edge splits or joins product cycles and the final count
is maximal. Equivalently, in the cyclic order around the tree, the
two ends of each omitted edge form a noncrossing matching of
the omitted ends. Indeed the order is the alternating walk around
the tree, with omitted ends inserted at their original positions.
Pairing the two ends switches the two continuations. Two alternating
pairs, installed first, could not both split. The counts of omitted
ends in the tree gaps and the noncrossing matching therefore cost
$O(t)$ bits. This recovers both permutations. Colouring the four
layers costs $O(t)$ more and recovers the tuple.

Root the component tree above and record the connected marked hosts
and the anonymous tuples at its vertices. Order the incident edges
at each vertex by its contact components, using any canonical
representative of that vertex's data. Recording the parent edge in
this order costs $O(1)$ bits per incident edge in total, and a
rooted ordered tree costs linearly many bits. At each tree edge the
two connected contact pairs are identified by one image, costing
at most the number of slots on that edge in bits. These sum to
$4m$. The resulting identifications recover every crossing pair,
as required.

[Direct verification](verify_directed_contacts.py)
