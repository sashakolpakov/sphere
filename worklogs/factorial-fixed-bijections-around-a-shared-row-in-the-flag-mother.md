# A factorial fixed-point equation on one plane map in the flag mother

For every $d\ge3$ one connected marked plane map of size $n=2d-1$ in the [one-negative-letter criterion](one-negative-letter-and-a-bijection-between-the-two-sets-of-poles.md) has **exactly $(d-1)!$ fixed pole bijections**. Each yields the free group $F_{d-1}$, identified explicitly below. Thus the numerical equation $\Phi(P)=P$ alone already has superexponential growth on a single map. The sphere criterion also requires unique lifts.

## The map and all its bijections

Write $L=(0\ 1\ \cdots\ d-1)$. Use local columns $a_i=(s_i,r_i)$ and one shared column $z=(h_0,\ldots,h_{d-1})$. At the identity pairing the linear positive rows are
$$
                 a_i:(s_i,h_i),\qquad z:(r_0,\ldots,r_{d-1}).
$$
Let $e_i$ and $e$ denote their negative occurrences. Write $R,L'$ for the departing and arriving darts. For example $R h_i$ belongs to the outgoing $z$ pole, and $L'e_i$ to the outgoing $a_i$ pole. The map is connected: the turns $s_i\to h_i$ and $h_i\to e_i$ join each outgoing $a_i$ to both shared poles. Each incoming $a_i$ meets the preceding outgoing $a_{i-1}$, or the incoming $z$ for $i=0$.

For clarity, following a row edge and then the prescribed pole rotation gives the following faces:

* The $d$ singleton circuits $(R e_i)$ and one digon $(L'e_{d-1},L'e)$.
* For $1\le i<d$, the circuits $(R s_i,L'h_{i-1},R r_{i-1},L's_i,L'r_i,L'e_{i-1},R h_i)$.
* The initial circuit $(R s_0,R e,L's_0,L'r_0,L'h_{d-1},R r_{d-1},R h_0)$.

These are $2d+1$ faces. Their lengths total $8d+2$, all darts. There are $2d+2$ vertices and $4d+1$ edges, giving Euler characteristic two. The sole incoming pole of degree $d+1$ has a marked dart, so the map has no nontrivial rotation-preserving automorphism preserving its specified pole types and marks.

Every admissible pole bijection fixes $z$ and maps the incoming $a_i$ to the outgoing $a_{\pi i}$ for a permutation $\pi$. The walk starting at the negative $a_i$ visits $s_i,h_{\pi i}$ and finishes at the negative dart of its prescribed mate. On the remaining $r$ sites first return after omitting the negative $z$ sends $i$ to $L\pi i$. There is exactly one walk and no unused circuit precisely when $L\pi$ is full. The choices correspond to all full cycles. In the group the local words read $a_i=a_i z$, hence $z=1$. The remaining word reads each $a_i$ once in the order $L\pi$, starting at $0$. Eliminate its last letter to obtain $F_{d-1}$. The original matching still distinguishes the cyclic order after names are forgotten, since the marked map has trivial automorphism group.

## A single numerical transition and arbitrary overlapping role permutations

The following restriction explains why uniformly exchanging additional types of local poles around a shared row does not kill these generators. Use $d$ packets and a fixed collection of local column roles. The positive occurrences are copies of a finite role list indexed by packet (including occurrences of a single shared column $z$). Give each local letter the same column order at every packet. Local linear rows are copies of fixed words, each visiting only occurrences of its own packet. The shared row is $W_0W_1\cdots W_{d-1}$ where $W_i$ is the indexed copy of one nonempty local word. The order of the positive occurrences in the shared *column* is arbitrary.

Keep $z$ paired to itself. Allow any fixed degree-preserving permutation $\rho$ of the local pole roles, and send the incoming pole $(a,i)$ to the outgoing pole $(\rho a,g_a i)$, with an arbitrary permutation $g_a$ on packets for **each** local role. There is no disjointness or commutation hypothesis on the $g_a$. If the endpoint equation holds and the abelian group of the resulting words has rank zero, then
$$
                            g_a=1\quad\text{for every }a.          \tag{1}
$$

To trace the new rows, start at an arriving dart. At a positive local occurrence first jump to the old occurrence of the corresponding ordinal in column $(\rho a,g_a i)$, then take its old row successor. At the negative of $(\rho a,g_a i)$ jump back to the negative of $(a,i)$ and take its old successor. A shared occurrence keeps its own ordinal. Suppress the single negative of $z$ by first return. On the remaining sites this projects to a permutation of roles: the only numerical change in an old successor is $i\mapsto Li$ at the last-to-first transition of $W$, and on suppressing the shared negative even its wrap has the same successor role.

A role circuit lifts to at most $d$ circuits, by first return on any one of its roles. In a fixed bijection every lifted circuit has precisely one negative occurrence. Thus the role circuit containing the shared seam cannot contain any local negative role: that would put at least $d+1$ negatives on at most $d$ circuits after the shared negative is restored. Without a local negative it has exactly one lifted circuit, as every circuit must visit a negative. Consequently every $i\to Li$ transition occurs in the single shared row after the re-pairing. None occurs in any other row.

Now assign the incoming letter $(a,i)$ the additive value $v_{g_ai}-v_i$ in $\mathbb Z^d$, where the $v_i$ are the coordinate units. Assign $z$ zero. A positive traversal follows this displacement and a negative traversal follows its reverse. Every old successor other than a numerical transition preserves the packet label. Each closed local row therefore has value zero. The shared row also has value zero, since the omitted numerical displacements sum to $\sum_i(v_{Li}-v_i)=0$. These values give a character with image of rank $d-o$, where $o$ is the number of joint orbits of the $g_a$: the edge differences of a connected graph on $t$ vertices span a rank $t-1$ lattice. Rank zero gives (1). This concerns a common role permutation at all sites. The [independent two-choice construction](independent-pole-transpositions-on-one-connected-flag-map.md) varies the role permutation with the site.

## A finite test using a lifted numerical action

There is also a direct test when a proposed chart is specified by *word identities on a finite packet set* $\Omega$. Some permutation transports are prescribed and generate a transitive subgroup $F$; the other transports are variable, and together they generate $G$. Assume each imposed word is an identity of permutations on **all** packets and every lift of those identities fixing the prescribed transports on the auxiliary sheets is an allowed lift of the chart. Both hypotheses matter for exceptional-site equations. For $z_0\in\Omega$ write $G_{z_0},F_{z_0}$ for the two point stabilizers. Unique lifts require
$$
                  G_{z_0}=\langle\!\langle F_{z_0}\rangle\!\rangle_{G_{z_0}}.   \tag{2}
$$

Use left actions. Choose $f_i\in F$ taking $z_0$ to $i$, with $f_{z_0}=1$, and put $D=G_{z_0}/\langle\!\langle F_{z_0}\rangle\!\rangle_{G_{z_0}}$. Lift a transport $g$ over $i$ by left multiplication on the finite sheet set $D$ by the image of $f_{gi}^{-1}g f_i$. The transports multiply correctly since the adjacent $f$ factors cancel. A prescribed $g\in F$ lifts identically at every packet. Hence all word identities hold upstairs. For $g\in G_{z_0}$ at $i=z_0$ the sheet action is left multiplication by its own image. If $D\ne1$, some variable transport must therefore have nonidentity sheet action. This proves (2) without an abelianization assumption.

If the prescribed transport is a single full cycle $L$, then $F_{z_0}=1$ and (2) forces $G$ to be regular. It contains the regular cyclic subgroup $\langle L\rangle$, so every variable transport is a power of $L$. In particular two unconstrained variable permutations with a word identity $[\sigma,\tau]=L$ cannot give a unique lift under the displayed assumptions for $|\Omega|>1$. Several prescribed transports can change this conclusion because their own point stabilizer can be nontrivial.

[Checks on the plane map, full-cycle bijections, packet characters and lifted transports](verify_shared_row_packet_lifts.py)
