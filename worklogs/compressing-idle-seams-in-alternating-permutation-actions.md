# A support-size realization of circular switch traces

Take a cyclic list of an even number of permutations on the same $m$ sheets. Alternate red and blue phases. At phase $t$ connect $(t,i)$ to $(t+1,i)$ by the identity colour of that bank and to $(t+1,P_t i)$ by its switching colour, taking time cyclically. Red has colours 0 and 1 and blue has colours 2 and 3. This is the ordinary four-colour, bipartitioned tetrahedron table. Assume the generated action is transitive when a connected table is required. Let
$$
 S=\sum_t|\operatorname{supp} P_t|,\qquad
 u=\#\{i:P_t i=i\text{ at every phase}\}.
$$
The table reduces to at most $2S+2u$ tetrahedra by proper two-dipoles. The result still reads all nontrivial cycles of all switches as cyclic words on sheets. On each sheet it reads the cyclic order in which that sheet meets these switches. Several switches in one bank can have the same cycle on the same sheets. Their individual occurrences still have distinct residues. Colours, bipartition and any fixed finite palette on the surviving switch cycles cost at most exponentially many markings in the final size.

Consequently a family of sphere tables giving $H$ distinct such traces, up to simultaneous sheet relabelling and respecting the correlations between their individual occurrences, gives
$$
 H\le \exp(O(N))\sum_{t\le N}S_t,\qquad N=2S+2u,
$$
when $S,u$ are uniform upper bounds. Here $S_t$ counts unmarked sphere triangulations with $t$ tetrahedra. This condition can be used even with unboundedly many time slots and switches on tiny supports. It prices the order of events at every sheet. A total order imposed on events with disjoint supports need not survive.

## Cancelling two inactive slots

The identity colours give one directed circular wire on each sheet. Advance at a black chamber by colour 0, at a white chamber by colour 2, taking the initial red seam from black to white. A slot is idle if its two outgoing bank colours have the same endpoint. Suppose along a wire two consecutive slots are idle, with first edge $v w$ in bank $J$, then $w x$ in the other bank $K$. If $x=v$, all four edges at the two chambers stay inside this isolated wire. Leave it intact. Otherwise the entire $K$-residue through $w$ is the two-colour bigon on $w,x$, and the $K$-residue through $v$ is different. Thus $v,w$ form a proper $J$-dipole. Delete them and splice the $K$-edges at $v$ on to $x$ in their own colours. This contracts the two successive slots of the wire. The same rule applies with the banks exchanged. On sphere inputs the PL manifold is preserved by each [proper dipole move](../positive-dipole-descendants.md#the-attachment-sites-of-a-proper-dipole).

The former $K$-residue at $v$ now uses $x$ in place of $v$, on the same sheet in the same time parity. All its other incidences stay in order. The deleted $J$-residue and the other deleted $K$-residue were idle. This proves by induction that every active switch cycle and its position relative to every other switch on a common wire survive. At termination, a wire with $d>0$ active slots has at most $d$ idle slots. A wire with no active slot has exactly two chambers. Summing proves the size bound.

To read the trace directly on the quotient graph, take its identity wires, then read its two-colour red and blue residues of length greater than two. In red take colour 1 forward from black, then colour 0 backwards. In blue take colour 3 forward from white, then colour 2 backwards. The visited wires are the cycle entries. Walking each identity wire recovers the cyclic order of the incident switch residues. A common choice of the bipartition sets the orientations. The [checker](verify_idle_seam_compression.py) compares the actual labelled cyclic traces before and after dipole cancellation on 1,852 tables, including every four-phase table on three sheets.
