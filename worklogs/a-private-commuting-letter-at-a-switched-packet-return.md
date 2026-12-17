# A free commuting letter at a switched packet return

Start from the [basis-permutation packet suspension](permuting-the-free-basis-in-a-cyclic-packet-suspension.md). In the second odd square at each of a set \(I\) of packets, exchange slots 1 and 3. Its labels become \((L_{2(r+1)},O_{2\rho r+1},V_{2(\sigma r+1)},U_{2r+1})\), with pair indices modulo the number of packets. The first odd squares and the reference digons stay as in that suspension. A single switched return in each \(\rho\)-cycle gives the exact native presentation
\[
          \mathbb Z * \mathop{*}_{c\in\mathrm{cyc}(\rho)}\mathbb Z^2 .
\]
The first pole of any compatible plane rotation records the entire packet permutation in this case. Thus this operation supplies one genuinely independent commuting letter per orbit, at exponential inventory.

## The missing tree gauges

The unswitched second pole has a common \(U,V\) component and one private component for each odd \(L_{2s+1}\). A switched square at \(r\) joins the private component at \(s=\rho r\) to the common one. Indeed the new turns are \(O_{2s+1},V_{2(\sigma r+1)}\) and \(L_{2(r+1)},U_{2r+1}\). Before using either of these, the private component already contains \(O_{2s+1}\) by the first odd square, and \(L_{2(r+1)}\) by the reference digon. The other two names are in the common component. Distinct switched sites merge distinct private components. On the first pole the even comparison paths, all even square turns, and the unchanged first odd squares still connect every material name.

Take \(U_0\) and the unmerged odd \(L\)'s as the material tree. Write \(a_s=L_{2s+1}\) if \(s\in\rho I\), and set \(a_s=1\) otherwise. The old even data now give
\[
 U_{\rm even}=V_{\rm odd}=1,\quad V_{\rm even}=H,\quad
 L_{2(r+1)}=a_{\rho r}H^{-1},\quad O_{2s+1}=a_su_s^{-1}.
\]
At an unswitched return this gives \(u_{\rho r}=H^{-1}u_rH\), since \(a_{\rho r}=1\) there. At a switched return the signed square compares
\[
        u_r=a_{\rho r}H^{-1}u_{\rho r}a_{\rho r}^{-1}H.
\]
Set \(p_r=u_rH^{-1}\) and, just for switched returns, \(b_r=a_{\rho r}H^{-1}\). The complete residual presentation has the generators \(H,p_r,b_r\) with the return rules
\[
        p_{\rho r}=H^{-1}p_rH\quad(r\notin I),\qquad
        p_{\rho r}=b_r^{-1}p_rb_r\quad(r\in I).
\]
These changes of basis are reversible. Eliminate all but one \(p\) per orbit. An orbit meeting \(I\) in \(d>0\) sites has a holonomy given by a positive word in \(H\) and its \(d\) distinct \(b\)'s, each \(b\) occurring once. Replace one such \(b\) by this word, an invertible substitution. The orbit contributes a commuting pair and \(d-1\) free letters, independent of all others. An untouched orbit of length \(s\) retains its old row \([p,H^s]\). This proves the displayed free product when \(d=1\) throughout.

## Which return reads the assignment

On the first pole the original even paths and the reference turns still record all numeric addresses and \(\rho\). At a switched site \(r\), the first odd square joins lower \(L_{2r+1}\) to \(U_{2r+1}\), and the switched square joins that same \(U\) to \(V_{2(\sigma r+1)}\). Thus \(\sigma r\) is read on the plane chart. The other switched turn joins \(L_{2(r+1)}\) to \(O_{2\rho r+1}\), whose first odd square reaches \(V_{2\sigma\rho r+1}\). This gives \(\sigma\rho r\) as well. At every unswitched site \(r\), the two \(O_{2\rho r+1}\) turns compare the upper addresses \(\sigma\rho r\) and \(\sigma r+1\). Following these comparisons around each orbit seeded by a switched site recovers its entire assignment. All choices of marked local roles belong to a fixed palette on a plane graph of linear size.

## A parity restriction for longer local polygons

One candidate replacing a second odd square is the hexagon \((L,U,V,X,O,X)\), with a fresh ordinary \(X\) between the upper-side first-pole region and the same private second-pole region as \(O\). If \(X\) could be set equal to one while leaving the old gauges unchanged, it would yield the signed transport \(u_{\rho r}=H^{-1}u_r^{-1}H\). The following local constraint applies to auxiliary relators designed to prove that unit.

Assign each new slot a lower or upper region on each of the two poles. Suppose throughout a given orbit that every new first-pole turn pairs slots in the same first-pole region, and every new second-pole turn pairs slots in the same second-pole region. The two occurrences of a given ordinary letter must have consistent region types, including across all rows. This is the situation of relays arranged wholly within the four original combinations of lower and upper regions. At \(H=1\) give every lower region potential zero and every upper region potential one, on each pole. Give each oriented letter the second potential minus the first. Around any even row its alternating sum vanishes, since the paired first-pole potentials cancel and the paired second-pole potentials cancel. In particular \(U\) has value one, \(O,X\) have value minus one, and the old references have value zero. The old rows pass the same numerical test. It follows that no collection of these relays proves \(X=1\) or changes the orbit letters from identically one to successive negatives in this additive quotient. Orbits isolated from each other in these relays can use independent potential coordinates.
