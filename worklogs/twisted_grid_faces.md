# Four-valent transition systems in the grid with a shifted last layer

Use [the commuting grid](commuting_grid.md), acting rightmost first.
The shift at the last layer will let us control the full nonabelian
group, under a deletion condition on chosen walks. Some results below
also apply with no deletion hypothesis.

## Data and results

Let G be a connected four-regular multigraph on m vertices, with an
oriented Euler circuit. Loops and parallel edges are allowed. Write σ for
its full cycle on its 2m visits. Each vertex has two visits. Edge u goes
from visit u to visit σu, with outgoing dart α_u and incoming dart
β_{σu}. Let I reverse each edge, exchanging the two indicated darts.

In each of k systems choose an arbitrary permutation of the four darts
at every vertex. If R is this permutation on all darts, choose any
subset of the circuits of RI. They are walks using each directed edge
at most once across that system. Thus disjoint prescribed circuits on
directed edges can always be completed by arbitrary transitions. No
cyclic order restriction is required.

For fixed k we construct a commuting grid with O_k(m) sites and slope
cost O_k(m). From it all the data are recoverable with O_k(m) bits.
The following hold for the full group of that test.

1. The quotient setting all D letters to identity is the group on the
   oriented edges of G, with a spanning tree pinned and the Euler circuit
   and the selected walks imposed with signs.
2. If the latter walks **including the Euler circuit** can be removed
   one at a time, each time finding an edge used exactly once across
   all walks still present, this quotient is the full group.
   In particular if m walks besides the Euler circuit were chosen,
   the deletion condition implies a pass.
3. Even without deletion, if m walks besides the Euler circuit were
   chosen, triviality of the full abelianization is equivalent to the
   chosen walks with the Euler circuit forming an integral basis of
   the cycle lattice of G.

No nonabelian sufficiency is claimed here under the lattice condition
alone. In the deletion case, the construction therefore gives an
exponential-cost comparison to the sphere count via the signed walk
comparison in the grid note. The [ordered cycle basis code](recovering-dual-graphs-from-short-ordered-cycle-bases.md)
already bounds the deletion case exponentially, as the transition
choices cost only a bounded number of bits per vertex for fixed k.
The contact identities below hold without deletion.

## A rectangle with a shift

Let h be odd and large depending only on k. Write L=h+1 and d=2L.
Use n=2mh names i, one packet of 2h per vertex, with P advancing
the coordinates w modulo 2h on each packet. Then \(H=P^d=P^2\).
Identify the two H-orbits in a packet with the two visits of its
vertex, calling each orbit a station.

On each station choose two distinct sites α_u and β_u, called contacts.
Here and below a contact name is also used for the corresponding dart.
Let U advance α contacts by σ and β contacts by σ⁻¹, fixing noncontacts.
Set \(V=H U\). Take r=dn grid sites (i,t), 0≤t<d, with t modulo d.
Use
\[
 \begin{split}
 S(i,t)&=(i,t+1),\qquad W(i,t)=(P i,t-1),\\
 K(i,t)&=(A_t i,t),\qquad A_t=P^{-t} B_t,\\
 B_0&=1,\qquad B_1=\cdots=B_{d-1}=V .
 \end{split}
\]
S,W commute. We have cS=n and cW=cH=2m since the first return of W
to t=0 acts by H. Write \(B_d=H\). Then \(S K^{-1}W K\) on layer t
acts by \(B_{t-1}^{-1}B_t\), reading t=d for t=0. These ratios are
transitive, and therefore so are S and \(K^{-1}W K\). The grid
requires
\[
           \sum_{t=1}^d |B_{t-1}^{-1}B_t|=n+cH-2
\]
in transposition length. This holds because cV=2m and |U|=4m−2.
Indeed in V the first return to the contacts pairs α_u with β_{σu},
since each station has two contacts and its other one comes next.
Every V-cycle meets a contact.

## Programming all transitions in the same grid

Let J swap α and β within each visit, so that U=JI on contacts.
Choose 2k distinct odd primes p_j,s_j≥5, 1≤j≤k. Choose h odd,
divisible by every p_j, congruent to −1 modulo every s_j, and
greater than \(2\prod_j p_j s_j\). Put
\[
 q_j=p_j s_j,\qquad t_j=d-q_j,\qquad Q_j=P^{q_j}.
\]
These are distinct odd layers strictly above 2. Then \(A_{t_j}=Q_j U\).
If the first return of Q_j to the contacts is \(R_j J\), the first
return of \(A_{t_j}\) is \(R_j I\). Each chosen walk thus designates
one K-cycle.

Within each vertex, Q_j cycles are distinguished by the residue of w
modulo p_j. Give contacts in a common cycle of \(R_j J\) the same
residue, using distinct residues for distinct cycles. For the cyclic
positions, choose a number b_j in \(0,\ldots,s_j-1\) per contact, in
strictly increasing order within a chosen reading of each cycle. Use
distinct numbers for all four contacts at the vertex. Require
\(w+2h b_j=0\bmod s_j\). This works because
\[
             \frac{w+2h b_j}{2h s_j},\qquad 0\le w<2h,
\]
compares the cyclic positions in Q_j. Indeed for any w there is a
unique such b_j. Stepping by q_j advances the fraction by
\(p_j/(2h)\) modulo one. These fractions are strictly ordered by b_j
when the b_j differ.

All congruences together with the required parity of w are solved
independently for each contact by the Chinese remainder theorem.
The choice of h supplies enough sites. The four contacts at a vertex
are distinct. This proves the simultaneous first returns.

## Slopes and the projected group

Call the following K-cycles active.

* All singleton cycles at layer 0 have slope (1,0), imposing \(E_{i,0}=1\).
* One noncontact in each packet at layer 2, fixed by \(A_2=U\), has
  slope (L+1,−1).
* The designated cycles at the layers t_j have slopes (1,b) for
  arbitrary bounded integers b, for instance all b=1.

All other cycles have slope (0,1), imposing D=1 there. These slopes
are primitive on their respective lattices, and have linear total cost.

Write \(e_i=E_{i,1}\). With D=1 everywhere,
\[
 F_{i,t}=E_{P i,t-1} E_{i,t}^{-1}=F_{i,1}=e_i^{-1},\qquad
 E_{i,t}=e_i e_{P i}\cdots e_{P^{t-1}i}.
\]
Thus the length-d product from each i is one. Comparing consecutive
products gives \(e_{Hi}=e_i\), constant on stations, and
\((e_i e_{P i})^L=1\). The layer-2 slope imposes the same product
to power L+1 at the selected site, hence \(e_{P i}=e_i^{-1}\)
throughout each packet. Conversely these conditions give all equations
through layer 2.

Write \(e_i=g_i g_{P i}^{-1}\), with g constant on stations, determined
up to common right multiplication per packet. For an odd t_j we have
\(E_{i,t_j}=e_i=g_i g_{Q_j i}^{-1}\). Inverting the active cycle equation
gives a word of inverse E's in forward \(A_{t_j}\) order.
Across the turn from i to \(A_{t_j}i\) the adjacent terms give
\[
       g_i^{-1} g_{Q_j A_{t_j}i}=g_i^{-1}g_{Ui},
\]
since \(Q_j^2\) preserves every station. Noncontacts give identity.
With edge letters \(z_u=g_u^{-1}g_{\sigma u}\) the α contact gives z_u
and the β contact gives \(z_{\sigma^{-1}u}^{-1}\). This is exactly the
chosen signed walk. The z letters have Euler product one, and conversely
this permits integration of g. The common right factors per packet are
the vertex gauge on edge labels. Fix one initial g to one and pin a
spanning tree in the edge presentation. These changes and the inverse
formulas give the claimed presentation isomorphism.

Specifying layer zero by a subset of the grid recovers P by SW, the layers
by S, and the A_t and B_t by K. Mark the two contacts per station with
their roles and read σ from U. P gives the packet pairs. The Q_j first
returns give every R_j. Marking the active cycles costs at most one bit
per grid site. Thus the input is recovered with O_k(m) bits.

## The dual equations on contacts

Return to the full group. We have
\[
 D_{i,t}=F_{i,t}^{-1} F_{i,t+1},\quad
 E_{i,t}^{-1}D_{i,t}E_{i,t}=D_{A_t^{-1} i,t}.
\]
Put \(T_i=D_{i,1}\cdots D_{i,d-1}\) and
\(R_{i,t}=E_{i,t}^{-1} E_{i,t+1}\), using R with two subscripts only
for this calculation. A direct substitution gives
\[
 R_{P i,t-1}=D_{A_t^{-1}i,t} R_{i,t}.
\]
For \(i=P^{d-t}a\) and \(1\le t<d\) we have \(A_t^{-1}i=U^{-1}a\).
Thus, in increasing t order,
\[
 e_{Ha}=T_{U^{-1}a} E_{Pa,d-1}^{-1}=T_{U^{-1}a} T_a^{-1} e_a ,
\]
where the last equality uses \(F_{a,0}=F_{a,1}T_a\).
Only contacts can change e along a station. At its two contacts
the changes cancel, giving
\[
 T_{\beta_{\sigma u}} T_{\beta_u}^{-1}
 T_{\alpha_{\sigma^{-1}u}} T_{\alpha_u}^{-1}=1 .
\]
Consequently there is one common letter p with
\[
             T_{\beta_{\sigma u}}=T_{\alpha_u} p               \tag{2}
\]
on every edge u.

In (2) each chosen walk contributes one D occurrence exactly when
that directed dart is used. The layer-2 choice is away from the
contacts. All D occurrences on one chosen walk are conjugate by the
second grid equations, including all intervening sites of its K-cycle.
The Euler circuit contributes p once on each edge. Therefore the
deletion condition forces every one of these D's and p to be one.

There remains the layer-2 site i in each packet. Since all contacts
now have T=1, e is constant on each station. For \(1\le t\le d\)
we have
\[
 E_{j,t}=D_{j,2}^{-[t>2]} e_j E_{Pj,t-1},
 \qquad E_{j,d}=E_{j,0}=1.
\]
Expand at j=i, t=d. A D factor occurs only at a return of P to i
before d−2 steps, hence only at the first step since P has period d−2.
Writing \(x=e_i e_{Pi}=E_{i,2}\), the expansion gives
\(D_{i,2}=x^L\). Its slope says \(x^{L+1}D_{i,2}^{-1}=1\), so x=1
and this D also vanishes. Finally the F products around each S-cycle
give D=1 at layer zero.

This proves the deletion assertion. With m+1 walks in total, mark the
edge of each deletion. The m+1 rows in the cycle lattice are triangular
with unit diagonal on the marked edges. There are m−1 other edges, and
they form a spanning tree, since any cycle there would be independent
of the m+1 walks. Pin that tree and recover identity on the marked
edges in reverse deletion order.

## Abelianizations

For m chosen walks besides the Euler circuit, suppose their cycle
vectors and the Euler vector form an integral basis. In the abelianization
all terms from a given walk in (2) are identical. Thus the coefficient
columns of these equations are the signed cycle vectors of the walks
and the Euler vector up to a common sign. They have an integral left
inverse by restriction off a spanning tree. This kills these D terms
and p, and the layer-2 calculation finishes as before. The edge-label
quotient then has trivial abelianization by the same basis condition.
Conversely failure of the basis condition gives a nontrivial abelian
quotient already on the edge labels.

This proof does not assume a rectangular formula for the kernel of
two commuting differences. In particular the intermediate equation
\(x^L=1\) cannot be discarded over fields of characteristic dividing L.
