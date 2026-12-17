# A square root retained by a fifteen-square fission

A fixed table has three independent permutation phases and can retain an arbitrary involution on \(n\) addresses while all port diagrams are planar. Its material group is exactly one cyclic factor per cycle of a hidden permutation. This gives the group cost of retaining the root and an exponential ceiling for finite-group actions throughout this three-phase table.

## Table and conventions

Use right actions in this note. Each of fifteen square types has one copy at each address. Its first slot is a port. The other slots occur in left, middle, right order. A dash denotes another port. Label \(j\) at address \(i\) means ordinary letter \(j_i\); a subscript \(g\) means the address is \(ig\). Cycle all occurrences of each letter in left, middle, right order, skipping missing positions. The three independently chosen numerical permutations are \(A,B,D\).

| Square | Left | Middle | Right |
| --- | --- | --- | --- |
| 0 | – | 0 | 13 |
| 1 | 8 | 1 | – |
| 2 | 10 | \(2_B\) | \(6_D\) |
| 3 | 11 | 3 | 4 |
| 4 | – | 4 | 10 |
| 5 | – | – | 3 |
| 6 | 13 | 6 | 12 |
| 7 | \(0_A\) | 7 | 11 |
| 8 | 1 | – | 9 |
| 9 | 9 | – | 5 |
| 10 | 2 | 10 | 8 |
| 11 | – | – | 7 |
| 12 | 5 | 12 | – |
| 13 | – | – | – |
| 14 | – | – | 0 |

The unphased occurrences connect all the non-isolated square and letter types in one component: for example square 2 joins 10, which joins 4 and 8, thence 11, 3, 1, 2, 9, 5, 12, 6, 13, 0 and 7 by the displayed rows. Square 13 is isolated. The three phased occurrences are chords in the incidence graph after a spanning tree is chosen in the unphased part. Thus the fully role-marked square incidence graph recovers their three permutations up to simultaneous relabelling of the addresses in the main component. Fixed role and slot marks cost exponentially in \(n\).

## Exact material group

At each square the middle letter equals the left letter times the right letter. The unary rows first give \(3_i=7_i=0_i=1_G\), where \(1_G\) denotes the group identity. The two occurrences in row 0 then give \(13_i=1_G\). Rows 7, 3, and 4 successively give \(11_i=4_i=10_i=1_G\). Put \(z_i=1_i\), the surviving ordinary letter numbered 1. Rows 1, 8, 9, 12 and 6 give
\[
        8_i=z_i,\quad 9_i=z_i^{-1},\quad 5_i=12_i=6_i=z_i.
\]
Row 10 gives \(2_i=z_i^{-1}\). The only remaining equation is
\[
                             z_{i B}^{-1}=z_{i D}.
\]
All substitutions reverse. Set
\[
                 K=D^{-1}A,\qquad H=D^{-1}BD,\qquad S=D H^{-1}.
\]
The presentation is \(\langle z_i\mid z_{iS}=z_i^{-1}\rangle\). Each even cycle of \(S\) contributes an infinite cyclic factor, and each odd cycle contributes a factor of order two. These factors form a free product.

## What the ports see

In the unphased degree-one chart all A-side components are trees. The B-side components comprise trees and one unicyclic component with one exposed port. Covering a tree or a cycle with attached trees preserves planarity. On a lift of the unicyclic component its exposed ports occur on the same side of the lifted cycle. Thus each individual side passes the exposed-port test at every substitution.

For clarity the following gives the full free-word record of the remaining joint map. Give a forward traversal from a square to a phased ordinary letter its phase \(g\), and a backward traversal \(g^{-1}\). All other traversals have weight one. Read the exposed-face successors \(u,v\) on the two sides. On the base port set they have respectively \(14,15\) cycles, and \(u^{-1}v\) has 5. Up to cyclic conjugacy, the only potentially nonunit cycle words are
\[
\begin{array}{c|l}
u & \text{none}\\
v & B\\
u^{-1}v & D^{-1}BA,\quad B^{-1}D^2,\quad D^{-1}BA^{-1}.
\end{array}
\]
There are two base joint components. The isolated square contributes a component with trivial monodromy. In the main component the words from returning to a marked base edge generate
\[
       \langle D^{-1}A,\ D^{-1}BD,\ D^{-1}A B^{-1}D^2\rangle
        =\langle K,H,S^2\rangle .
\]
One way to reproduce these short lists is to number slots on base square \(j\) as \(4j+t\). A face step first changes \(t\) to \(t\mathbin{\mathrm{xor}}1\) on the A side or \(t\mathbin{\mathrm{xor}}3\) on the B side. Then move to the next occurrence of its letter, multiplying by the weight of the starting occurrence and the inverse weight of the ending occurrence. Stop at the next port. For the based subgroup, traverse the undirected \(u,v\) graph from its first port. A nontree edge contributes the tree path to its first end, the edge, and the inverse tree path from its other end. Reducing the resulting words gives the three generators above. The identity on the right follows from \(B=DHD^{-1}\) and \(B^{-1}D^2=S^2 H\).

For any involution \(D\), take \(B=1\) and \(A=D K\) for a prescribed full clock \(K\). Then \(S=D\). Only one pair of opposite full-clock cycle words survives, in the same main port component; the last word is conjugate to \(K^{-1}\). Its lift is transitive and has Euler characteristic two by the permutation cycle count. A copy of the isolated square occurs at every address. Thus there are plane tables retaining every matching \(D\), with the exact free factors above. The rooted full clock removes all but \(n\) simultaneous relabellings even prior to distinguishing its origin.

For a finite material group, \(S\) must be a single odd cycle. Its square determines \(S\) uniquely, since \(S^2\) is itself a full odd cycle. The rooted joint plane map recovers the three based permutations \(K,H,S^2\) by the fixed base paths just described. They give \(D=SH, B=DHD^{-1}, A=DK\). The main port component is then transitive, and its finite role-marked plane maps have exponential inventory. Therefore the finite-group subfamily has at most \(C^n\) simultaneous conjugacy classes for an absolute constant. Recovering an arbitrary involution in the broader stock required precisely its independent even-cycle generators.

[Checker for literal port returns, monodromy cycle counts, and exact native groups](verify_fission_table_with_a_square_root.py)

There is a degree bound on a proposed longer root with this same material equation. Suppose a uniform substitution in two independent sheet permutations \(K,S\) has a connected ordinary component on every transitive substitution, the based monodromy of its main joint port diagram lies in \(\langle K,S^e\rangle\), and its exact material group on that component is always \(\langle z_i\mid z_{iS}=z_i^{-1}\rangle\). Require the restoring port tests on the substitution below. Take \(K=1\) and \(S\) to be one \(e\)-cycle. The joint diagram splits into at least \(e\) components, one per sheet. Splitting the root cycle by these components supplies a free quotient of rank at least \(e-1\), by the [disconnected port-component calculation](removing-the-long-cycle-from-the-fixed-square-mother.md). The displayed presentation gives a single cyclic group. Thus \(e\le2\). Extending the port winding past two while retaining such a source would require the material equations to respond to the clock action as well.
