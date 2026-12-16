# Two independent matchings in a signed return table

Use independently named rows and columns. The four bijections from rows to columns are \(p_0,p_1,p_2,p_3\). In coordinates with \(p_0=1\) these are respectively \(1,a,Q,r\), and the two pairs of map rotations are \((a,b=Qr^{-1})\) and \((Q,d=ar^{-1})\). For each row the mixed relator, on column symbols, is
\[
                D_{p_1i}D_{p_0i}^{-1}D_{p_2i}D_{p_3i}^{-1}.
\]
The [one-colour test](positive-rim-shuffles-in-imprimitive-sphere-actions.md) uses one class of rows with repeated entries. Here both classes can be changed at once, including when either change alone disconnects the rim.

## A fixed integer matrix and its full set of completions

Write \(P_j(i,x)=1\) if \(p_j(i)=x\), and zero otherwise. Keep \(p_3\) and
\[
                             J=P_1+P_2-P_0
\]
fixed. In a row with \(p_0=p_2\) one can move these equal entries together by exchanging their column assignments with other such rows. This keeps \(J\) fixed. The same assertion holds for simultaneous moves of \(p_0=p_1\). Every alternating sequence of these operations preserves the same matrix in the separately named row and column sets. Admissible moves in the normalized permutation model are instances of these operations, up to changing coordinates.

The following parametrizes *all* completions of a realizable \(J\), with no connectivity or sphere assumptions. Negatives of \(J\) form a partial matching. They are precisely the rows where \(p_0\) differs from both other entries, and determine \(p_0\) there. The two positive units in such a row determine the unordered values \(p_1,p_2\), including the possibility that they agree. Choose their ordering in each such row. Every remaining row has just one positive unit, in column \(j_i\). Choose a partition of these rows into \(U,V\). On \(U\) prescribe \(p_1(i)=j_i\) and require \(p_2(i)=p_0(i)\). On \(V\) prescribe \(p_2(i)=j_i\) and require \(p_1(i)=p_0(i)\). Rows with three equal entries permit either choice. These ordering and partition choices use at most one bit per row.

Discard choices in which either partially prescribed \(p_1,p_2\) repeats a column. Let \(C_U\) be the unassigned columns of \(p_2\), and \(C_V\) those of \(p_1\). Discard the choice unless these sets partition the columns left available for \(p_0\). All completions of this choice are given by two independent bijections \(U\to C_U\) and \(V\to C_V\), each used for both of its identical entries. The prescriptions give three bijections and the required \(J\), and reading \(p_0\) recovers the two choices. Enumeration across different partitions can repeat a completion when a row has three equal entries. The choice of partition stays fixed in the next test.

## A single scalar test for both bijections

Suppose one completion of the chosen ordering and partition is a sphere with full rim. Use its \(p_0\) to identify the column and row names, so \(U\subseteq\operatorname{Fix}Q\), \(V\subseteq\operatorname{Fix}a\) and now \(C_U=U,C_V=V\). Write \(t,u\) for arbitrary permutations supported on \(U,V\), respectively. In the original names the new columns have \(p_0'=tu,p_1'=ua,p_2'=tQ,p_3'=r\). On renaming the columns by \((tu)^{-1}\) this becomes
\[
            a'=t^{-1}a,\qquad Q'=u^{-1}Q,\qquad r'=t^{-1}u^{-1}r.
\]
Require \(r'\) full. With \(c(x)\) denoting its cycle count, define
\[
\begin{split}
 E_R(t)&=c(t^{-1}a)+c(bt)-c(a)-c(b),\\
 E_B(u)&=c(u^{-1}Q)+c(du)-c(Q)-c(d).
\end{split}
\]
Then \(E_R(t)+E_B(u)\le0\), and the new registration gives a sphere **exactly when the sum is zero**. Restricting \(a,b\) to their first returns on \(U\), and \(Q,d\) to their first returns on \(V\), gives the same respective differences. The full-rim condition can likewise be checked by the first return to \(U\cup V\) if nonempty.

To prove this, conjugate the new red pair by \(u\). It becomes \((t^{-1}a,bt)\), since \(a\) commutes with \(u\) and \(t,u\) have disjoint supports. Conjugate the new blue pair by \(t\). It becomes \((u^{-1}Q,du)\) because \(Q\) commutes with \(t\). Thus each map's face cycles have their original count. Their vertex-cycle counts change by the two indicated amounts. In the original column names the new raw square relator in a row of \(U\) reduces to \(D_{a i}D_{ri}^{-1}\), and that in a row of \(V\) reduces to \(D_{Qi}D_{ri}^{-1}\). These were the old reduced words too, while all other rows are untouched.

Let \(v\) and \(v'\) be the numbers of red and blue map components added together before and after the changes. Identifying all incidence-graph vertices gives the raw group on the column symbols and mixed square words above. For a connected incidence graph this group is the free product of its true mixed quotient and a free group of rank \(v-1\); this follows by attaching a star through all its vertices, or by a spanning-tree basis change. Both incidence graphs are connected since their rims are full. The original raw group is free of rank \(v-1\). The new raw group is identical, hence \(v'\le v\). Its true mixed quotient is a free subgroup and is trivial when \(v'=v\), by abelianizing the free product. The map Euler equations give
\[
                  E_R(t)+E_B(u)=2(v'-v)-2(g'_R+g'_B),
\]
where each genus is summed over the corresponding components. Equality to zero therefore gives planar maps and a trivial mixed quotient, the sphere criterion. Conversely these conditions give equality of raw and graph free ranks and hence a zero sum.

Both differences can be nonzero in a successful output. On four sites take \(r=(0123),a=(02),Q=1\). Its original two orders \(a,b^{-1}=r\) are noncrossing, so it is a sphere. Take \(t=(02)\) and \(u=(13)\). Then \(E_R=2,E_B=-2\) and \(r'=(0321)\). Either change on its own splits the rim into two cycles. This exchange transfers a red component split to a blue join while retaining a sphere. It uses a bounded number of slots; the theorem supplies a full-cycle and two cycle-count tests for any number of slots.

More generally let \(r\) be the full standard order on \(4k\) sites, \(Q=1\), and \(a=t=\prod_{j=0}^{k-1}(4j,4j+2)\). Use \(u=\prod_j(4j+1,4j+3)\). The disjoint chords of \(a\) are noncrossing, so the input is a sphere. The pair \(t^{-1}a=1,bt=r^{-1}t\) gains \(k\) cycles in each permutation because the chords split the full cycle without crossing. The \(k\) chords of \(u\) join the \(k\) interior cycles of \(d=tr^{-1}\) individually to its one exterior cycle, and \(u^{-1}Q\) loses \(k\) cycles. In \(r'\) the traversal in one block starts at \(4j+2\), then visits \(4j+1,4j,4j+3\), and proceeds to \(4(j+1)+2\) cyclically. Thus the new rim is full and the differences are \((2k,-2k)\).

## Static components and the cycle-count interface

For nonempty \(T=U\sqcup V\), keep the edges of the bipartite row-column graph belonging to the partially prescribed bijections, including every \(p_3\)-edge. A positive row retains the edge to \(j_i\) and a negative row retains all its known endpoints. Thus its uncoloured connected components are intrinsic to \((J,p_3)\), independent even of the chosen assignment of colours to the surviving entries, when every positive row has been assigned to \(U\) or \(V\). The result below allows any disjoint marked subsets in a successful input, with all other entries prescribed.

On the marked sites let \(A\) act by the first return of \(a\) on \(U\) and of \(Q\) on \(V\); let \(B\) similarly use \(b\) and \(d\). Write \(H=r|_T\) for the common rim's first return. The static components on marked rows are exactly the orbits of \(F=BA,K=A^{-1}H\). If \(o\) is the number of joint \(A,B\) orbits, there are precisely
\[
                              h=1+c(F)-o
\]
such static components, and every static component meets a marked row. In particular the bipartite incidence graph between the marked map components and static components, with an edge for every \(F\)-cycle, is a tree.

First, marked row \(i\) reaches the three marked columns \(Ai,B^{-1}i,Hi\) through prescribed edges. For \(Ai\) follow the appropriate \(p_1\) or \(p_2\) and use \(p_0\) at internal visits. A return walk of \(a\) from \(U\) avoids \(V\), which \(a\) fixes pointwise, and similarly for \(Q\) from \(V\). For \(B^{-1}i\) follow \(b^{-1}=rQ^{-1}\) from \(U\), alternating prescribed \(p_3\) edges and backwards \(p_2\) edges at internal visits. The first \(Q^{-1}\) is the identity since \(Q\) fixes \(U\), and an internal column outside \(U\) has a prescribed incoming \(p_2\). Use \(d^{-1}=ra^{-1}\) from \(V\) in the same way. Finally alternate \(p_3,p_0\) until \(Hi\). These rim segments and the paths to marked columns \(Ai\) also show every static component meets some marked row. Therefore each static component is a union of joint \(F,K\) orbits. The bipartite incidence graph between \(\langle A,B\rangle\) and \(\langle F,K\rangle\) orbits, joined by the \(F\)-cycles, is connected since \(H=AK\) is full. Hence the number of static components is at most the number of \(F,K\) orbits, itself at most \(1+c(F)-o\).

For the reverse bound, each connected marked submap, red or blue, contributes one independent potential per face modulo a constant. Here is the transfer into the static graph. For a red component choose arbitrary rational values on its marked faces (cycles of \(F\) in the component), and zero on all other original red spheres. Use their preceding-side values \(z_i\) on full edges as in the [sector calculation](sector-potentials-and-interval-splices-in-the-split-return-model.md). Off this marked submap both sides of each edge lie in one sector. Then \(z_{ai}-z_i=z_{b^{-1}i}-z_i=\delta_i\) is supported on its marked edges, and, writing \(f_i\) for the following-side face value, its value there is \(f_i-f_{A^{-1}i}\). The derivative vanishes identically exactly for constant face assignments, because \(\langle A,F\rangle\) is transitive on this marked submap. Since \(Q\) fixes the support of \(\delta\), the mixed relations vanish on \(z\) additively: their value is \(\delta_i-\delta_{Qi}\). Trivial rational first cohomology gives \(z_i=u_{\mathrm{red}(i)}+y_i\), with \(y\) constant on each blue component. Consequently \(y_{ai}=y_{ri}=y_i+\delta_i\) and \(y_{Qi}=y_i\). Giving column \(i\) the value \(y_i\) and row \(i\) the value \(y_{ri}\) makes both ends of every prescribed edge equal. This also applies to a blue marked component by exchanging \(a,Q\) and \(b,d\). Its derivative is supported on its blue marks. The derivative spaces from all marked components have disjoint supports and combined dimension \(c(F)-o\). They factor through functions on the static components by taking the difference between the row and column values at each \(i\); constant functions have zero difference. This proves the required lower bound \(1+c(F)-o\). Equality throughout the earlier inequalities proves the partition and tree statements.

The [verifier](verify_two_matching_completions.py) reconstructs the signed-matrix fibres independently of the tests and compares simultaneous full-rim completions with direct native sphere recognition. Through four sites it checks all 4,436 signed-matrix classes, 494 full-rim moves and 2,082 static decompositions. It also checks the transfers through seven four-site blocks.
