# Binary kernels and seeds on a hierarchy of flag poles

This gives an exact weighted count for a particular disclosure rule. The
uncontrolled term counts cycles of a local graph modulo packet relations.
The argument includes inherited boundary letters. It does not assume a
local full rank test on either side of a split.

## Data

We compose rightmost first. Use the flag setting of
[counting the slots](counting-the-slots-of-independent-flag-packet-relations.md#permutations-at-the-original-index).
Here we denote the two supplied permutations by
\(P=av, Q=uv\), and the sought matching by \(C=v\). Thus
\(A=PC=a\) has all cycles of length three, \(B=QC=u\) is a
perfect matching, \(P\) is a perfect matching and
\(CAC=A^{-1}, CQC=Q^{-1}\). A pole is a cycle of \(Q\). The known
graph \(G\) has these poles as vertices and the transpositions of \(P\)
as edges, including loops. It is plane on each of its components.

On \(12N\) flags there are \(N\) packets, the regular orbits of
\(\langle A,B\rangle\). The packet graph \(D\) has these vertices
and \(2N\) edges called rows. A row consists of two triples of \(A\)
paired by \(C\), one triple at each end of its edge. Loops are allowed.
The graph \(D\) is connected by transitivity. Each letter is an
alternating \(B,C\) circuit, so it has two distinct poles exchanged by
\(C\). Indeed a pole preserved by a reversal would give a fixed point
of \(C\) or \(QC\). Each row has three visits, given by the letters
at the three flags of either triple. The two triples give the same
multiset.

In the one-vertex case \(G\) is connected and there are \(N+1\)
letters. More generally supply the matches on a spanning tree of
letters joining the components of \(G\), as in the cited count.
These letters are called known and all others free. We assume the
binary matrix of visits to the \(N+1\) free letters has full column
rank, as required by the flag pass. The only initial data for replay
are \(P,Q\), these known matches and the hierarchy below. The graph
\(D\), triples and letter names are used by the encoder only.

Write \(z(R)\) for the number of components of \(D\) after deleting
the rows in \(R\), retaining all packet vertices. The binary row
dependencies supported in \(R\) have dimension
\[
                              z(R)-1.                                      \tag{1}
\]
Indeed the four triple ends of each packet sum to zero since \(B\)
pairs its flags within letters. Thus the cut space of \(D\) gives
dependencies, including the convention that loops do not enter a cut.
It has dimension \(N-1=2N-(N+1)\), exhausting the dependencies.
For a cut supported in \(R\), packet labels are constant on components
remaining after deletion. This proves (1), also for rows consisting
entirely of known visits.

## A split

Fix a rooted binary tree on the poles with each pole a separate leaf.
Use the same symbol for a node and its set of descendant poles.
At a node \(u\) take

* \(E_u\), free letters with **both** poles in \(u\),
* \(R_u\), rows with at least one free visit and all their free
  visits in \(E_u\), before binary cancellation,
* \(L_u\), the binary kernel of these rows on \(E_u\), with
  \(\ell_u=\dim L_u\).

The leaf kernels and the root kernel are zero. Ignoring entirely
known rows even at the root ensures the row sets of siblings are
disjoint. For an internal node with children \(s,t\) put
\[
 M_u=E_u\setminus(E_s\cup E_t),\qquad
 I_u=R_u\setminus(R_s\cup R_t).
\]
Each free letter belongs to exactly one \(M_u\), at the lowest common
ancestor of its poles. A free letter with just one pole in \(u\)
is absent from \(E_u\), and every row using it is absent from
\(R_u\). In particular no assumption about its other pole is needed.
Let \(I^j_u\) consist of new rows with \(j\) visits to \(M_u\),
and put \(b_j=|I^j_u|\), suppressing the subscript \(u\) locally.

Write \(\partial_u\) for the number of \(P\) edges between the two
children, excluding edges leaving \(u\). Then
\[
                             b_0+b_3\le\partial_u.                          \tag{2}
\]
In a row with no new visits, both children supply a free visit.
Those two visits are adjacent in the cyclic triangle, with a \(P\)
turn from the \(C\)-mate of one to the other. Its ends lie in
different children. In a row with three new visits the three \(C\)
steps each change children. Some \(P\) step must do so as well to
close the circuit. The rows partition the \(P\) edges since \(P=AC\)
acts within each row. This proves (2) even when a known tree letter
has poles outside \(u\). In the absence of known letters one can add
\(b_1\) on the left by parity, but this is unnecessary.

Construct \(H_u\) on \(M_u\cup\{*\}\). Each type 1 row joins its
new letter to \(*\). Each type 2 row joins its two new visits, allowing
a loop for two equal visits. Include isolated vertices. Let \(p_u\)
be the number of components avoiding \(*\), and let
\[
                     \mu_u=b_1+b_2-|M_u|+p_u
\]
be the cycle rank. The incidence matrix with the column at \(*\)
removed is exactly the type 1 and 2 row matrix restricted to \(M_u\).

## The exact defect and its sign

Let \(k_u,h_u\) be the kernel and cokernel dimensions of restriction
\(L_u\to L_s\oplus L_t\), respectively. Set
\[
 Z_u=z(R_u)-z(R_s)-z(R_t)+1,\qquad d_u=p_u-k_u.
\]
Then
\[
 \begin{aligned}
 0\le d_u&\le b_3,\\
 h_u+d_u&=\mu_u+b_0+b_3-Z_u,\\
 p_u&=\ell_u-\ell_s-\ell_t+h_u+d_u .                                      \tag{3}
 \end{aligned}
\]
Indeed the kernel of restriction is the kernel of all new rows on
\(M_u\). Relative to the incidence rows, the only possible extra
constraints there are type 3. This proves the first assertion.
Project dependencies supported on \(R_u\) onto the new rows.
The kernel is the direct sum of dependencies on \(R_s\) and \(R_t\)
because the two old column sets are disjoint. By (1) the image has
dimension \(Z_u\). Thus the rank increase at the split is
\(|I_u|-Z_u\). Computing the same rank increase via the kernel
dimensions gives \(|M_u|-\ell_u+\ell_s+\ell_t\). Now
\(\ell_u-\ell_s-\ell_t=k_u-h_u\), proving (3).

The projected packet dependencies supported on the edges of \(H_u\)
have dimension
\[
 a_u=z(R_u\setminus (I^0_u\cup I^3_u))-z(R_s)-z(R_t)+1 .
\]
This is the same projection with type 0 and 3 entries required to
vanish. Such vectors have zero boundary on \(M_u\), hence also at
\(*\) by parity. Consequently \(0\le a_u\le\mu_u\) and
\(0\le Z_u-a_u\le b_0+b_3\). In particular
\[
 h_u+d_u=(\mu_u-a_u)+(b_0+b_3-Z_u+a_u)
                      \le \mu_u-a_u+\partial_u.                            \tag{4}
\]
This uses the entire packet cut space, including cuts containing
several packets and all dependencies inherited from a child.

Give each node a nonnegative weight \(w_u\), nondecreasing towards
the root. All sums below are over internal nodes unless indicated.
Then the exact weighted seed count is
\[
 \boxed{\displaystyle
 \sum_u w_u p_u=
 \sum_u w_u(\mu_u+b_{u,0}+b_{u,3}-Z_u)
 -\sum_{u\ne\mathrm{root}}(w_{\mathrm{parent}(u)}-w_u)\ell_u
 \le \sum_u w_u(\mu_u-a_u+\partial_u).}                                     \tag{5}
\]
An interior kernel enters with its own positive weight and its
parent's negative weight. The missing root term is
\(w_{\rm root}\ell_{\rm root}=0\), and each missing leaf term is
\(-w_{\rm parent}\ell_{\rm leaf}=0\). In particular the sign remains
favourable even when many rows have been withheld because of exterior
letters. With unit weights the exact count is
\(\sum p_u=\sum (h_u+d_u)\).

## Replay without knowing the packet graph

For each component of \(H_u\) avoiding \(*\), select one of its letters
and give the value \(Ci\) at one flag of the letter. This is one seed.
At any time a disclosed pair forces the entire letter since
\(CQ^j i=Q^{-j}Ci\) and \(C\) is involutive. Install the tree matches
and all seeds. Repeatedly scan flags in a fixed order. If \(Ci\) and
\(C(PCi)\) are known, compute \(j=PC(PCi)\) and install
\[
                              Cj=P i .
\]
This is forced by \((PC)^3=1\). Stop when a full scan adds nothing.
Every installed match is correct by induction, and the scan needs
no list of rows. Any two known visits of a row enable this rule on
the third, since two positions in a cyclic triple can be read
consecutively in some cyclic starting position. This includes repeated
known letters. Induction from the leaves proves that replay gets every
letter of \(E_u\). Once child letters are known, all type 1 rows
disclose their new visit, type 2 rows propagate each disclosure and
all components avoiding \(*\) have a seed. Loops need no propagation.
At the root every letter has been obtained.

For counting, fix the hierarchy from the known data, or supply it
from an inventory of size \(2^{O(N)}\). Give the subset of seed
source flags in a bit vector and transmit the targets in source order.
For a source flag \(i\), order all flags by increasing size of the
smallest hierarchy node containing both their pole and the source
pole, with numerical ties. If \(m_u\) is the total number of flags
in \(u\), a target for a seed of \(H_u\) has index at most \(m_u\).
No explicit node address, component index or row mark is necessary.
For instance an Elias gamma code for each positive index gives
\[
                  O(N)+2\sum_u p_u\log_2 m_u
\]
bits. With Elias delta the factor two may be replaced by using
\(w_u=\log_2 m_u+2\log_2(1+\log_2 m_u)\) in (5), with an additive
\(O(N)\). The number of candidates is bounded using the maximum code
length over candidates. The plane data and the original spanning tree
matches have linear cost by the cited flag count.

## Cost of the known cuts

As in the [relative address estimate](counting-by-the-excess-rank-of-a-flag-subgroup.md#naming-all-the-folded-edges-before-finding-the-matching),
a separator hierarchy can achieve
\[
       \sum_u \partial_u\log(2+m_u)
                =O\left(N+\sum_{v\in G}d_v\log(2+d_v)\right),               \tag{6}
\]
where \(d_v\) is the original pole length. For completeness, at a node
of flag mass \(m\), set aside vertices of degree \(>m^{1/4}\) as
singletons and take a weighted planar separator on the rest with
original degrees as weights. The separator has \(O(\sqrt m)\)
vertices and each remaining component has mass at most \(2m/3\).
Treat separator vertices as singletons too. Group the pieces into two
parts of mass at most \(2m/3\) by taking a piece in \([m/3,2m/3]\)
or accumulating smaller pieces up to \(m/3\). If a singleton exceeds
\(2m/3\), isolate it in one child. Every continuing child therefore
shrinks geometrically. A cut edge has a high-degree end or a separator
end. For the former charge \(O(\log(2+d_v))\) to that incidence, used
at most once since every nonloop edge is cut at exactly one node.
For the latter charge \(O(m^{3/4}\log(2+m))\) per split, summable by
dividing evenly over its flags and using geometric shrinkage.

In particular for bounded pole lengths the remaining sufficient
condition for a linear record from (4) is
\(\sum_u(\mu_u-a_u)\log(2+m_u)=O(N)\). It is enough instead to bound
the exact right side of (5) with the negative child contributions.
Neither bound on the remaining term is assumed in (1)–(6).
