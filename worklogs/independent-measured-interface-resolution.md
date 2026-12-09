# An independent scale functional for the actual interfaces

This note derives the continuous quantity and its finite geometric transfer directly. It does not invoke an interval-orbit algorithm or a published logarithmic-width theorem. There are two different measures below: transverse length on a real interval system, and the number of current sectors in a triangulation. They agree initially on a unit lattice but need not agree after a shortcut.

## Real intervals and the boundary cost of a forest

Take b parameter row balls E_i*I_i, with I_i a compact real interval of length q_i. Their two bank disks carry transverse measure: the cone on a subinterval of length w has bank cost w. Each of the two cap triangles E_i*{endpoint of I_i} has a specified charge a>0. This is a measured boundary cost, not a claim about Euclidean area or Riemannian volume.

Give the actual bank identifications by finitely many disjoint-interior interval isometries, preserving or reversing order. Include their full port incidences. Let w_e be the width of match e, H its multigraph on row pieces, and z the total width of bank regions paired to the protected exterior. Then

    2 sum_i q_i = z + 2 sum_e w_e.

For t>0 let H_t contain the edges of width at least t, on the same b vertices. Define

    J(w) = integral_0^infinity beta_1(H_t) dt.

Choose a maximum-weight spanning forest F. Processing the finitely many edge weights in decreasing order shows that F intersect H_t spans every component of H_t, for every threshold between consecutive weights. Thus the number of edges of H_t outside F is exactly beta_1(H_t). Integrating the indicator of t<=w_e gives the direct identity

    J(w) = sum_{e outside F} w_e.

Glue only the forest bank disks, keeping every other vertex, edge and face identification deferred. Each attachment is an injective boundary-disk gluing of two parameter balls. The old row remains embedded after an attachment, so another unglued run disk remains an embedded boundary disk even if its boundary meets the earlier one. Induction gives one ball per forest component. The remaining boundary cost is exactly

    2ab + z + 2J(w).

Coning these same marked boundaries and restoring the deferred maps is a relative homeomorphism of the supplied complex. This topological statement is independent of the numerical width assignment. On the unit lattice, with a=1 and one triangular facet per unit interval, the boundary cost is exactly the number of cone tetrahedra. Arbitrary real widths alone do not specify that integer cell count.

The local cut calculation also holds for real widths. Split a row at a junction separating the two unchanged incidences of a chosen fundamental cycle. Keep the heavier part of each straddled forest run, and let L be the sum of the discarded tails. Adding the cycle's formerly rejected run R restores a forest, so

    J_after <= J_before + L - w_R.

The cut adds two cap charges. Its total boundary-cost change is therefore at most 2a+2L-2w_R. This is an explicit continuous resolution/drop statement under the specified separation condition. It does not assert that an improving cut always exists. To transfer it directly to the original triangulation the junction must be an actual sector junction; a real cut inside a sector needs separately priced subdivision.

## A logarithmic scale integral

For real row widths q_i and run widths ell_e define

    nu(t) = #{i:q_i>=t} + #{e:ell_e>=t},
    Pi_a = integral_0^infinity nu(t)/(a+t) dt
         = sum_i log(1+q_i/a) + sum_e log(1+ell_e/a).

The equality follows by integrating each indicator separately. Pi_a is continuous in all finite widths, and invariant when a and every width are multiplied by the same positive constant. The cutoff a is part of the data. Shrinking widths while silently keeping a fixed cannot justify a smaller triangulation.

This is a scale integral of the number of surviving row/run features. Its geometric use here comes from the following independently proved **unit-sector** process, not from identifying its integrand with an unproved continuous surgery flow.

## A sharper finite repair bound

Assume the actual archive hypotheses of [recursive turn repair](recursive-shortening-of-native-fan-turns.md): h protected tetrahedra, r mixed rows, M compatible bank-run certificates, a retained incident sector at every used physical blue edge, edge-simple end rims, and at most D occurrences of any physical blue edge on an original row. Let q_i and ell_e now mean initial **sector counts**. There is a relative sphere reconstruction with

    N = O(D h + D^2 [r+M+Pi_D]).

At the beginning of a round retire any active row of length at most 2D. It contributes at most 2D permanently fixed cells, once in its entire lifetime. Also drop a matching certificate once its central interval has length at most 2D: its two sides become bad bank sectors, at a total charge at most 4D per original certificate. Retain just one central coherent certificate per original run thereafter, as in the turn proof.

For a remaining row or certificate of length m>2D, at least m/D-1>=m/(2D) internal junctions use distinct physical blue labels. Independent choices of endpoint germs on physical blue edges select each such turn with probability 1/4. Selected turns are disjoint. A selected internal turn shortens that row or coherent certificate by one; discarding boundary blocks of a certificate can only shorten it further. Replace the whole selected matched stack by its complementary join, with three fixed helper tetrahedra per stack. Set a retired length to zero. With rho=1-1/(8D), conditional expectation gives

    E[m_next | current state] <= rho m.

Hence a feature starting at m_0 is still active at round t with probability at most min(1,m_0 rho^t/(2D)). Summing this bound gives an expected active lifetime O(D[1+log(1+m_0/D)]), for each initial row and each initial certificate separately.

Let B_t be the bad bank-sector count after the round's preliminary retirements and certificate drops; r_t and M_t count the still-active rows and certificates. The complement of these M_t certificate pairs has O(r_t+M_t) interval components. The same distinct-label count on bad intervals, and the bounded losses at certificate ends, give

    E[B_{t+1} | current state] <= (1-1/(4D))B_t
                                    + O(r_t+M_t) + E[I_t | current state].

Here I_t records additional bad sectors created by the short-feature retirements. Its sum over the whole execution is O(D(r+M)), including mates of retired rows. The initial bad inventory before these retirements is at most 4h. A terminating selected turn must meet a bad sector or a certificate endpoint. Thus the number of new fixed helpers in a round is O(B_t+M_t).

Summing the recurrence bounds the expected total helper count by

    O(Dh + D^2(r+M) + D sum_t E[r_t+M_t]).

The individual lifetime bounds prove the displayed N estimate, together with the one-time row-retirement cost. The sums are finite: the killed row lengths decay geometrically in expectation, and B_t is at most twice the active sector inventory. Some finite sequence of endpoint choices attains at most the expected total size. Every replacement is relative to its full marked boundary, so the sphere and protected owner readout survive.

The previous O(D^2 A[1+log(2+Q/A)]) estimate follows by concavity, using A=h+r+M and the row/run inventory bounds. The refined version can be smaller when widths are uneven. It still requires a cheap Pi_D on a factorial native family; no such family estimate is asserted here.

## What is and is not the continuous conclusion

The real-width forest boundary identity, its local cut/drop inequality, and the scale integral are continuous statements proved above. The mesh estimate is proved by an explicitly discrete, occurrence-level construction. A shortcut replaces two current sectors by one unit sector, while their original transverse widths would add if transported. A width-preserving continuous flow therefore does not inherit the multiplicative sector-count drift automatically. Establishing such a flow, or an independent continuous mechanism that controls the native scale integral, remains a separate research problem.
