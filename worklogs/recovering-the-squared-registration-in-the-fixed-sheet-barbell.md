# Recovering a registration from its square and the marked barbell page

Use the [fixed-sheet reduction](removing-fixed-sheets-from-a-full-cycle-barbell.md) on \(n\) old sites. Write \(f=y^{-1}x\), \(t=fy\); the latter is a full cycle. The marker set is \(C\). Given the numerical \(t\)-order, the two masks in the following slot description, its edited planar permutation, and the squared permutation \(Q=f^2\), there is **at most one sphere reading**. There are at most \(n\) readings with finite native group, independently of the group order. The theorem allows both closed cycles and chains ending in retained sites in the partial injection \(f|_C\).

In particular, any family with only \(\exp(O(n))\) choices for its numbered square has only \(\exp(O(n))\) finite readings. A prescribed-square construction cannot obtain a superexponential gain by changing markers, the noncrossing page or the alignments of root cycles.

## The physical slots and the two propagation rules

Conjugate the numerical old circle by \(f\), turning \(x\) into \(t\) and \(y\) into \(t f^{-1}\). In each old position \(r\) of the \(t\)-circle keep two possible slots, in this order. A gap slot is occupied when \(r\in G=f(C)\) and contains token \(f^{-1}r\). A retained slot is occupied when \(r\notin C\) and carries its own numerical label \(r\). Indeed the original scan at \(k\) emits \(f^{-1}k\) if \(k\in C\) and then \(k\) if \(f k\notin C\). Applying \(f\) to both the slots and the emitted tokens gives exactly this description at \(r=fk\).

Let \(\alpha(j)\) be the slot of token \(j\), and \(P\) the edited permutation on occupied slots. The two masks \(C,G\) and this noncrossing \(P\) cost \(O(n)\) bits in a rooted clock. For every site, active or retained,
\[
                      P\alpha(fi)=\alpha(ti).                       \tag{1}
\]
The masks and \(Q\) determine whether \(fi\in C\): this is equivalent to \(Qi\in G\). If \(fi\in C\), its slot is the **known gap at \(Qi\)**. If \(ti\notin C\), its slot is the **known retained slot at \(ti\)**. Two cases give initial values of \(f\).

* If \(fi,ti\in C\), apply \(P\) to the gap at \(Qi\). The resulting gap is anchored at \(f(ti)\).
* If \(fi,ti\notin C\), apply \(P^{-1}\) to the retained slot at \(ti\). The resulting retained slot is labelled \(fi\).

For the remaining equations that involve two unknowns put
\[
 U=\{i:Qi\notin G,\ ti\in C\},\qquad T=t|_U.
\]
Every arrow of \(P\) from a retained slot labelled \(j\) to a gap anchored at \(k\) gives a partial bijection \(R(j)=k\). Its domain is precisely \(f(U)\) by (1). Thus
\[
            f Q f^{-1}=Q,\qquad f T f^{-1}=R,\qquad
            f R f^{-1}=Q T Q^{-1}.                                \tag{2}
\]
All maps on the right are known. Form the graph of the edges of \(Q,T,R\), allowing either direction when traversing an edge. One value \(f(i)=j\) propagates across all three edge types by (2), and gives the second initial value \(f(j)=Qi\). Process both components in this way for each initial value. The components left over are independent of the candidate reading. Any valid \(f\) permutes them, and its induced permutation squares to the identity.

## The free product in the native group

Let \(B\) be an unrecovered component. Every \(i\in B\) with \(fi\notin C\) belongs to \(U\), since otherwise it would give an initial value. Conversely, for \(j\in B\cap C\), its predecessor \(i=t^{-1}j\) must satisfy \(fi\notin C\), since otherwise \(f(j)\) would be an initial value. Then \(i\in U\) and the edge of \(T\) puts it in \(B\). Consequently
\[
             t\{i\in B: fi\notin C\}=B\cap C.                      \tag{3}
\]
The native relations read \(h_{fi}h_i=h_{ti}\) for \(i\in C\), setting heights outside \(C\) to one. They have a quotient which is the free product of one infinite cyclic group per pair of different unrecovered components exchanged by \(f\) and one order-two group per unrecovered component fixed by \(f\). For an exchanged pair, assign its generator to all active sites on one component and its inverse to all active sites on the other. For a fixed component use the corresponding involution on its active sites. All other heights go to one.

To check a row in these components, if \(fi\notin C\), (3) puts \(ti\) in the same component and active. Otherwise \(fi\) has the inverse height, and the right-hand height is trivial: if \(ti\) is active, its component is recovered by the first initial-value rule. A row based outside the unrecovered components has no nontrivial target: \(f\) preserves their complement and (3) excludes an active \(ti\) in an unrecovered component. Finally (3) gives \(|C\cap B|+|C\cap fB|=|B|\), so every displayed factor really occurs in the image.

A trivial group permits no unrecovered component. A finite group permits at most one, which must be fixed by \(f\). In that case recording the image of a single site there (at most \(n\) choices) finishes (2). Now \(y=f^{-1}t\) and \(x=f^{-1}t f\) recover both old permutations. The change of numerical root contributes at most a factor \(n\) if only the unbased clock was given.

## Two related bounds without prescribing the square

First let \(s=|\{i\in C:ti\in C\}|\). For an active \(i\) with a retained \(ti\), the predecessor of its named slot under \(P\) gives either the exact retained name \(fi\) or the gap anchored at \(f^2i\), with its type. For the \(s\) other active sites record that predecessor in \(n^s\) ways. This reconstructs all open paths of \(f|_C\): the last active site has its exit arrow explicitly named, its immediate predecessor is the internal site whose square reaches that exit, and each earlier predecessor is the site whose square reaches the following site. Unused sites now form cycles of \(f|_C\) with prescribed squares. Imposing \(h_{fi}=h_i^{-1}\) on all active rows yields one infinite cyclic or order-two free factor per remaining cycle avoiding \(t(C)\cap C\), according to its parity. Open paths die at the exit and cycles hit by the marked targets die there. Thus at most \(s+1\) closed cycles are possible for a finite output. Their square has at most \(2s+2\) cycles. A square root leaves an odd cycle alone or pairs two cycles of equal length with a phase, so its remaining cost is \((2s+3)^{O(s+1)}\exp(O(n))\), the phases using \(\sum\log(2\ell)=O(n)\). Once \(f|_C\) is known all tokens are named, so (1) recovers \(f\). This is an exponential bound for finite outputs with \(s=O(n/\log n)\). For spheres this cutoff also follows from the [strong-component estimate](removing-fixed-sheets-from-a-full-cycle-barbell.md#counting-by-the-repeated-variables-inside-cycles), since every repeated internal target uses a \(t\)-arrow.

Second, partition the old sites into stations so each \(t\)-arrow from \(C\) stays in its station, including the final retained target of a run. Give an occupied slot the station of its old anchor, and join stations along the arcs of \(P\). Write \([i]\) for the joined component and \(\ell(i)=fi\) in \(C\), \(\ell(i)=i\) otherwise. Take a free generator \(p_V\) per joined component. The assignment \(h_i=p_{[\ell(i)]}p_{[i]}^{-1}\) satisfies the native equations: the arc (1) identifies \([\ell(fi)]\) and \([\ell(ti)]\), and \([ti]=[i]\) for \(i\in C\). A finite group has trivial image in a free group, so every active site maps under \(f\) into its joined component. For physically named stations this gives at most \(\prod_V |C\cap V|!\) choices to place the moved tokens, once the page and masks have been recorded (or zero choices if counts on the two sides differ). In particular two isolated stations cannot hide a finite reattachment between them. If stations are taken to be precisely the runs ending in a retained site they are available from the masks alone.

The [decoder and verifier](verify_squared_barbell_registration.py) uses only the stated square, masks, numerical successor and slot permutation to propagate the recovered values. It separately checks the nonabelian free-product relations, including a four-site example with two exchanged components and one free generator.
