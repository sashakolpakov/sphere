# All four positive cycle systems in one commutator of an imprimitive action

Use rightmost-first composition. For every numerical clock \(T\) on \(k\) sites and every \(\lambda\) with \(c(\lambda)+c(T\lambda)=k+1\), there is a fixed odd-order permutation \(q\) and two fixed banks of \(k\) leaves with the following property. Pair the banks by any \(\pi\in S_k\). Before the last endpoint rows the reflected three-involution mother's stabilizer quotient is free of rank \(k\), with one basis letter per matched pair. Its outstanding rows, indexed by one commutator permutation on \(2b\) sites, read precisely
\[
        W(\pi),\quad W(T\pi),\quad W(\lambda^{-1}\pi),\quad W(T\lambda\pi)
\]
after those eliminations. Here \(b=8k+c(\lambda)+1\), and \(W\) reads a positive word per cycle. Thus the [unrestricted counting test](exact-clock-orbits-of-the-three-involution-mother.md) fits inside the sector where the square is noncrossing and the only varying cycles of its root are transpositions of singleton leaves.

## Alternating anchors and leaves

Let \(s=(0\,1\,\cdots\,b-1)\). On indices \(0,\ldots,2b-1\) define
\[
                 g(2i)=2q(i),\qquad g(2i+1)=2p(i)+1 .
\]
The fixed permutation \(q\) fixes zero, has only odd cycles, and \(q^2\) is reverse noncrossing in the \(s\)-order. The varying \(p\) is an involution. Use the [reflected action](reflection-on-the-two-half-imprimitive-family.md) with first-half size \(h=2b-1\). Zero is the fixed origin of its extended registration. Inserting fixed leaves into the numerical circle or deleting the fixed zero preserves reverse noncrossing for the square. The elementary pair rows, the reflection rows and the displaced positive rows therefore leave one free generator per transposition of \(p\), with old names
\[
             Y_{2i}=1,\qquad Y_{2i+1}=x_i,\qquad
             x_{pi}=x_i^{-1},\qquad x_i=1\ \text{if }p(i)=i .
\]
In particular both neighbours of each moving leaf have unit label.

Put \(u=(0\,1\,\cdots\,2b-1)\). The [remaining endpoint rows](the-old-endpoint-rows-as-a-single-permutation-commutator.md) use \(K=ug^{-1}u^{-1}g\) with weights \(Z_j=Y_{u^{-1}j}^{-1}Y_j\). On odd indices \(K\) induces \(q^{-1}p\), with weight \(x_i\). On even indices it induces \(sps^{-1}q\), with weight \(x_{s^{-1}i}^{-1}\). Reindex the even lane by \(j=s^{-1}i\) and invert its cyclic words. Thus all remaining rows are
\[
                  W(\alpha p;x),\qquad W(\beta p;x),
                  \qquad \alpha=q^{-1},\quad\beta=s^{-1}\alpha s .
\]
An index fixed by \(p\) has unit weight. Since \(p\) moves only live leaves, one may first restrict \(\alpha,\beta\) to their first returns on the live set, then apply \(p\) before each restricted move. Cycles wholly outside that set contribute the unit.

## Constructing the two first returns

Use \(Ti=i+1\bmod k\). For each \(i\), introduce two live sites \(R_i,L_i\), and a dummy immediately after each, denoted \(R_i',L_i'\). In decreasing order of \(i\), list
\[
                        R_i,\ R_i',\ L_i,\ L_i'.
\]
For every cycle \(C\) of \(\lambda\), put in one anchor support the four sites
\[
                        L_{Ti}',\ R_i,\ R_i',\ L_i
                   \qquad (i\in C).
\]
Each four-site interval is consecutive on the initial circle. The support partition is noncrossing because the \(\lambda\)-cycles are noncrossing in decreasing numerical order. Inside each \(C\) that order follows \(\lambda\). In one gap immediately after an \(R_i'\) of the support insert \(4|C|+1\) further dummy sites of the same support. Each primed site is still immediately after its live predecessor. Insert the fixed origin, with a fixed leaf, in a remaining gap after a primed site. The supports stay noncrossing.

The enlarged support has size \(8|C|+1\). On it let \(q\) be the odd-cycle square root of its reverse numerical rotation. Its original \(4|C|\) positions form a contiguous arc in the cyclic support order. Under \(\alpha=q^{-1}\) the first return to these positions is forward numerical order. Indeed the square root of the forward rotation on \(2d+1\) sites is the shift by \(d+1\). Sites \(0,\ldots,d-1\) are reached at times \(0,2,\ldots,2d-2\). Applying this after a cyclic shift proves the assertion for that arc. The first returns on the live sites are consequently
\[
\begin{aligned}
 \alpha_{\rm live}(R_i)&=L_i,& \alpha_{\rm live}(L_i)&=R_{\lambda i},\\
 \beta_{\rm live}(L_{Ti})&=R_i,& \beta_{\rm live}(R_i)&=L_{T\lambda i}.
\end{aligned}
\]
The second line shifts to the primed sites and back. Pair \(L_i\) with \(R_{\pi i}\) and fix the dummies. The left-bank words give \(W(\pi)\) and \(W(T\lambda\pi)\). Reindex \(R_{\pi i}\) by \(i\). Its weight is the inverse left-bank letter. On this bank the two permutations are \(\pi^{-1}\lambda\) and \(\pi^{-1}T^{-1}\). Inverting their words gives \(W(\lambda^{-1}\pi)\) and \(W(T\pi)\).

## Size and multiplicity

The outer site clock has length \(4h+2=8b-2\), and its compact four-colour table has \(16b-4\) tetrahedra. At a fixed template the numbered table recovers the outer registration and hence \(g,p,\pi\). By the [cyclic relabelling bound](exact-clock-orbits-of-the-three-involution-mother.md), an unmarked sphere has at most \(48(8b-2)\) such readings. Thus \(L\) successful leaf matchings at one template give \(S_{16b-4}\ge L/[48(8b-2)]\). There are only exponentially many numerical noncrossing \(\lambda\)'s. The reverse universal encoding therefore shows that unbounded log count per site for these fixed-template leaf matchings is equivalent to unbounded log count per tetrahedron for unrestricted spheres.

The [verifier](verify_alternating_leaf_commutator.py) builds the native endpoint permutation directly, evaluates its rows in the free basis, and compares the entire multiset up to inverse and cyclic start with both reduced presentations. Its cases include non-involutive partners, nested supports and a long anchor cycle.
