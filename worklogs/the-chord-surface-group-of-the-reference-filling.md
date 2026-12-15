# The reference filling realizes the punctured chord surface group

For the [guarded sibling filling](a-second-row-on-the-guarded-handlebody-boundary.md) of any partner order \(\pi\), use the reference top row \(K=(RJ,VA^{-1})\). Form the chord diagram on a circle with endpoints in order \(u_1,\ldots,u_g,w_1,\ldots,w_g\) and chords \(u_iw_{\pi i}\). Let \(h\) be the genus of its oriented ribbon surface after capping its boundary components. The fundamental group of the truncated union is free of rank \(2h\). In particular this top row produces a sphere for every reverse order, in all sizes. The genus equals zero exactly for the reverse order, since the chords all go between two consecutive banks.

## Eliminate the added edge letters

Write \(X_s\) for the bottom old letter and use \(u(x)=VA^{-1}x\) as the index of a new white site. The new bottom letter at \(u(x)\) is \(X_x^{-1}\). Let \(t_x\) be the top edge generator at an old site and define \(z_x=k_{u(x)}^{-1}X_{Jx}^{-1}\) in the new bank. In the top-0 old and top-3 new bigons the returns are \(J\), in their respective indices. Hence \(t_{Jx}=t_x^{-1}\), \(z_{Jx}=z_x^{-1}\), with each variable trivial at a fixed point of \(J\) by the singleton word. Only the active turn and the sibling guard of each triple can contribute variables, one per switched pair in each bank.

The remaining three families have the following cycle permutations and factors per starting site, from the fixed-boundary bigon formula.

| Family | Successor \(d(x)\) | Factor at \(x\) |
|---|---|---|
| Old top-3 | \(AJR x\) | \(t_x^{-1} X_{d(x)}\) |
| New top-0 | \(AVx\) | \(z_x X_{Jx}\) |
| Two steps through top-1 | \(AVRx\) | \(t_x^{-1}X_{Rx}^{-1} z_{Rx}X_{JRx}X_{d(x)}\) |

For the last line, the first step goes from old \(x\) to new \(u(Rx)\); the second goes back to old \(AVRx\). This table applies before eliminating the remaining letters.

Fix one triple \((u,v,w)\), with \(u,v\) consecutive siblings, and write \(H\) for its bottom generator. Let \(t,z\) denote its remaining variables at the left site of \(u\), and \(t',z'\) those at the left site of the intervening physical guard. The old top-3 words reduce to \(t'=1\); the new top-0 words both reduce to \(z=z'H\). Indeed the old active words are cyclic variants of \(t^{-1}HH^{-1}t\) and \(HH^{-1}\), and the two new words are \((z')^{-1}zH^{-1}\) and \(z^{-1}z'H\). The latter equations are equivalent.

Two short \(AVR\)-cycles consist of the left sites of \(u\) and its sibling guard, and the right sites of that guard and \(v\). Substituting the last line of the table gives
\[
 t^{-1}H z^{-1}(t')^{-1}(z')^{-1},\qquad t' z' H H^{-1}.
\]
They imply \(z'=1\), \(z=H\), \(t=1\). Thus all old top-edge letters are one; on all sites \(z_x=X_x X_{Jx}^{-1}\). Each remaining mixed word now reduces to the product of \(X\)'s over its \(AVR\)-cycle. The two short cycles already used also give the identity under this substitution. These eliminations preserve the full group presentation.

## Read the surviving surface

Write \(\sigma=\prod_i(u_i\ v_i\ w_{\pi i})\) and let \(\gamma\) be cyclic numerical order on the \(3g\) active positions. As in the guard deletion for [opposite trips](paired-guards-for-chapuy-triple-gluings.md#opposite-trips-through-private-guard-sites), the right face cycles are \(\sigma\gamma^{-1}\). The left cycles read their inverted words in reverse order. At the path ends the two faces through position zero are spliced and their words cancel. This leaves all right face words except the one through zero. On the right the letters are \(H_i^{-1},1,H_i\) at \(u_i,v_i,w_{\pi i}\), respectively.

Every \(v_i\) is a singleton face of \(\sigma\gamma^{-1}\) with trivial word, because its numerical predecessor is \(u_i\). Erase those sites and let \(\gamma'\) be the remaining cyclic order and \(M\) the matching \(u_i\leftrightarrow w_{\pi i}\). The remaining face permutation is \(M(\gamma')^{-1}\). At a predecessor formerly equal to \(v_i\), its old image \(\sigma v_i=w_{\pi i}\) is the new image \(M u_i\). At a predecessor \(w_j\), the images under \(\sigma\) and \(M\) coincide. We have precisely the oriented face walks of the one-vertex chord diagram, with opposite letters on the two darts of each edge, omitting one face. Attaching the other faces gives the orientable genus-\(h\) surface with one boundary component and free group of rank \(2h=g+1-c(M(\gamma')^{-1})\).

## Rearranging the exposed paired sites

In the reverse-order reference chart let \(S\) consist of both old sites of each \(u_i\). The first returns of the top \(0,1,3\) bigons to these \(2g\) sites are \(D,1,D\), where \(D\) swaps the two sites at each \(u_i\). For colour 0 this is \(J\). For colour 3 the \(AJR\)-cycle visits the two paired sites through their triple. For colour 1 one site per pair is on a local two-step cycle; the other follows the \(AVR\) chord face. In the reverse order each such face contains at most one of these other sites: on the right face permutation the non-singleton paired-bank faces have length at most two with at most one \(u_i\), and on the left the short \(v_i\) faces account for the selected local sites. The spliced end face visits the remaining selected site once.

Consequently arbitrary rearrangements confined to these \(2g\) white top attachments give exactly \(2^g\) sphere rows. To see necessity, write \(\tau\) for the inverse of the rearrangement. Kill all old generators and all top generators outside \(S\). The restricted cycle-word families have permutations \(D\tau,\tau,D\tau\), with all unsigned letters. After abelianizing modulo two their matrix is the incidence matrix of the bipartite graph of the two cycle partitions, with one family repeated. Its rank is \(c(D\tau)+c(\tau)-o(D,\tau)\), where \(o\) denotes the number of joint orbits. Triviality forces this to equal \(2g\), while the ribbon graph Euler inequality gives
\[
   c(D\tau)+c(\tau)+g\le 2g+2o(D,\tau).
\]
Thus \(o(D,\tau)=g\) and \(\tau\) preserves every pair. Conversely each within-pair exchange shares the colour-0 and colour-3 circuits and has distinct colour-1 circuits. Different pairs have separate relevant circuits of all three colours by the first-return description. The exchanges are independent sphere-preserving \(\rho_2\) switches. This is a statement about this specific set of sites; the full second row can join arbitrary sites.
