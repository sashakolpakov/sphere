# Counting actions near a Seifert product quotient

Let \(\Gamma\) be fixed and finitely presented, and let fixed words \(w_1,\ldots,w_s\) give the quotient
\[
 V=\Gamma/\langle\!\langle w_1,\ldots,w_s\rangle\!\rangle
 =\langle z,x_1,\ldots,x_r\mid x_i z x_i^{-1}=z^{\epsilon_i}\rangle,
 \qquad \epsilon_i\in\{1,-1\}.
\]
Thus \(V=\mathbb Z\rtimes F_r\), with the indicated sign action. When every sign is positive, this is the group of a circle times a compact surface with boundary and free fundamental group of rank \(r\). The quotient map and all groups are fixed. For an actual index-\(n\) subgroup put \(k(H)=\sum_j|\operatorname{supp}\rho_H(w_j)|\), using its coset action. For every field \(F\),
\[
 \#\{H:[\Gamma:H]=n,\ b_1(H;F)\le b,\ k(H)\le k\}
                  \le e^{Cn}(n+1)^{b+Ck}.                 \tag{1}
\]
The constant depends on the fixed presentation and words, not on \(F,n,b,k\). Also
\[
 \sum_{\substack{[\Gamma:H]=n\\k(H)\le k}}
       q^{-b_1(H;F)}\le e^{Cn}(n+1)^{Ck},\qquad q\ge n+1. \tag{2}
\]
All subgroups are counted. No repair to an exact quotient action is used.

## Fixed presentations and exceptional entries

Choose lifts of \(z,x_i\). Supplement them by finitely many generators \(t_j\) mapping trivially to \(V\): from each member of an original generating set subtract a word in the chosen lifts with the same image. These give a fixed finite presentation of \(\Gamma\).

Each \(t_j\) and each commutation word is a fixed product of conjugates of the \(w_j^{\pm1}\). Therefore
\[
 D=\sum_i|\{a:x_i(za)\ne z^{\epsilon_i}x_i(a)\}|
          +\sum_j|\operatorname{supp}(t_j)|\le C_0k.
\]
Also \(D=O(n)\). Each defining relator of \(\Gamma\) is trivial in the displayed presentation of \(V\). Fix expressions for these relators as products of conjugates of the commutation words and the \(t_j\).

## A graph retaining first homology

In an exact transitive action of \(\Gamma\), collapse every \(z\)-cycle to one vertex. For each \(i\), cut a \(z\)-cycle after each sheet \(a\) where \(x_i(za)\ne z^{\epsilon_i}x_i(a)\).

An uncut cycle maps bijectively under \(x_i\) to a whole \(z\)-cycle of equal length, preserving or reversing cyclic order according to \(\epsilon_i\). Identify all its \(x_i\)-arcs to one oriented edge. A cycle with \(d>0\) cuts has \(d\) nonempty consecutive runs. The image of each run follows consecutive vertices of one target cycle in the indicated direction; identify its \(x_i\)-arcs to one oriented edge. There are at most \(D\) such exceptional run edges. Retain one further edge for every moved sheet of a \(t_j\), and collapse its loops at fixed sheets.

The resulting graph \(G_\rho\) is connected, has \(c\le n\) vertices, at most \(rc+D\) edges and at most \(D\) exceptional edges, including the retained \(t_j\)-edges. The map from the Schreier graph surjects on fundamental groups: successive edges of a target walk can be lifted and joined inside the common \(z\)-cycle.

Every good commutation square maps to a nullhomotopic path, and every fixed \(t_j\)-entry maps to a constant path. The fixed expressions for the original relators show that all but \(C_1D\) of their lifted attaching loops map nullhomotopically. Each factor has at most \(D\) bad starting sheets, and transport by a fixed prefix is a permutation; take the union over the fixed finite expressions.

Attach disks along the images of the remaining lifted relators. The original stabilizer \(H\) surjects onto the fundamental group of this complex. Each disk lowers first Betti number over any field by at most one. Hence
\[
                    \beta(G_\rho)\le b_1(H;F)+C_1D.      \tag{3}
\]
The graph is extracted from the original exact action. It need not define an action of \(V\).

## Reconstructing the action

A connected graph with at most \(n\) vertices, \(O(n)\) edges, finitely many oriented edge types and cycle rank \(h\) has at most \(e^{C_2n}(n+1)^h\) isomorphism types. Choose a rooted plane spanning tree, numbering its vertices, and encode the remaining \(h\) edges as a multiset of coloured oriented endpoint pairs. There are \(O(n^2)\) pair types. For \(h=O(n)\),
\[
 \binom{C n^2+h-1}{h}\le e^{O(n)}(n+1)^h,
\]
by \(n^h/h!\le e^n\). Choosing a spanning tree is part of an upper-bound encoding and need not be canonical.

Assign positive cycle lengths to the numbered vertices with sum \(n\), at exponential cost. Give each cycle coordinates modulo its length. Mark the exceptional edges. A regular edge of type \(i\) specifies a map between whole cycles of equal length, determined by an offset and the fixed sign \(\epsilon_i\). There are at most \(r\) such outgoing edges at a vertex of length \(l\). Their combined offset choices cost at most
\[
                             \prod_v l_v^r\le e^{rn}.
\]
An exceptional run edge is specified by its source starting coordinate, positive length and target starting coordinate. A retained \(t_j\)-edge is specified by its source and target coordinates. These choices cost at most \((n+1)^{3D}\). Distinguishing the recorded exceptional edges or ordering their runs costs at most \(D!\le(n+1)^{O(D)}\), since \(D=O(n)\).

These records reconstruct the generator permutations when their intervals are consistent and exhaust the sheets. Discard inconsistent records. Mark a sheet to recover an actual subgroup, costing at most \(n\). With (3) and \(D\le C_0k\), this proves (1); the remaining graph-size and exceptional-size choices are exponential. Schreier bounds \(b_1(H;F)=O(n)\). Summing its strata with weight \(q^{-b_1}\) proves (2).

## Scope for sphere counting

This extends the direct approximate-relation count beyond virtually polycyclic quotients, retaining first homology. The quotient is not virtually free for \(r\ge2\). The proof differs from the [virtually free repair argument](homology-near-virtually-free-quotients.md) and produces no nearby exact quotient action.

One cannot simply pass to a finite-index product subgroup of a more general Seifert quotient: first Betti number can increase in a finite cover. The theorem alone therefore does not establish the desired estimate near \(B_{4,4,2}\), whose pieces may have base isotropy, or the unrestricted sphere bound.
