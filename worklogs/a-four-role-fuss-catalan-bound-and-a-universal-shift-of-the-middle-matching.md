# A four-role Fuss–Catalan bound and a universal shift of the middle matching

On four copies \(z_i,u_i,v_i,x_i\) of a \(d\)-site index set, let
\[
 T:z_i\longmapsto u_i\longmapsto v_i\longmapsto x_i\longmapsto z_{ri}.
\]
The \(z\)- and \(x\)-actions of \(A\) are arbitrary permutations \(g,s\). On the middle two roles let \(A(u_i)=v_{fi}\), \(A(v_i)=u_{f^{-1}i}\). All references to success use the [native first returns](a-universal-two-word-return-test-in-the-one-tetrahedron-sphere.md) of \(a,w=tat^{-1}at\).

* With \(f=1\), the number of successful connected actions is at most \((2d+1)^{-1}\binom{3d}{d}\), allowing **arbitrary** \(g,s,r\). Every successful chart determines a minimal factorization of its full \(r\)-cycle into three permutations.
* On the diagonal \(g=s=f\), the family contains, with degree multiplied by four, every native two-word stabilizer quotient. The transfer recovers the original permutation action after at most four choices. It works for arbitrary filled groups.

## The bound when the two middle sites are paired at their own index

Collapse the three internal \(T\)-arrows at each index. Write \(G_i,S_i\) for the \(g,s\)-arrows, \(y_i\) for the \(u_i\)-to-\(v_i\) loop, and \(R_i\) for the \(T\)-arrow from \(x_i\) to \(z_{ri}\). The \(A\)-returns fill the \(g,s\)-cycles and identify the reverse middle arrow with \(y_i^{-1}\). In sheet coordinates \(W\) acts by \(g\) on \(u\), by \(s\) on \(v\), and alternates \(z,x\). Its two-step return on \(z\) is
\[
                            B=r s r^{-1}g r .
\]
Call the \(G,S,y\) presentation with the \(W(u),W(v)\) rows the inner presentation. It has \(m=o(g,s)\) components. The total mod-two first Betti number of those components is \(2\beta\), with
\[
                          \beta=d-c(g)-c(s)+m .
\]
Indeed setting \(y=1\) leaves the cycle-incidence graph of \(g,s\), since the \(W(u),W(v)\)-rows now repeat filled \(A\)-cycles. In abelianization the remaining equations just sum the \(y_i\)'s at each vertex of this bipartite graph. Its incidence matrix leaves another \(\beta\) independent classes. Adding the \(d\) remaining \(R\)-arrows to a connected full table contributes \(d-m+1\) generators. The \(c(B)\) outer rows can lower the abelian rank by at most \(c(B)\). Hence the total first Betti number satisfies
\[
                        b_1\ \ge\ 2\beta+d-m+1-c(B).
\]

Set \(s=1\) temporarily. The \(W(v_i)\)-singletons kill \(y_i\). The inner presentation has one simply presented component per \(g\)-cycle. The outer transition from \(x_i\) uses \(R_i\) once, while its subsequent reverse and forward \(R\)-arrows cancel at a fixed \(x\)-site, leaving only paths inside the \(g\)-cycle. The resulting graph of the \(g\)-cycles with its remaining outer-edge cycles is equally the incidence graph of \(g,B_0\), where \(B_0=gr\). Write \(D_0=o(g,r)\). Its total free rank is
\[
                        b_0=d-c(g)+D_0-c(B_0).
\]

Restore \(s\). Then \(B=\theta B_0\) with \(\theta=r s r^{-1}\). Factor \(\theta\) into \(|s|=d-c(s)\) transpositions using a tree on each cycle. Of the successive transpositions let \(M\) be the number merging cycles of the evolving \(B_0\), so \(c(B)=c(B_0)+|s|-2M\). At least \(D_0-1\) are mergers, since the transpositions must connect the original \(\langle g,r\rangle\)-orbits in a transitive final action. Indeed joining distinct unions of those orbits necessarily joins distinct permutation cycles, and adding \(\theta\) yields the same orbit partition as adding \(s\) when \(r\) is present.

Substitution, using \(\beta=|s|-c(g)+m\), gives
\[
            b_1\ \ge\ b_0+\beta+2M+1-D_0
                 \ \ge\ b_0+\beta+D_0-1.
\]
Success forces \(D_0=1,\ b_0=0,\ \beta=0,\ M=0\). In particular \(g,B_0\) have a connected tree as incidence graph. The product \(r=g^{-1}B_0\) is a full cycle. Indeed the minimum transposition decompositions of its two factors together give a connected tree of \(d-1\) edges. Multiplying its edges in any order successively joins distinct cycles. Since \(M=0\), we also have \(|B_0|=|\theta|+|B|\). Altogether
\[
                   r=g^{-1}\theta^{-1}B,\qquad
                    |g^{-1}|+|\theta^{-1}|+|B|=d-1.
\]
The three factors recover \(g,s,r\) up to simultaneous conjugacy.

For clarity, the bound for such factorizations can be counted directly. Join each site to its three cycle vertices, coloured by factor, with the given cyclic orders at the cycle vertices. The three factors are transitive because their product is full. The length sum makes this incidence graph a tree. Root at a site and order its incident colours by their fixed colour order. A cycle vertex with a parent site carries a linearly ordered list of new sites in its cycle order. Each new site has two further cycle children, of the other two colours in specified order. With a variable \(z\) per new site the common generating function of a cycle branch satisfies \(C=1/(1-zC^2)=1+zC^3\). A whole rooted tree has generating function \(zC^3=C-1\). Its degree-\(d\) coefficient is \((2d+1)^{-1}\binom{3d}{d}\) by formal Lagrange inversion. Forgetting the chosen site can only decrease the inventory.

## The diagonal matching transfers an arbitrary native action

Now put \(g=s=f\), retaining arbitrary \(f,r\). After the same three internal \(T\)-contractions, write \(Y_i:i\to fi\) for the \(u_i\)-to-\(v_{fi}\) arrow. On \(u\) the native permutation acts by \(g f^{-1}=1\), and its singleton at \(u_{fi}\) reads \(Y_i^{-1}G_i\). On \(v\) it acts by \(f^{-1}s=1\), and its singleton at \(v_i\) reads \(S_iY_i^{-1}\). Thus \(G_i=S_i=Y_i\) for every \(i\). The \(A\)-rows give one full return along each \(f\)-cycle, with duplicate copies removable. The remaining \(R_i:i\to ri\) are free before the outer returns.

In the \(z\)-to-\(x\) half of \(W\) the lifted path from index \(i\) reads \(Y_iY_{fi}\) and ends at \(f^2i\). The \(x\)-to-\(z\) half is the ordinary five-step walk \(t,a,t^{-1},a,t\) with \(a=f,t=r\). Closing those alternating steps therefore gives *precisely* the first returns of \(a^2 w\) in that \(d\)-sheet action. This is an equality of based presentations, including changes in cycle lengths and all return conjugates.

In the free group the basis change \(t\mapsto a^2t,\ a\mapsto a\) sends \(w\) to \(a^2 w\). With words traversed in their written order and permutations acting on the left, the transition for \(a^2t\) is \(r f^2\). Consequently, for any input \(A_0,T_0\) take
\[
                            f=A_0,\qquad r=T_0 f^{-2}.
\]
The four-role filled group is isomorphic to the input filled group. The construction preserves transitivity, since after contraction \(\langle f,r\rangle=\langle A_0,T_0\rangle\). It also preserves the unfilled action record. The role labels define a map to the fixed four-site action \(A=(u\,v),T=(z\,u\,v\,x)\). On a transitive output, such a map is determined by the image of one site, with at most four choices. With that map, \(A|_z\) reads \(f\), \(T^4|_z\) reads \(r\), and their product \(r f^2\) restores \(T_0\). In particular an exponential bound on the diagonal would imply an exponential bound on the unrestricted native sphere count. The [native verifier](verify_four_role_fuss_catalan_transfer.py) checks the rank inequalities and compares the two reduced lifted words at each original site.
