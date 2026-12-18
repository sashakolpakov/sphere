# Reading alternating Schreier insertions from a unique fixed point

For each \(j\ge1\) the following complementary actions of the mother group \(C_2*C_2*C_2\) produce at least
\[
 \frac1{48}\,\frac{1}{3j+1}\binom{3j+1}{j}
                    \frac{4}{3j+4}\binom{3j+4}{j}
\]
distinct unmarked spheres with \(8j+6\) tetrahedra. Their opposite rank parameters are \(j+1,j\). Each of the four return permutations has at most one fixed point, so the corresponding ranks from nonsingleton cycles are also linear.

Use sites \(0,1,2\), \(P=T=(0\,1\,2),\,S=(0\,1),\,R=(0\,2)\), with \(T=RS\). At each step use the [two-site insertion](a-two-edge-tree-extension-preserving-all-four-positive-returns.md) and then change chart to \((P,S,R)^\vee=(SP,S^{-1},R)\). In the current chart write \(F=SP\). Start at \(t=2\). Choose any \(u\ne t\) in the \(F\)-cycle of \(t\). Insert \(f,e\), in this order, after \(t\) in \(P\); insert \(e\) after \(Pu\) in \(S\), fix \(f\) in \(S\), and add \((e\,f)\) to \(R\). For the next step take \(t=f\). After an even \(2j\) steps the chart convention returns to its original side.

The seed's four positive systems normally generate. Insertion and chart change preserve the quotient of the point stabilizer by its return words. The two ranks
\[
 2g_0=h+1-c(P)-c(TP),\qquad 2g_1=h+1-c(SP)-c(RP)
\]
have the stated values by the cycle changes in the insertion theorem.

## Recovery on unnumbered sites

Undo the last chart change to view the output in the chart of its last insertion. In this chart \(RP\) has exactly one fixed site \(f\), and \(TP\) has none. At the first step the old \(RP\) fixes 2; lengthening its cycle at \(t=2\) removes this fixed point and creates the new singleton \(f\). The old \(TP\) has none. A chart change exchanges the two systems \(RP,TP\). The next insertion lengthens the cycle at \(t=f\) in its \(TP\), removing its unique singleton, and introduces exactly one fixed point in its \(RP\). The other two systems \(P,SP\) never gain a singleton: the two split cycles each contain an old and a new site, and the nonsplitting system just lengthens a cycle. These two also exchange positions at a chart change.

Read \(f\) as the unique fixed point and \(e=Rf\). Then \(t=P^{-1}f\) and the predecessor of \(e\) in \(S\) is the old \(Pu\). Delete \(e,f\), recover \(u\) with the old \(P^{-1}\), and repeat in the appropriate chart. This recovers the choices up to simultaneous renaming without storing the insertion sites. For either chart the [folded rank](free-words-on-a-folded-mother-group-comparison-tree.md) equals its \(g_i\) by normal generation. Removing at most one singleton edge reduces the cycle rank by at most one. The same rank conclusion holds for the fold using the other intermediate row, by the single-page rank formula.

## Counting the free choices

Let \(L_s\) be the length of the splitting cycle at the chosen site at step \(s\). Initially \(L_1=2\). The original \(P\)-cycle receives both new sites at step one, so \(L_2=5\). At any step the splitting cycle breaks into two. The part containing \(f\) has a length \(a\) ranging from 2 to \(L_s\), with exactly one choice of \(u\) for each length: its old sites are the interval from \(Fu\) through \(t\). At step \(s+1\) this part is a \(P\)-cycle in the exchanged chart, and is lengthened by exactly two at \(f\). At step \(s+2\) it is again the splitting cycle, containing the new distinguished site. Thus the choice at \(s\) is equivalent to choosing
\[
                     4\le L_{s+2}\le L_s+2 .
\]
This statement also records the last two choices by their resulting cycle lengths if the run stops. The odd and even choices are independent. In particular the entire list of integers is invariant under site relabelling. The inverse above shows that two distinct lists cannot give the same named-colour table up to isomorphism.

For one parity put \(A=L-2\). The new value is \(A+2-d\) with \(0\le d\le A\). Starting with \(A+1\) pending roots of an ordered forest, skip \(d\) leaves and make the next pending vertex internal with three ordered children. The number of pending slots becomes \(A+3-d\). After the last decision fill the unused slots with leaves. Reading nodes in preorder is the inverse, so \(j\) choices count ordered forests with \(A+1\) roots and \(j\) ternary internal nodes. Their generating function is \(F^{A+1}\), where \(F=1+xF^3\). By coefficient extraction, with \(r=A+1\), the count is
\[
 [x^j]F^r=\frac{r}{3j+r}\binom{3j+r}{j}.
\]
The two initial root counts are 1 and 4. The product of the two coefficients is the **exact** number of distinct outputs up to simultaneous conjugacy in this family. The [native reading](exact-clock-orbits-of-the-three-involution-mother.md#an-inverse-from-the-named-schreier-table) gives \(2h=8j+6\) tetrahedra and at most 48 choices of colours and shore on an unmarked output. This proves the stated lower bound. The product grows as \(\Theta(j^{-3}(27/4)^{2j})\), exponential at this size. Both the forward choices and all inverse multiplicities are accounted for.

[Verification from the permutation triples](verify_unique_point_alternating_insertions.py) renames the sites without keeping the insertion order and recovers the choice lengths from the final table. It also compares the number of outputs with the two forest counts.
