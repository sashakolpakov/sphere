# Two slots per packet realize every connected planar three-row test

Let \(W(v)\) give one positive relator for each cycle of a permutation \(v\), with one common free letter \(x_i\) per site. Products act from right to left. For every transitive pair \(U,V\) on \(k\) names satisfying
\[
                   |U|+|U^{-1}V|+|V|=2(k-1),
                   \qquad |w|=k-c(w),
\]
there are two fixed noncrossing perfect matchings on \(2k\) root sites and a fixed prefix on just the even sites with the following property. For every \(p\in S_k\), the aligned registration between their pairs has flag group exactly
\[
             \left\langle x_1,\dots,x_k\mid W(p),W(Up),W(Vp)\right\rangle .
\]
The target pairs are consecutive in the root order, independently of \(U,V\). The source matching depends only on \(U\) and the common clock. The prefix records \(V\). The two-slot construction works for all registrations, including those giving nontrivial groups. With one slot instead, at each fixed prefix the exact count of trivial registrations is a product of Catalan numbers.

The [two noncrossing triple partitions](two-noncrossing-triple-partitions.md) already realize every such test with three slots and no prefix. The [unrestricted reduction](universal-periodic-sphere-anchor.md) supplies connected planar anchors at linear size. The two-slot result identifies a smaller packet family in which a uniform exponential estimate, or a superexponential lower estimate on the best fixed fibre, would settle the corresponding unrestricted bound.

## The return presentation

On \(D=dk\) root sites let \(Z\) be the full numerical cycle. Take two oriented noncrossing partitions \(S,T\) into \(k\) blocks of size \(d\), viewed as permutations cycling their blocks in the given circular order. Put \(H=ZT^{-1}\). Write \(\preceq\) for absolute order, so \(b\preceq a\) means \(|b|+|b^{-1}a|=|a|\). Choose \(g\preceq H^{-1}\). An aligned registration \(K\) sends each \(S\)-block to its assigned \(T\)-block preserving the root-site residue modulo \(d\).

Use a second, private copy of all \(D\) sites. Let \(f\) act by \(Z\) on the root and by \(T^{-1}\) on the private sites, and let \(J\) exchange the copies by name. Extend \(g\) by the identity on the private sites. Set \(a=Jg,\ c=fa\). The matching \(s\) exchanges root \(i\) with private \(Ki\). Put \(b=a^{-1}s\). The three-colour anchor with rows \(1,a^{-1},c^{-1}\) is connected because \(f\) contains the root cycle and \(a\) crosses the copies. It is planar. In fact
\[
 c(a)=c(g|_{\rm root}),\qquad c(c)=c(Hg|_{\rm root}),\qquad
 c(ca^{-1})=1+k .
\]
The prefix equality and \(T\preceq Z\) give a sum of \(2D+2\). Its fourth row \(b\) therefore gives the [collapsed mother-group presentation](three-positive-cycle-systems-from-complementary-packet-transports.md) with \(W(b),W(s),W(fs)\) on the \(2D\) arrow letters.

From \(W(s)\), the private letter at \(Ki\) is the inverse of the root letter \(y_i\). Since \(K^{-1}TK=S\), the two-step returns of \(fs\) on the root follow \(ZS^{-1}\) and contribute \(y_i y_{S^{-1} i}^{-1}\) at step \(i\). The bipartite incidence graph between the cycles of \(S\) and of \(ZS^{-1}\) has one edge per site. It is connected since the two permutations generate \(Z\), and it is a tree by \(S\preceq Z\). The products of these differences around the \(ZS^{-1}\)-vertices are relators. Their products around each \(S\)-vertex, taken in \(S^{-1}\)-order, already telescope. Deleting leaves now forces each difference separately to be one. Conversely those individual equalities imply all the relators. This leaves one independent letter per source block.

Finally \(b\) acts by \(g^{-1}K\) on root sites and \(K^{-1}\) on private sites. Inverting each private relator and shifting its cyclic origin gives exactly the \(K\) cycle words on source-block letters. Thus the full presentation consists of \(W(K)\) and \(W(g^{-1}K)\), reading the source block of each visited site in both cases.

## Geodesics on packet names

Write each site as \((j,i)\), residue \(0\le j<d\) and name \(0\le i<k\). Let \(e=(0\,1\,\dots\,k-1)\). The root cycle advances \(j\), and at the last residue advances the name by \(e\). Between two successive positions of a given noncrossing block lie only whole blocks, so the residue advances by one at every step around that block. For the target block starting at \((0,i)\), write \((j,t_j i)\) for its site at residue \(j\). Use \(s_j\) for the analogous source coordinates. Set \(t_0=s_0=1\) and introduce the terminal convention \(t_d=s_d=e^{-1}\).

The root row \(H\) on a physical residue \(j>0\) is \(t_{j-1}t_j^{-1}\). On residue zero it is \(e t_{d-1}\). Therefore
\[
       |H|=\sum_{j=1}^d |t_{j-1}^{-1}t_j|.
\]
Since \(|T|=D-k\), the condition \(T\preceq Z\) is precisely that the displayed sum is \(k-1\). Thus the target partitions are exactly the \(d\)-step geodesics \(1=t_0\preceq\cdots\preceq t_d=e^{-1}\), and the same correspondence holds independently for the source.

Write \(g_j\) for the physical residue restrictions. A prefix of a permutation respects its cycle blocks, and each cycle interval refines independently. Hence \(g^{-1}\preceq H\) is equivalent to independently choosing one midpoint
\[
       \tilde t_j\in[t_{j-1},t_j]\quad(1\le j\le d).
\]
For \(j<d\), \(\tilde t_j=g_j^{-1}t_j\). For \(j=d\), \(\tilde t_d=e^{-1}g_0^{-1}\). For example, right multiplication by \(t_j^{-1}\) sends the segment with endpoints \(t_{j-1},t_j\) to the segment with endpoints \(H_j,1\) on each ordinary residue. At the wrap use left multiplication by \(e\). These are isometries of transposition distance.

The registration \(p\) sends \((j,s_j i)\) to \((j,t_jp i)\). In source-block names its two return families on residue \(j\) therefore have weights
\[
 h_j=s_j^{-1}t_j,\qquad \tilde h_j=s_j^{-1}\tilde t_j ,
\]
meaning \(W(h_jp)\) and \(W(\tilde h_jp)\). Here \(j=d\) represents physical residue zero and \(h_d=1,\ \tilde h_d=g_0^{-1}\).

## Two slots and one slot

Every transitive planar pair \(U^{-1},V^{-1}\) admits a full common upper cycle. The [transposition merger proof](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions) constructs it directly from the pair. The pair of inverses satisfies the same transitivity and length conditions as \(U,V\). Relabel once to make this cycle \(v=e^{-1}\), conjugating \(p\) by the same fixed renaming. For \(d=2\), take
\[
 (s_0,s_1,s_2)=(1,U^{-1},v),\quad
 (t_0,t_1,t_2)=(1,1,v),\quad
 (\tilde t_1,\tilde t_2)=(1,vV).
\]
The last midpoint is legal because \(|vV|=|v|-|V|\) and \(|(vV)^{-1}v|=|V|\). The four weights \(\tilde h_1,h_1,\tilde h_2,h_2\) are \(U,U,V,1\). The target joins \((0,i)\) to \((1,i)\). The root prefix acts by \(V^{-1}\) on residue zero and fixes residue one. The return presentation gives the claimed group, with no further condition on \(p\). The whole table has \(8k\) tetrahedra. At fixed \(U,V\), the even slots of \(K\) recover \(p\). A connected coloured table determines its fixed anchor identification from one dart image; allowing the four colours and both shores gives at most \(48(4k)\) readings per unmarked result.

At \(d=1\) the two rows on names are \(p\) and \(u=g^{-1}p\). Form the bipartite multigraph with their cycles as vertices and one edge per generator. The abelianized relators, after negating one shore, are the signed incidence rows, so the abelianization is free of rank equal to the cycle rank of this graph. Conversely every forest gives the trivial group by leaf elimination. In a tree component, \(pu^{-1}=g\) has one cycle: factor the cycles of \(p\) and \(u^{-1}\) minimally into transpositions. The factors connect the component and on its \(m\) edge names there are precisely \(m-1\) of them. They form a tree and their product is a full cycle. It follows that the forest condition implies \(|p|+|p^{-1}g|=|g|\). Conversely this equality implies \(p\preceq g\), hence \(p,u\) preserve every \(g\)-cycle and together act transitively on it. The edge and vertex counts on each such component give a tree. Thus exactly the absolute prefixes of \(g\) pass. Their number at fixed \(g\) is \(\prod_{B\in\operatorname{cyc}(g)}\mathrm{Cat}_{|B|}\).

## What an active prefix can add

Refine the target geodesic by inserting all \(\tilde t_j\). Refine the source by taking \(s_j\) at both the inserted stage and stage \(j\). This gives a pair of noncrossing \(2d\)-slot partitions with no prefix, with exactly the original \(2d\) comparison weights
\[
            1,\tilde h_1,h_1,\dots,\tilde h_d,h_d=1 .
\]
Each weight contributes all cycles of its product with \(p\). Thus the additional prefix system is an ordinary refinement of a [planar cyclic schedule](realizing-selected-permutation-cycles-in-the-six-word-action.md), even on disconnected systems.

More precisely write the displayed loop as \(1=V_0,V_1,\ldots,V_{2d}=1\). On every orbit \(O\) of the group generated by its weights,
\[
     \sum_{j=1}^{2d}|(V_{j} V_{j-1}^{-1})|_O=2(|O|-1),
\]
where \(|w|_O\) is transposition length on \(O\). To prove this, in the refined slot set let \(P,Q\) be the source and target block rotations. In source coordinates \(P^{-1}Q\) on one residue acts as \(V_jV_{j-1}^{-1}\) for the corresponding transition, including the wrap. The joint \(P,Q\)-orbits are the \(2d\) copies of each \(O\). On such a joint orbit both restricted permutations are noncrossing in the restricted circle, by deleting other sites. With \(M=2d|O|\), their common full upper cycle gives
\[
              |P|+|P^{-1}Q|+|Q|\le2(M-1)
\]
on this orbit. The reverse bound follows by factoring that three-step closed walk minimally into transpositions. Its transposition graph is connected. At least \(M-1\) factors first join different components of the graph of earlier factors and therefore join different cycles of the partial product. Every join needs a split since the walk ends at the identity. Equality follows. Here \(P,Q\) each have exactly \(|O|\) cycles; substituting their lengths gives the formula.

If a registration \(p\) moves between these orbits, sending the letter at \(i\) to the difference of the free potentials of the orbits of \(i\) and \(p i\) gives a nontrivial free image by telescoping, as in the [component test](two-noncrossing-triple-partitions.md#independent-pieces-and-where-assignments-can-vary). Otherwise the word presentation splits as a free product over the orbits. The proof identifies the exact variation available on each relevant factor. It leaves the number of successful registrations in a connected three-row fibre to be estimated.

The [regression check](verify_aligned_root_packet_returns.py) compares 119 degree-two transfers with the original native tables, including sphere recognition, and 180 general active packet tables with the predicted words and abelianizations. It also checks the one-slot forest criterion on 431 pairs.
