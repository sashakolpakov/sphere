# A bound by the number of vertices off the two rims

Use the [paired heads](paired-edge-heads-and-cubic-words-in-the-free-mother.md)
test with no hub loops and both off-hub graphs connected. Each off-hub
graph has \(m\) vertices and \(m\) edges and thus a unique cycle, called
its rim. Let \(w\) be the **sum**, in the two graphs, of the numbers of
vertices outside their rims. Assume full binary rank of the trivalent
words. Then

* at most \(O(w)\) old spokes are paired to other spokes,
* the number of systems with this parameter, up to renaming, is at most
  \(C^m m^{O(w)}\).

The same estimate applies on a fixed named connected input. In
particular it is exponential when \(w=O(m/\log m)\). We use
[the wheel calculation](wheel_six.md), rightmost-first products and
the notation \(g,\alpha,\beta,F=g\alpha,\tau=\alpha\beta,F'=F\tau\)
from that calculation. Cases \(m\le2\) cost a constant.

## Local use of the wheel identities

Throughout, an assertion holding *almost everywhere* can have at most
\(O(w)\) exceptional indices. Only fixed numbers of such assertions are
combined. They can be used at a bounded word distance in a fixed
finite list of permutations and their inverses, by taking the union
of the corresponding exceptional sets. Partial maps of bounded fibre
size obey the same rule. For sets, agreement almost everywhere means
symmetric difference of size \(O(w)\).

Write \(U\) for the hub cycle and \(S=U^{-1}\). Apart from \(O(w)\)
vertices in either map, a vertex is on the rim and has just one
spoke. Indeed each vertex on the rim missing its spoke has an attached
nonempty branch outside the rim, and these branches are disjoint.
Label the vertices by the old hub indices using the spokes at regular
vertices, completing arbitrarily. At a regular vertex name the slots
\((A_i,B_i,D_i)\) in cyclic order from the spoke. Almost everywhere the
old edge list is
\[
              (i,A_i),\qquad (B_i,D_{S i}).
\]
To see this, the [one unmarked circuit](wheel_six.md#two-charts-with-a-marked-corner-in-every-cycle-except-one)
must run consistently around the rim. It cannot visit an attached
tree since an off-hub traversal at a trivalent vertex never immediately
reverses an edge. At consecutive regular vertices the edge thus
connects opposite rim slots. First return in \(F\) from the hub slot
\(i\) via \(B_i\) gives the index \(S i\) at the other end of this
edge. The same argument works on the switched side.

Let \(M\) consist of hub indices in mixed quartets (one hub slot), and
let \(T\) consist of the others. With no hub loops, the latter spokes
are paired among themselves by an involution \(t\) without fixed points.
In each such pair the switched spoke from \(i\) goes to the old spoke
end at \(t i\). Thus the switched hub-to-vertex map, except for
\(O(w)\) entries, is
\[
                       L=\pi\oplus t
\]
for a permutation \(\pi\) of \(M\). Indeed the regular switched
vertices receive exactly one switched spoke, the pairs in \(T\)
already give their indicated entries outside the exceptional set,
and the partial injection on \(M\) can be completed. The switched
rim order therefore agrees almost everywhere with \(LSL^{-1}\).

At \(i\in M\), write \(s_i=1\) when \(B_i\) is the switched spoke
and \(s_i=-1\) when \(D_i\) is. Complete arbitrarily at exceptions.
Call the old rim edge from \(i\) to \(b(i)=S^{s_i}i\) selected. Each
mixed letter \(x_j\) on the old spoke \(j\) occurs at the three
vertices
\[
                         j,\quad \pi j,\quad b(\pi j)               \tag{1}
\]
almost everywhere. No edge is selected twice, so if \(b(i)\in M\),
its sign agrees with \(s_i\), apart from the exceptions. Write
\[
 E=\{i\in M:b(i)\in T\},\qquad
 I=\{i\in M:S^{-s_i}i\text{ is not in }M\text{ with sign }s_i\}.
\]
Here \(E\) are the terminals and \(I\) are the starts of constant-sign
runs in \(M\). Every end of such a run is a terminal except at a
double selection, so \(|I|=|E|+O(w)\). For a full constant-sign circle
both sets are empty.

The local identities of [the two-wheel argument](wheel_six.md#allowing-unmixed-pairs)
hold almost everywhere on \(M\):
\[
  L S^{-s_i}L^{-1}i=b(\pi i),\qquad
  s_{\pi i}=(-1)^{[\pi i\in E]}s_i .                              \tag{2}
\]
In fact the old spoke slot at \(i\) becomes the switched rim slot in
direction \(-s_i\), and the slot at the other end of the selected
edge reverses its rim role exactly when at a mixed vertex. In all
calculations below the assertions about particular slots or letters
refer to the actual map where these local rules hold.

## Terminal pairs and their neighbours

Only \(O(w)\) indices can satisfy \(i,\pi i\in E\). For such an index
(2) gives
\[
                      b(\pi i)=L b(\pi^{-1}i).
\]
Hence \(\pi^{-1}i\in E\) and \(L\) here acts by \(t\). Use the rule
backwards four times. At every index where these uses are valid,
\(b(\pi i)=b(\pi^{-3}i)\), since \(t^2=1\). The signs agree, so
\(\pi^4 i=i\). This is a wholly terminal orbit of size at most
four. Where the local rules hold throughout it, assign one to its
mixed letters and zero to all remaining mixed letters and all pairs
of rim edges. At each \(T\) vertex assign its spoke bit to be the
parity of incident selected edges from this orbit. This is constant
on the \(t\)-pairs by the displayed identity. Formula (1) now gives a
nonzero solution, impossible. Only bounded neighbourhoods of the
exceptional set were used.

Put \(K=\pi^{-1}E\), and for \(j\in K\) write
\[
        e_j=\pi j,\quad k_j=\pi^2j,\quad Pj=\pi^3j,\quad
        o_j=b(e_j),\quad d j=S^{s_j}j .
\]
Almost everywhere on \(K\), \(j,k_j\) are nonterminal, \(o_j\in T\)
and \(s_{e_j}=s_{k_j}=-s_j\). Equation (2) at \(e_j\) gives
\[
                        \pi d j=b(k_j).
\]
The two sides have sign \(-s_j\), whereas \(d j\) has sign \(s_j\).
Hence \(d j\in K\), again by (2). This step is injective where it
works, since the sign of its output determines the direction. Thus
it gives a permutation of \(K\) after completion at \(O(w)\) indices.
Use this completion for \(d\) below.

Both \(\pi^{-1}j\) and \(k_j\) are starts almost everywhere.
For the first, (2) at \(j\) gives
\[
                      S^{-s_j}\pi^{-1}j=t o_j.                     \tag{3}
\]
The sign at \(\pi^{-1}j\) is \(s_j\). The old edge from \(t o_j\)
in direction \(s_j\) to this start is **unselected**. In the new
rim the same slot at \(t o_j\) goes to
\(L S^{s_j}o_j=\pi e_j=k_j\). At \(k_j\) this uses the old rim
slot in direction \(s_j\), as the switched spoke there is in direction
\(-s_j\). This second old edge must also be unselected, since it
pairs to the first. So \(k_j\) is a start as well.

Each map to starts is injective and \(|K|=|I|+O(w)\). Therefore
\(\pi^{-1}K\) and \(\pi^2 K\) agree almost everywhere, and \(P\)
acts as a permutation of \(K\) after \(O(w)\) exceptions. We use
this completion from now on. At \(k_j\) denote its unselected edge
by \(R_j\). By (3) and the switched-edge calculation above, \(R_j\)
pairs to the unselected edge at \(\pi^{-1}j=k_{P^{-1}j}\), namely
\(R_{P^{-1}j}\). These edges are distinctly indexed almost
everywhere, since (3) gives a \(T\) vertex at the other end.
Thus \(P^2j=j\) and \(Pj\ne j\) almost everywhere. The pair letter
\(u_j=u_{Pj}\) occurs at
\[
                     k_j,\ k_{Pj},\ t o_j,\ t o_{Pj}.               \tag{4}
\]
Moreover \(s_{Pj}=-s_j\) because \(Pj\in K\) is nonterminal almost
everywhere. Using (2) at \(k_j\) gives
\[
 d Pj = \pi S^{s_j}e_j=\pi k_{d^{-1}j}=P d^{-1}j ,                 \tag{5}
\]
where \(b(k_{d^{-1}j})=e_j\) gives the middle step. In particular
\(P d\) is an involution up to \(O(w)\) exceptions.

## Local binary characters

The sets \(K,\pi K,\pi^2 K\) are pairwise disjoint up to \(O(w)\)
indices. Indeed \(\pi K=E\) meets the other two only at the exceptional
consecutive terminals. Since \(P K=K\) up to exceptions, shifting
the remaining intersection by \(\pi\) gives the same bound.

Suppose \(|K|\) exceeds a sufficiently large absolute multiple of
\(w\). Choose a one- or two-element orbit of \(P d\) away from the
exceptions, and write \(a_j\) for its binary indicator. All the rules
needed below hold within a fixed word radius of this orbit. Formally
one may discard all indices within distance 20 of a failure of any
displayed local rule using \(d,P,\pi,S,t\) and their inverses, extended
by the identity off their respective domains. The number discarded
is still \(O(w)\), and every remaining index has \((P d)^2 j=j\).
In particular
\[
             a_{d^{-1}j}=a_{Pj},\qquad z_j=a_j+a_{Pj}=z_{Pj}.
\]
Assign mixed and unselected pair values by
\[
              x_j=z_j,\qquad x_{e_j}=a_j,\qquad x_{k_j}=a_{Pj},
              \qquad u_j=z_j .
\]
Here and below assign only the indicated nonzero values and put
all unused letters to zero. At a \(T\) spoke pair put the sum of
\(z_j\) over all \(j\) with \(o_j\) on that pair.

At \(j\) the contribution is \(z_j+a_j+a_{d^{-1}j}=0\), since the
mixed letters arriving there in (1) are those from \(k_{Pj}\)
and \(k_{P d^{-1}j}\). At \(e_j\) it is
\(a_j+z_j+a_{d^{-1}j}=0\), using \(b(k_{d^{-1}j})=e_j\).
At \(k_j\) it is \(a_{Pj}+a_j+z_j=0\). At the \(T\) vertices,
(1) sends \(z_j\) to \(o_j\) and (4) sends \(z_j\) to \(t o_j\),
exactly cancelled by the spoke assignment. These are all visits,
counting multiplicities. Since an \(x_{e_j}\) is nonzero, full rank
is contradicted. This proves \(|E|=|K|=O(w)\).

Finally only \(O(w)\) adjacent pairs in the \(S\) order can cross
from \(M\) to \(T\) or conversely, by the bound on starts and
terminals. Almost everywhere on \(T\), old rim edges run inside
\(T\), the spokes switch according to \(t\), and the original and
switched forward slots coincide. The old forward edge at \(i\) is
therefore paired to the old forward edge at
\[
                 r i=S^{-1}t S t i.
\]
Indeed the switched edge goes to the old backward slot at \(t S t i\).
Here \(r^2=1\) locally, and \(t r t=r^{-1}\). If \(|T|\) exceeds a
sufficiently large multiple of \(w\), choose an interior index whose
bounded neighbourhood avoids all exceptions. Its local orbit under
\(r,t\) has at most four elements. Assign one to the forward rim
edges of that orbit. They are closed under pairing, and their initial
and final endpoint sets are each \(t\)-invariant since the orbit
is closed under \(t\) and \(S^{-1}tS=r t\). Thus setting spoke bits to
the incidence parity gives another nonzero solution. This proves
\(|T|=O(w)\).

## From mixed slots to an approximate braid

Go back to the marked chart \((F,\tau)\). As in
[the exact case](wheel_six.md#two-charts-with-a-marked-corner-in-every-cycle-except-one),
binary rank makes this a transitive plane pair, so its cost up to
renaming is exponential. Include the set of marked slots (the hub),
the mixed subset, and the slots of each unmixed quartet with their
old matches. The last information costs \(m^{O(w)}\), since the number
of quartets with no hub slot equals the number with two hub slots.
From now on indices refer to the supplied hub slots. We still denote
the unknown full hub cycle by \(U\).

Use the following slot names in place of the old triples:
\[
               D_i=F^{-1}i,\qquad D'_i=\tau D_i,\qquad C_i=\tau i .
\]
Use \(D_i,D'_i\) exactly when \(F^{-1}i\) belongs to a mixed quartet,
and \(C_i\) exactly when \(i\in M\). Indeed the quartet at \(i\in M\)
consists of \(i,C_i,D_{Ui}=\alpha i,D'_{Ui}=\beta i\). Hence the
three lists are disjoint. Complete them arbitrarily using the
\(O(w)\) unassigned trivalent slots. For \(i\in M\),
\[
      gD_{Ui}=Fi,\qquad gD'_{Ui}=FC_i,\qquad g C_i=F D'_{Ui}.     \tag{6}
\]
The actual value of \(U\) restores \(\alpha\) on the mixed quartets,
hence everywhere. This recovers \(g=F\alpha\) and \(\beta=\alpha\tau\).

Consider the vertices regular in both rims with all slots mixed.
All but \(O(w)\) vertices are of this kind. They have one slot of
each name type, for the slots \(D,D'\) are precisely the old and
new spoke ends there. Their sign is positive for cyclic order
\(D,D',C\), negative for its reverse. Consecutive such vertices
on the old rim have the same sign since their common edge joins
\(D'\) and \(C\) and the unmarked circuit runs consistently along
this rim. Likewise along the new rim, using \(D,C\). In particular
the vertices at \(D_{Ui},D'_{Ui},C_i\) have the same sign almost
everywhere by their two rim edges. Also \(D_i,D_{Ui}\) have the same
sign almost everywhere by the old adjacency in the hub order.
Thus if \(\epsilon_i\) is the sign at \(D_i\), completed arbitrarily,
then \(\epsilon_{Ui}=\epsilon_i\) almost everywhere, and the slots of
all three lists at index \(i\) have sign \(\epsilon_i\) almost
everywhere. Supply this list of bits.

At negative indices interchange \(D_i,D'_i\), calling the normalized
lists \(A_i,B_i\), respectively. Put \(\widetilde F=F\tau_0\) where
\(\tau_0\) uses the genuine transpositions \((i,C_i)\) and
\((D_i,D'_i)\) of \(\tau\) at negative indices, skipping any missing
from the original lists. Then (6) gives almost everywhere
\[
 g A_{Ui}=\widetilde F i,\qquad
 g B_{Ui}=\widetilde F C_i,\qquad
 g C_i=\widetilde F B_{Ui}.
\]
Almost every triple now has order \(A,B,C\) with the three indices
of the same sign. Consequently the supplied data give partial
injections, completed to permutations \(p,q,r\) using at most
\(O(w)\) arbitrary entries each, such that almost everywhere
\[
 \widetilde F i=B_{p i},\quad
 \widetilde F C_i=C_{q i},\quad
 \widetilde F B_i=A_{r i},\quad
 \widetilde F A_i=i .
\]
They each preserve signs almost everywhere, by the equations for \(g\)
and sign agreement with \(U\).

Write \(a\simeq b\) if two permutations disagree on \(O(w)\) inputs.
This relation persists under products of bounded length and inverses.
First return at \(i\) in \(\widetilde F\) goes via \(B_{p i},A_{r p i}\)
to \(r p i\) almost everywhere. The sign stays the same on all these
steps, so this is the first return in one of \(F,F'\), necessarily
to \(i\). Likewise \(\widetilde F\tau\) goes via \(C_{q i},B_{p q i}\)
to \(p q i\) in the opposite chart. Hence
\[
                     p\simeq q^{-1},\qquad r\simeq q.
\]
Applying \(g^3\) on the \(C\) slots gives
\[
         q U^{-1} q^{-1} U^{-1} q U\simeq 1,
            \qquad U q U\simeq q U q.                             \tag{7}
\]
In particular \(q\) has \(O(w+1)\) cycles since \((Uq)U(Uq)^{-1}\)
is full and agrees with it almost everywhere.

In the binary reading use one variable per mixed hub slot. At
\(C_i\) the next slots are \(A_{qU i}\) and
\(B_{q^{-1}U^{-1}qU i}\) almost everywhere. Their two variables are
indexed by \(qUq^{-1}i\) and \(q^{-1}i\) almost everywhere, by (7).
On appending dummy coordinates for the missing variables, the
columns
\[
               e_i+e_{q U q^{-1} i}+e_{q^{-1}i}
\]
therefore include \(m-O(w)\) independent columns, since they read
that many distinct rows of the original invertible matrix. Conjugate
the displayed matrix by \(q^{-1}\), multiply by \(q\) on the left,
and conjugate by \(q^{-1}\) once more. Thus \(I-q+Uq\) has binary
nullity \(O(w)\).

## Counting with errors

Here are details adapting the
[bounded-defect packet count](a-bounded-defect-braid-in-three-nested-clock-banks.md#counting-every-central-fibre-simultaneously)
to variable defect. Put \(H=Uq\), \(J=qH\). They act jointly
transitively, \(J^2\simeq H^3\) by (7), and
\[
                  (I-q+Uq)H=(I+H+H^2)-(I+J)
\]
has nullity \(O(w)\). Regard the orbits of \(J\) on its \(J^2\) cycles
as vertices of one type, and those of \(H\) on its \(H^3\) cycles as
vertices of the other type. Join them by an edge for each common
directed power cycle. Retain all other cycles as marked half-edges.
There are \(O(w)\) such half-edges since each contains a successor
discrepancy, and \(O(w+1)\) components by transitivity. The maximum
degree is three.

Write \(e,v\) for the edge and vertex counts. Give an arbitrary
constant value to each common cycle and zero to all other sites.
Killing both terms on the right in the matrix identity costs at most
one equation per vertex. Each packet sees the sum over its one or
two, respectively one or three, cycles with equal multiplicities.
Hence \(e-v\le O(w)\). The graph costs \(C^m m^{O(w+1)}\) by recording
a rooted plane spanning forest and indicating the extra edges and
marked half-edges. The power-cycle lengths have sum \(2m\) across the
two sides, so cost only exponential. Within each vertex, give the
order of the at most three cycles and one phase on each for the
action of the root. Indeed each root commutes with its own power.
Glue common cycles by one phase each. The phase costs are exponential
in total, since \(\log \ell\le\ell\). On the exceptional cycles the
underlying sets coincide. Cut just after every successor discrepancy.
The remaining directed intervals are identical in the two readings.
The cuts and the matching of these \(O(w)\) intervals cost
\(m^{O(w)}\).

This recovers \(H,J\) and thus \(q,U\) up to simultaneous renaming.
To install them at the prescribed \(q\), specify a first image per
\(q\)-cycle, costing at most \(m^{O(w+1)}\). All other data were
already supplied. To restore a fixed named input one slot image
suffices by transitivity of \(g,\alpha\). Absorbing polynomial factors
into the exponential proves the claim.

[Checks](verify_near_wheel_six.py)
