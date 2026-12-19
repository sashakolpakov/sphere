# Arbitrary guest contacts in a four-return splice

Use the [splice theorem](splicing-common-first-returns-in-the-mother.md)
with permutations acting rightmost first. Write $c(p)$ for the number
of cycles, $\ell(p)=r-c(p)$ on $r$ symbols and $p\le q$ if
$\ell(p)+\ell(p^{-1}q)=\ell(q)$. Equivalently the cycles of $p$
partition each cycle of $q$ noncrossingly and follow its order.
Indeed a minimal path from $q$ to the identity by transpositions
only splits cycles, and every such noncrossing subdivision can be
obtained by splitting off consecutive subintervals.

Let $H,J$ be passing actions on disjoint sets, called host and guest.
As usual $D=AY$. Choose $r\ge1$ sites $h_i$ in the host lying on a
common $D$ and a common $DX$ cycle, in their cyclic order
$C=(0,\ldots,r-1)$. Choose **any** distinct sites $j_i$ of the guest.
Take disjoint unions of the matchings $X,Y$ and left multiply the
disjoint union of the $A$ permutations by
$$
              W h_i=j_i,\qquad W j_i=h_{C^{-1}i},
$$
fixing all other sites. This same multiplier acts on all four
permutations $A,AX,D,DX$.

For $U=A,AX$ take its first returns to the selected sites in each
action, written on the indices $i$. Denote them by $P_U$ for the
host and $Q_U$ for the guest. Put
$$
                        K_U=C P_U^{-1}.
$$
Then the output passes exactly when
$$
                       K_A\le Q_A,\qquad K_{AX}\le Q_{AX}.       \tag{1}
$$
The signed group test succeeds for **every** assignment of the guest
sites. Only the cycle counts require (1).

For example on $0,1,2,3$ take $X=(0\,1)(2\,3)$,
$Y=(0\,3)(1\,2)$, $A=(0\,1\,2\,3)$ on the host. On the guest use
$AX,X,XYX$ as its three permutations. Both pass with transitive
matching pairs. Take contacts $1,3$ on each. Then $P_A=C$,
$P_{AX}=1$, $Q_A=1$, $Q_{AX}=C$. The guest contacts lie on
different $A$ cycles.

## The signed calculation

The square system is unchanged up to inverting the unknowns if one
starts with $D$ and replaces $A$ by $DY$. Indeed the inverse-label
row $z_s^{-1}z_{Ds}z_{Ys}^{-1}z_{As}=1$ is a cyclic version of the
inverse of $z_s z_{As}^{-1}z_{Ys} z_{Ds}^{-1}=1$. The switch
interchanges the two pairs of cycle counts. Denote the unknowns in
the $D$ convention by $z$, constant on $X$ pairs.

In the host make a full cycle $B=X_0 D$ using a tree of $X$ edges.
The cuts just before $X_0 h_i$ give $r$ sectors in order $C$, each
closed under $X$, by the noncrossing argument in the splice theorem
with $A,D$ interchanged. Sector $i$ contains $h_i$ and $X_0 h_i$.
For a solution in the output, put
$$
                 w_s=z_s z_{D' s}^{-1},\qquad D'=W D
$$
on the host sites. These letters have $w_{Ys}=w_s^{-1}$.
Along $B$ within any sector, $w_s=z_s z_{Bs}^{-1}$ except at its
last site. Thus the ordinary linear intervals between paired $x$
slots in the old host order all have product one. Choose the origin at
a cut. Every such interval lies inside a sector and stops before its
last letter. By the [interval lemma](splicing-common-first-returns-in-the-mother.md#an-interval-lemma-over-arbitrary-groups)
all host letters are one.

Consequently $z$ is constant in sector $i$ with value $z_{j_{Ci}}$,
by the last arrow into the next sector. On the guest, an arrow that
used to reach $j_i$ now reaches $h_{C^{-1}i}$, which has the same
value. The remaining system is exactly the old guest system. These
substitutions are reversible, using a pin in the guest. This proves
the group assertion, and binary rank gives all four transitivity
conditions by the [square argument](two-hamilton-cycles-in-the-four-return-mother.md#why-test-3-supplies-the-joint-transitivity-conditions).

## The cycle calculation

For any one of the four permutations write $P,Q$ for the two first
returns. Start at $h_i$ and follow the host to the step that used to
reach $h_{P i}$. It now reaches $j_{P i}$. Following the guest until
the step that used to reach $j_{Q P i}$ gives $h_{C^{-1}Q P i}$.
Thus the total cycle count changes from the disjoint union by
$$
                   c(P C^{-1} Q)-c(P)-c(Q).                    \tag{2}
$$
For $D,DX$ this is $-1$ because $P=C$.

For $A,AX$ respectively, the pairs $(A,D),(AX,DX)$ are connected
plane pairs differing on the right by a matching. For the second pair
that matching is $XYX$. In each pair the two permutations are
noncrossing in a common full order obtained by switching a tree.
Restriction to the marked sites preserves noncrossing. Since the
second permutation induces $C$, this shows $P\le C$, so
$\ell(K)=c(P)-1$ for $K=C P^{-1}$. Therefore (2) is at most $-1$,
with equality exactly when $K\le Q$. The four counts must drop
by four in total. This proves (1).

## Registrations when the host matching pair is transitive

Let $k$ be the number of joint orbits of $(K_A,K_{AX})$. Then
$$
                 k\le \#\operatorname{Orb}_H\langle X,Y\rangle. \tag{3}
$$
For fixed host contacts and a fixed *set* of guest contacts, the
number of labelled registrations satisfying (1) is at most
$$
                              16^r r^k.                         \tag{4}
$$
In particular if the host matching pair is transitive this is
exponential even when the guest contacts are completely unrestricted.
The choices of the two subsets and the cyclic origin on the host
are also exponential.

To prove (3), take binary values $s_i$ constant on joint orbits of
the two $K$ permutations. Then $s_{Ci}=s_{P_U i}$ for both $U$.
Mark a bit $\delta(h_i)=s_i+s_{Ci}$ and give other host sites zero.
The sum of $\delta$ on every $A$ and $AX$ cycle is zero.

There is an $X$-constant binary function $x$ with
$$
                      x_t+x_{At}=\delta(At).
$$
Indeed use a full order $F=A X_T$ from a tree of $X$ edges and
integrate $x_t+x_{Ft}=\delta(Ft)$ along it. For any $X$ pair,
one of $A,AX$ is obtained by switching the successors of a
noncrossing set including that pair on $F$. The interval from
just after one endpoint through the other endpoint is a union of
cycles of that permutation, since the pair can be switched first.
Its bit sum vanishes. Thus $x$ is constant on $X$ pairs and one
can undo the tree switches in the displayed equation.

Give every site of sector $i$ in the earlier $D$ order the value
$z=s_{Ci}$. This also is $X$-constant and
$z_t+z_{Dt}=\delta(Dt)$. Since $D=AY$, these identities give
$(x+z)_{Dt}=x_{Yt}+z_t$. Adding the version at $Yt$ shows
$x+z$ solves the binary square equations, so it is constant.
Thus $z_{Yt}=z_t$. This embeds the $k$-dimensional space of $s$
into the host functions constant on both matchings, proving (3).

For (4), on the guest contacts the images of the two $K$ permutations
must be prefixes of the two actual first returns there.
Each has at most $4^r$ possibilities by the noncrossing partition
count on its cycles. With those images known, one image site
per joint orbit propagates the whole registration, proving (4).

## Where a factorial registration can occur

Transitivity of the guest matching pair alone permits all $r!$
registrations. On sites $a_i,b_i$ let $X$ pair $a_i,b_i$ and let
$R$ cycle the $a_i$ by $C$ while fixing the $b_i$. Take $A=R,Y=X$
on the host, with contacts $a_i$. All four permutations induce
$C$ there, giving $K_A=K_{AX}=1$. On a disjoint copy take $D=R$
and $Y$ pairing $a_i,b_{Ci}$, with $A=DY$. The guest matching pair
is transitive. In both actions the squares force all $X$ labels
equal and the cycle counts are $1,r+1,r+1,1$ in some order.
Every assignment of the guest $a$ sites to the contacts works.
In the resulting action each guest arrow to $j_i$ is subdivided
by the host $a_{C^{-1}i}$, with its private $X,Y$ mate fixed by $A$.
The outputs are all isomorphic.

More generally the host splits exactly along the joint orbits used
in (4). For each such orbit $O$ take the union of the sectors with
$Ci\in O$. This union is closed under $X,Y$, by the proof of (3)
with $s$ the indicator of $O$. In the output, contacts of this union
only touch the guest at indices in $O$. There is no remembered order
of distinct unions along the old host.

Here is a precise decomposition including passage of the separate
pieces. Put $E$ equal to the product of the restrictions of $C$
to the orbits, taking first returns separately on each orbit.
On the host left multiply $A$ by $C^{-1}E$ on the $h$ sites,
leaving other sites untouched. A step of $D$ that used to reach
$h_i$ departs from sector $C^{-1}i$ and now reaches $h_{C^{-1}Ei}$.
Other steps stay inside their sector. Thus the new action preserves
each of the unions just described, as does $A=DY$.

Within each union, $X_0 D$ for the modified $D$ is one full order
of its sectors in their original relative order. Any solution of
the modified square system gives letters on that union and can be
extended by identity letters on all other unions. All the old
linear $X$ intervals in the original full host order have product
one, since they lie inside sectors. The interval lemma kills all
letters. Each modified piece therefore has full binary rank and
passes the group test.

The $D,DX$ cycle counts each increase by $k-1$ since their marked
first returns become $C^{-1}EC$. For $U=A,AX$ the new marked
first return is $C^{-1}E K_U^{-1}C$. As $K_U\le C$, it is also a
prefix of $E$ separately on each orbit. Hence
$$
        c(E K_U^{-1})=k+\ell(K_U)=k+c(P_U)-1 .
$$
All four counts have the same increase, attaining the required
total over the $k$ pieces. The pairwise upper inequalities from
transitivity on each piece now force equality throughout. Each piece
is passing.

Use contacts $\widehat h_i=h_{C^{-1}Ei}$ on these pieces, in the
orders $E$. The marked returns in these names are $E$ for $D,DX$
and $K_U^{-1}E$ for $A,AX$. Thus the new two complementary
permutations are exactly $K_U$ on each orbit. Replacing the arrow
to $\widehat h_i$ by one to $j_i$, and that to $j_i$ by one to
$\widehat h_{E^{-1}i}=h_{C^{-1}i}$, gives the original output.
In particular the pieces can be recorded independently in the
order of the first guest contact in each image orbit. After
recording the two guest prefixes, this needs only one propagation
seed per piece. If their contact counts are $r_a$, the seed cost
is at most $\prod_a r_a\le 2^r$, with no extra factorial ordering
of the pieces.

In particular let $F_m$ count simultaneous classes of passing
actions on $2m$ sites. For **one** splice, take a host of $2m$
sites and a guest of $2n$ sites. Allow all inputs, subsets and
registrations in (1). The number of output classes is at most
$$
              C_0^{m+n} F_n
              \left(\max_{1\le d\le m} F_d^{1/d}\right)^m
$$
for an absolute $C_0$. Indeed an ordered list of piece sizes
$2d_a$ has $\sum_a d_a=m$, with at most $2^{m-1}$ choices for
the composition. Each piece needs one of $F_{d_a}$ records,
a subset of its sites and a cyclic origin. A common order is
then determined by the $D$ permutation. The guest needs one
of $F_n$ records, its subset and two noncrossing prefixes.
All the subset, origin, prefix and propagation costs are
exponential together. The estimate has a cost at each splice
and does not bound the growth of a recursive construction.

[Signed group, first returns, orbital splitting and registration checks](verify_arbitrary_guest_splice.py)
