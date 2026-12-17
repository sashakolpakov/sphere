# A braid return on the double-star clock

In the [four-visit packet](four-visits-to-a-clock-realize-doubled-signed-generators.md) use two packets $L_i,R_i$ per index $i$. The following cut-open six-sector calculation gives an exact braid relation before the clock seams are joined. It also gives a class of full single clocks with only a bounded number of changed successor arrows. All indices run over a common set of size $h$. Take two full cycles $C,P$ on this set. Use six consecutive sectors with these slot orders:
 
| Sector | Slots in one step | Next index |
| --- | --- | --- |
| $X$ | $B(L_i)$ | $P^{-1}i$ |
| $Y$ | $A(L_i)$ | $Ci$ |
| $Z$ | $B(L_i),A(R_i)$ | $Pi$ |
| $W$ | $B(R_i)$ | $Ci$ |
| $V$ | $A(R_i)$ | $P^{-1}i$ |
| $U$ | $B(R_i),A(L_i)$ | $C^{-1}i$ |

Concatenate the sectors $X,Y,Z,W,V,U$ using the chosen linear readings. For each cycle order choose its reverse as the reverse of that same linear list. All $A$-chords are separately noncrossing: the $Y,U$ pairings are nested, and the $Z,V$ pairings are nested inside their intervening interval. For the $B$-chords the $X,Z$ and $W,U$ sets occupy disjoint intervals and are nested within each. Each packet's visits alternate. These are genuine single-clock inputs. The cut-open calculation uses six separate cyclic successors instead of the concatenated clock. Closing the true clock changes only their six last arrows. Statements about the presentation of the cut-open system below do not assert equality of the groups across those seams.

Use the backward four-cycle at every packet. For each $i$ the return from $U$'s $A(L_i)$ goes via $Z$'s $B(L_i)$, $Z$'s $A(R_i)$ and $U$'s $B(R_i)$ back to its start. These $h$ two-letter rows are present even on the true clock, since they only use the within-step arrows in $Z,U$. They give $g_{L_i}=g_{R_i}^{-1}=y_i$.

The other six types follow in the order $X_B,U_B,V_A,W_B,Z_B,Y_A$ on the cyclic-sector system. Starting at $X_B(L_i)$ their indices are
\[
 i,\quad k=C^{-1}i,\quad l=P^{-1}k,\quad t=Cl,\quad s=Pt,\quad j=Cs.
\]
Their six letters are $y_i^{-1}y_k y_l^{-1}y_t y_s^{-1}y_j$, and the next index is $P^{-1}j$. Consequently the remaining return permutation is
\[
 \Omega=P^{-1} C P C P^{-1} C^{-1}.
\]
Every residual row has length six if $CPC=PCP$. For a full-cycle $C$ take $x_i=y_i^{-1}y_{Ci}$ and retain one free reference $y$-height. The only initial relation on the $x$ is their ordered product round $C$. For several $C$-cycles take one free reference and one product per cycle. Under the braid relation the six-letter rows are exactly
\[
                        x_{Pt}=x_t\,x_{PCt}\quad(t=1,\ldots,h).
\]

## Modular actions

Suppose $A=PC$ has order dividing three and $B=PCP$ has order dividing two. These identities imply the braid relation, since $PCPCPC=(PCP)^2$ gives $CPC=PCP$. Set $z_t=x_{A^{-1}t}$. The rows now read $z_{Bt}=z_{At}z_{A^2t}$. In particular
\[
 H_t=z_t z_{At}z_{A^2t}=z_t z_{Bt},\qquad H_{At}=H_{Bt}=z_t^{-1}H_t z_t .
\]
The $H$'s are constant on the cycles of $BA^{-1}$, a conjugate of $P=A^{-1}B$. With one cusp they give one central fibre. Quotienting by the fibres gives the edge inversion and triangular face laws of the modular dessin, with the original $C$-cycle laws also imposed. Before imposing the latter, collapsing all the dessin vertices to one point adds one free generator per edge of a spanning tree on the vertices. Thus the braid identity alone does not certify that the native group is finite.

A more general obstruction applies if $C$ and $P$ have several cycles and the exterior arrows are changed inside their respective cusps. Keep the $h$ two-letter rows above. All positive $y_i$ transitions go from a $C$-sector slot in its $C$-cycle to a $P$-sector slot in its $P$-cycle. Negative transitions run the other way. The assignments
\[
                   y_i=s_{[i]_C}^{-1}t_{[i]_P}
\]
therefore telescope on every mixed row if the exterior never changes cusp. The images freely generate a group of rank $c(C)+c(P)-c\langle C,P\rangle$, where the last term counts joint orbits: in each component the edge differences along a spanning tree in the bipartite incidence graph are a free basis for all edge differences. This calculation holds for every such localized exterior, including ones that join two sectors of the same cusp. Exterior routing between distinct cusps is necessary to remove this quotient.
