# A common forest for the three flag permutation pairs

Use left permutations and write $P\le L$ for the prefix order in transposition length. For $P,Q$ on the same names, compatibility means that $\langle P,Q\rangle$ is transitive and $c(P)+c(Q)+c(P^{-1}Q)=n+2$. We work with the coset permutations of $\Gamma=A_4*_{C_3}S_3$.

## A universal count on one fixed tree

Set $n=12N$. Choose three permutations $X_A,X_B,X_C$ with
$$
           |X_A|+|X_B|+|X_C|=n-1,\qquad
           X_A X_B X_C=(0\,1\,\ldots\,n-1).                     \tag{1}
$$
Here $|P|=n-c(P)$. Thus shortest transposition lists for the three permutations together form a tree. The three permutations can be specified in $O(n)$ bits, since each is a prefix of the displayed full cycle.

With this triple fixed, vary $A,B,C$. Require each pair compatible. Require three full cycles $L_A,L_B,L_C$ given by
$$
       L_A=A X_A,\quad L_B=B X_B,\quad L_C=C X_C,
$$
with
$$
    A,C\le L_A,\qquad B,A\le L_B,\qquad C,B\le L_C.              \tag{2}
$$
The group test has one generator per cycle of $A,B,C$, indexed by containing site, and is
$$
        \langle a,b,c\mid a_0=b_0=1,\quad
                    a_i b_i c_i=1\ (0\le i<n)\rangle=1.          \tag{3}
$$
Let $F_n$ be the maximum number of passing named triples for any fixed (1).

**Theorem.** For an absolute $K$ and the one-vertex input count $g_N$,
$$
              g_N\le K^n F_n,\qquad F_n\le K^n S_{2n}.           \tag{4}
$$
The [one-vertex reduction](../sphere-reduction.md#starting-from-generalized-face-pairings) therefore makes unbounded $\log F_{12N}/N$ equivalent to the unrestricted superexponential lower bound. There is a version with $V$ tree components before the one-vertex restriction.

The proof supplies (1) for **every** one-vertex input. With $X_A,X_B,X_C$ fixed one can vary just the three full cycles in (2), recovering $A=L_A X_A^{-1}$ and similarly for the other two. For the inputs used below $|X_A|=2N$, $|X_B|=5N$, $|X_C|=5N-1$.

## The two simultaneous choices

Start with the [rank flag permutations](pure-triple-origamis-encode-sphere-triangulations.md) $A,B,C$ after contracting rank zero. They have cycle lengths three, two, two. Work first with disconnected pairs. For each of
$$
                   (P,Q)=(A,C),\ (B,A),\ (C,B)
$$
use the cyclic lists of $D=P^{-1}Q$. A chord in a list can be read as an edge on the $n$ sites or as an edge between the two containing $P$-cycles in its own family. Use disjoint vertex names in the three families. We will select chords so that

* on the sites they form a spanning tree for each original vertex,
* on the cycles they form one spanning tree per $\langle P,Q\rangle$ orbit,
* the chords in any one $D$-cycle are noncrossing.

The required total sizes agree. With $V$ original vertices the counts on the cycle side are respectively
$$
       4N-2N,\quad 6N-N,\quad 6N-(N+V).
$$

The orbits in the three subtractions are the faces, tetrahedra and edges. The last count uses the Euler equality. On the sites the $D$ moves keep the initial rank-zero vertex and connect the flags there. The required size is $n-V$ in either reading.

## A rank certificate with different endpoints allowed provisionally

For an individual $D$-cycle allow **any** linear operator from real functions on its sites to weights on those sites that kills constants and has output of sum zero. Sum the output weights into the corresponding $P$-cycles. Add these operators over the lists, keeping the three output families separate.

It suffices to get rank $n-V$. Indeed each local operator is a sum of outer products of a projected chord vector with a site chord vector in that same list. Use differences from a chosen site as bases. By Cauchy–Binet a nonzero minor of order $n-V$ selects that many summands with independent vectors in each reading. Incidence vectors are independent exactly for forests. The counts above show these forests have the required components. The two selected sets may so far have different chords in a list but their numbers there agree.

### Matching the endpoints without crossings

Process each list once. Remove its $k$ selected chords from each forest. On the sites of the list mark the two partitions given by the remaining components, one in each reading. Both have at least $k+1$ classes. We need $k$ common chords independent for both partitions.

If $k>0$ and cyclic neighbours differ in both labels, join them. Identify their two classes in each partition and contract the neighbouring pair in the list. Otherwise ignore repeated consecutive label pairs. Every remaining step changes just one label, and both kinds of steps occur. Take two consecutive changes of different kinds. Their endpoints differ in both labels. Join those endpoints across the intervening run. Every intermediate site carries in each partition a label of one of the endpoints. Delete the interior of this arc and contract the joined endpoints after identifying their classes.

In both cases keep the first endpoint as representative. Both class counts drop by exactly one. Recurse for $k-1$, attaching later edges at the retained sites. The deleted arc is never crossed. Independence lifts under contraction in both forests. This proves the simultaneous selection once the rank has been established.

## The rank calculation at the flag action

Write a positive flag as $(v,w,x,y)$ in a named tetrahedron. It is indexed within that tetrahedron by its first two entries. The three arrows are
$$
 A(v,w,x,y)=(x,v,w,y),\quad B(v,w,x,y)=(w,v,y,x),\quad
 C(v,w,x,y)=(w,v,x,y')
$$
using the face identification in the last formula. Letters at different corners of one tetrahedron are kept separate even for one-vertex inputs. Write $g_{vw}$ for a site coordinate.

On the $A$ and $C$ output families use the rows
$$
        \sum_{i\in U}(g_i-g_{Ci})\quad(U\text{ an }A\text{-cycle}),
\qquad \sum_{i\in W}(g_i-g_{Bi})\quad(W\text{ a }C\text{-cycle}).
$$
These have the required local form. For either pair $(P,Q)$ here, $Q$ is involutive. With $[i]$ its containing $P$-cycle, the column at $i$ is $e_{[i]}-e_{[Qi]}=e_{[i]}-e_{[Di]}$.

For the $B$ family, the $B^{-1}A$ triples are the three flags with fixed $v$ in one tetrahedron. On each triple define $T$ by $(Tz)_w=z_x-z_y$ in the positive order $(v,w,x,y)$. It is skew-symmetric and invertible on the sum-zero subspace. Use the local operator
$$
                        T(I+tT)^{-1}
$$
for real $t\ne0$. Denote the output by $f_{vw}$. Its $B$ row is $f_{vw}+f_{wv}$.

The kernel of these six $B$ rows in a tetrahedron is exactly
$$
          g_{vw}=a_v+b_w+t(b_x-b_y),\qquad \sum_z b_z=0.         \tag{5}
$$
Indeed the output must be skew in $v,w$ and sum to zero at each $v$. These are the circulations on $K_4$, of dimension three. Every $f_{vw}=b_x-b_y$ is such a circulation, and the kernel of this parametrization consists of constant $b$. The local operator applied to (5) gives exactly this $f$, and the remaining freedom is the constant $a_v$ on each triple. This also proves uniqueness of the normalized parameters, including at $t=0$.

Use primes for the parameters across the face opposite $y$, and put $d=a-b$. The $C$ row at $(v,w,x,y)$ now says
$$
   (d_v-d'_v)-(d_w-d'_w)+2t(b_x+b'_x-b_y-b'_{y'})=0.           \tag{6}
$$
Summing over the three cyclic orders of $(v,w,x)$ gives $-8t(b_y+b'_{y'})=0$. Therefore
$$
                            b_y+b'_{y'}=0.                     \tag{7}
$$
The $A$ row on that face sums (5) over those same three orders and subtracts the sum on the other side. The sum before subtraction is $\sum_{z\in F} d_z-(2+4t)b_y$ for $F=\{v,w,x\}$. Thus
$$
                    \sum_{z\in F}(d_z-d'_z)=(4+8t)b_y.         \tag{8}
$$

Suppose there were extra kernel vectors for arbitrarily small nonzero $t$. Take them orthogonal to the $V$ independent indicators of original vertices (using the first flag entry), which are always in the kernel. Normalize the combined parameter vector $(a,b)$ to norm one and take a convergent subsequence as $t\to0$. In the limit (7) still holds and (6),(8) give
$$
                       d_z-d'_z=\tfrac43 b_y
                                 \qquad(z\in F).               \tag{9}
$$
View $b_y$ as a weight on the arrow crossing the named face from its tetrahedron. It changes sign on reversing the arrow by (7). Around every edge return its sum is zero by (9), telescoping the average of the two endpoint values of $d$. These are the normal generators of the sphere input after basing the dual-graph returns. Equivalently the [edge-return test of the mother](mother-group-permutation-coordinates.md) implies that an additive weight vanishing on these returns vanishes on every closed walk. Consequently $b$ is a difference of tetrahedron potentials. Its sum at every tetrahedron is zero by the normalization in (5). Such a potential is constant by the maximum principle on the connected graph. Thus $b=0$.

Now $d$ agrees across every face at each of its corners, so $g_{vw}=a_v$ is constant for each original vertex. Orthogonality makes $g=0$, contradicting uniqueness in (5) and unit parameter norm. This proves the rank $n-V$ for all sufficiently small nonzero $t$. Only vanishing real first homology was needed for this rank argument.

## Turning the forest into prefixes

For each $P$ use the selected chords in each $P^{-1}Q$ list. They give a noncrossing partition into their connected components, since a pair of alternating components would force two paths to cross. Cycle each part in the inherited order, getting $X_P\le P^{-1}Q$. The components are unaltered by using any shortest transposition list for these new cycles. In particular its projected edges still give the spanning trees on $P$-cycles, by connectivity and the count of edges. Hence $L_P=P X_P$ has one full cycle on each pair orbit, and $P\le L_P$. Also $Q\le L_P$ by the pair equality
$$
             |P^{-1}Q|=(c(P)-o)+(c(Q)-o),\qquad
                         o=\#\mathrm{Orb}(P,Q).
$$
Indeed $|X_P|=c(P)-o$, so $|L_P^{-1}Q|=c(Q)-o$. On the sites all three shortest lists together still give a forest with one tree per original vertex. For $V=1$ relabel the product in (1) in its cyclic order.

## Joining the pairs while keeping every $X_P$

Suppose $\langle A,C\rangle$ has several orbits. There are two sites $p,q$ in different such orbits and in the same cycle of $A L_B^{-1}$. Otherwise $A L_B^{-1}$, hence also $L_B$, preserves each of the orbits. As $L_B$ cycles each $AB$ orbit, $B$ would preserve every $AC$ orbit, contradicting joint transitivity.

Put $\theta=(p\,q)$. Change $A$ to $\theta A$ and $L_A$ to $\theta L_A$, keeping $X_A$ fixed. This joins two $AC$ orbits. The cycles of $A$ and of $AC^{-1}$ each lose one, preserving the pair equality. The new $L_A$ cycles the enlarged orbit and stays above both rows, since one joined two previously disjoint cycles.

Within $AB$ the transposition splits one cycle of $A L_B^{-1}$, so $\theta A\le L_B$ and $L_B=B X_B$ is unchanged. No pair orbit splits since the partition into $A$ cycles only coarsens. The $AB$ equality follows from the common upper cycle on each orbit. Indeed the triangle inequality through that cycle gives $|A^{-1}B|\le c(A)+c(B)-2o$, and the permutation Euler inequality gives the reverse. Nothing changes on $BC$.

For the [three-partition presentation](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md), the two merged $A$ letters are edges with the same $AB$ end but distinct $AC$ ends. Put both in a spanning tree. Its image after identifying these edges is still a spanning tree, and exactly the same words remain after erasing tree edges. This preserves the entire group.

Repeat, using the cyclic versions as well, until all pairs are connected. The three permutations $X_P$ never change. Thus the final data satisfy (1)–(3) for $V=1$.

## Counting

At most $4^{3n}$ triples satisfy (1) by the noncrossing count, since any one of the three factors may be moved to the front of a shortest factorization without changing that factor. Each original row is a prefix of the corresponding final row because every change joins two cycles by a transposition. Thus a further $4^{3n}$ choices recover the original flag action in the chosen names. Its simultaneous conjugacy class determines the input. In particular $g_N\le4^{6n} F_n$.

Conversely the [direct three-row action](native-sphere-tables-from-three-set-partitions.md) recovers $A,B,C$ from the unmarked output up to simultaneous conjugation with at most 48 readings. In any such reading each $X_P$ is a prefix of $P^{-1}Q$ by (2) and compatibility. Thus at most $4^{3n}$ choices recover them.

At most $n$ choices identify the resulting product with the prescribed cycle in (1). This proves $F_n\le48n\,4^{3n}S_{2n}$ and finishes (4).

## The tree version of the two-block action

The [interval construction](interval-differences-for-a-conjugated-matching.md) can use all of these inputs before any joins. This keeps both opposite comparisons fixed-point-free involutions. On three copies of the $n$ sites set
$$
  v=(A,B,C),\quad X=(X_A,X_B,X_C),\quad
  \phi=\prod_i(a_i\,b_i\,c_i),\quad w=\phi v\phi^{-1},\quad
  Z=v^{-1},\quad Y=\phi^{-1},\quad L=vX.
$$
Here $a_i,b_i,c_i$ denote copies, not group generators. In each $\langle v,w\rangle$ orbit $K$, $L$ is a full cycle above $v,w$. Each $(X,\phi)$ incidence graph is a tree by the simultaneous forest on sites, since the $\phi$ cycles identify the three copies of each site.

Use new rows $\mathcal A=(L,Z)$, $\mathcal B=J\mathcal A$, $\mathcal C(+i)=-Ri$, $\mathcal C(-i)=+R^{-1}i$ with $J$ the block exchange and $R=v\phi^{-1}$. The earlier cycle calculations apply component by component. For $\mathcal A,\mathcal B$ the plus orbits are generated by $v,X$, and for $\mathcal A,\mathcal C$ by $L,w$. In each case they are exactly the $K$ above. For $\mathcal B,\mathcal C$ the plus orbits are generated by $X,\phi$. The new table is connected, since on the plus block the group contains $v,R$, hence also $\phi$.

In the three-partition graph first contract the positive $\mathcal A$ letters. They join the two copies of each $K$. A negative $\mathcal A$ letter $u_j$ runs from $K(\phi j)$ to $K(j)$, since $R^{-1}j=\phi v^{-1}j$. These are the old edges with orientations reversed. The $\mathcal B$ letters $d_j$ correspond to the $X$ cycles, and the matched equations are
$$
                             d_{\phi j}=u_j d_j .
$$
In each $(X,\phi)$ tree take one $d$ edge to attach that $\mathcal B,\mathcal C$ vertex, setting that $d$ to one. Starting at that root, every $\phi$ triple determines two further $d$ values and gives $u_{\phi^2j}u_{\phi j}u_j=1$. There are no more constraints on the $d$ values since this is a tree. Taking inverses recovers the old triangle words for the letters $u_j^{-1}$. Complete the spanning tree with any old spanning tree. Thus the full group agrees. The [componentwise three-row identity](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md) gives the sphere action.

This version has $12n=144N$ tetrahedra and bounded reading cost. The sign partition is determined up to exchange since the first row preserves signs and the others reverse them. With $J=\mathcal A\mathcal B^{-1}$ identify both copies. Read $Z$ on the negative block and $R$ from $\mathcal C$. Recover $v=Z^{-1}$ and $\phi^{-1}=ZR$. The three types are constant under $v$ and advance by one under $\phi$. Transitivity gives at most three choices. Collapse the triples and read back the three original flag rows. Together with the 48 colour and shore readings this costs at most 288.

[Verifier for the forests, joins and two-block inverse](verify_common_flag_forest.py)

[Independent check of the interpolation matrix](verify_flag_interpolation_rank.py)
