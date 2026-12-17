# Recording a numerical permutation before testing the remaining heights

Let \(I,\phi\) be arbitrary permutations of \(m\) numerical positions, and let \(P\) be their numerical successor. A guarded comparison with \(4m\) variable stations records \(I\) up to \(m\) readings. Its middle phase order \(\phi\) can be changed independently. For the specialization \(I=\phi=M\) with \(M\) a perfect matching, six uniform comparison stages give the exact group
\[
                       *_{\{i,Mi\}}(\mathbb Z*C_2).
\]
This gives two generators and the actual torsion relation for each pair, on all \((m-1)!!\) inputs. Additional mixed comparisons are needed to obtain sphere inputs from this table.

## The two numerical orders and their pointwise correspondence

The variable sites are \((i,p)\) with \(0\le p<4\). The positive clock \(C\) visits phases \(0,1,2,3\) at \(i\), then starts at \(Pi\). The other positive clock has arrows
\[
  3_i\longrightarrow 2_{\phi i}\longrightarrow 1_i\longrightarrow
  0_{I i},\qquad 0_j\longrightarrow 3_{I^{-1}P^{-1}j}.
\]
Thus its return to phase zero is \(P^{-1}\) and its return to phase one is \(I^{-1}P^{-1}I\). Number all \(n=4m\) positive stations in cyclic \(C\)-order with the last station \(n=0_0\). Install the ordinary guard \(-j\) after \(j\) in \(C\) and before \(j\) in \(A\), for \(1\le j<n\). Install the special guard 0 before the first positive station in \(C\), and before \(n\) in \(A\).

Use the original five-letter local table with labels \(a,c,x,d,y\). The numerical permutation acts by the guarded \(A,C\) on the first two letters and by \(\Pi=(1_i\ 3_i)_{i}\) on the indices of \(y\). It fixes the other letters. Take the usual local steps in the order \(B,H_1,H_2,H_3,T,L_1,L_2,L_3,B\). A raw permutation applies the local states first and the numerical permutation second. [Original local table](an-anchored-five-site-schedule-and-its-insertion-cost.md)

Write \(z_i=a_{1_i}\) and \(b_i=y_{3_i}\). At \(B\), one row reads the \(z_i\) in order \(I^{-1}P^{-1}I\). A separate row reads the \(b_i\) in order \(P\). Indeed the first positive bank follows \(A\). The second, after suppressing its guards, follows \(C\Pi\), whose main cycle visits \(0_i,1_i,0_{Pi}\). Its passage through \(1_i\) reads \(b_i\). At \(T\) with the special switch active, the first positive bank has a separate two-station return \((1_i,2_{\phi i})\) for every \(i\). Its raw word reads
\[
             z_i\ b_i\ a_{2_{\phi i}}\ y_{2_{\phi i}}
\]
with intervening ordinary \(a\) guards. The special guard lies on the main positive orbit, since it precedes \(n\) of phase zero. These individual rows give the pointwise correspondence between the two numbered lists. Permutations with the same reading differ by a member of the cyclic centralizer of \(P\). Thus at most \(m\) choices of \(I\) give a fixed pair of rooted lists and their identification. Selecting the two lists, their direction and origin, and marking the individual local rows costs \(O(B+\log m)\) bits in \(B\) retained columns.

Pin every \(a\) except the \(z_i\) and the special \(a_0\) by an out-and-back excursion at its physical \(B\)-predecessor. At uniform \(H_2\), the predecessor of \(y_{1_i}\) is \(c_{3_i}\). Excursions there pin these \(m\) unused markers. The station edges form a tree. Start with the guarded \(A\)-cycle missing the edge into the special \(a_0\). For each disjoint path from \(3_i\) via \(2_{\phi i}\) to \(1_i\), including its guard vertices, remove its last edge and adjoin \(3_i\)--\(1_i\). This restores a tree each time. The local steps in each variable connect its five names, and the two guard steps connect its two names. With \(n\) guards the total switch length is \(8n+2n+2(2n-1)=2(7n-1)\), exactly the length required on the \(7n\) names. [Realization of selected returns](realizing-selected-permutation-cycles-in-the-six-word-action.md)

At \(H_1\) retain the \(x_j,d_j\) bigons. At \(L_1\) the even \(y\)'s are singleton rows, and every odd pair gives the bigon \((y_{1_i},b_i)\). With the excursion pins this kills all \(y\)'s. The local \(T\) rows then kill each \(z_i\). Use the ordinary light sweep after uniform \(L_1\), with the special guard closing just after station 1 opens. At uniform \(L_3\) retain both full bank rows. Its \(A\) row contains only \(a\)'s and complete \(d_j x_j\) pairs, and hence kills \(a_0\). Its \(C\) row contains every guarded \(c\) once. The light sweep now gives
\[
      d_j=x_j^{-1},\quad c_j=x_j^{-1},\quad c_{-j}=x_j\ (j<n),
      \qquad c_0=x_n.
\]
The last equality comes from that full \(L_3\) row. At the end of the heavy sweep keep only \(n\) at \(H_3\), all other stations at \(T\), and open the special guard. The row through \(c_0\) visits no other \(c\) and has only whole \(x,d\) pairs. Indeed the \(C\) exit at the last gate goes directly to the special guard. The other arc goes through the \(A\Pi\) bank returning to phase zero at \(n\), whose immediate incoming guarded edge is the special one. Thus \(c_0=x_n=1\).

The numerical marks permit a physical deletion from both sides. Keep two consecutive snapshots of the small \(T\) rows. The ordinary \(a\) pins and the even \(y\) pins turn both into \((z_i,b_i)\). Erase the unmarked \(y_{1_i}\) at \(L_1\) from its excursion, turning the \(L_1\) bigon into a \(b_i\) singleton. It erases \(b_i\) on the adjacent later \(T\) copy and leaves a \(z_i\) singleton. The two singletons erase these names forward on the light arc, as far as the protected \(B\) readings. The earlier \(T\) copy keeps the pointwise correspondence and erases identical aligned copies backwards. From the moment station \(1_i\) opens to \(H_3\) until it reaches \(T\) and stays there, its physical \(a\)-step always goes directly from \(z_i\) to \(b_i\), including at nonuniform snapshots. Because each physical permutation has each site just once, retaining any subset of whole cycles keeps or omits these two occurrences together. Their order around either variable is therefore the same reverse chronological order back to that opening. This proves the required consecutive-sector condition at both ends of every deletion. Early boundedly many complete snapshots have \(O(n)\) marker occurrences. The two-roster readout and all its surviving \(z,b\) occurrences at later times cost \(O(n)\) when phase one is opened early. Long \(c\)-passages through twinned odd indices can still contribute to the total. [Native aligned-copy rule](projecting-chord-relations-along-a-spanning-tree-of-pins.md#erasing-an-aligned-copy-of-an-arbitrary-relator)

## The exact group of six uniform stages

Suppress guards and write \(D=\operatorname{diag}(A,C)\) on two state copies of the positive stations. For an opened set \(O\) and closed set \(L\subseteq O\), let \(J_S\) exchange the two states over \(S\). The heavy routing on the reduced table is
\[
                    D J_L\operatorname{diag}(1,\Pi)J_O .
\]
An \(A\)-arrow has weight 1. A \(C\)-arrow from \(j\) to \(Cj\) has weight \(g_j=x_jx_{Cj}^{-1}\), including at the split special seam. This uses the departing ordinary \(c\)-guard and the arriving \(c\)-name. Thus one obtains the actual cyclic words by multiplying these weights over the return orbits.

Now take \(I=\phi=M\) a fixed-point-free involution. Write \(b,h,t\) for \(H_2,H_3,T\), respectively, in the next table. Retain all cycles of the six stages in the indicated order, and the endpoint, seam and light rows specified above. The subscript of a \(g\) specifies its phase; \(gi\) in a label below simply uses the numerical position displayed as an argument. The following representatives give the new equations at each stage.

| Stages in phase order 0,1,2,3 | Representative return factors | Consequence |
| --- | --- | --- |
| \(bbbb\) | \(g_2(i)g_1(i)\) | \(x_{1_i}=x_{3_i}\) |
| \(hbbb\) | \(g_0(i)g_3(i)\) | \(x_{0_i}=x_{0_{Pi}}=1\), using the seam |
| \(hhbb,htbb\) | \(g_3(i)g_3(Mi)\) | \(u_{Mi}=u_i^{-1}\) |
| \(hthb\) | \(g_3(i)g_2(i)g_0(Mi)g_1(Mi)\) | \(w_{Mi}=u_i^{-1}w_i u_i^{-1}\) |
| \(hthh\) | \(g_2(i)g_2(Mi)\) | \(w_{Mi}=w_i^{-1}\) |

Here \(u_i=x_{1_i}\) and \(w_i=u_i x_{2_i}^{-1}\), so in increasing phase order the four weights are \((u_i^{-1},w_i,w_i^{-1},u_i)\). To see that the table gives *all* relations, start with \(bbbb\). Its remaining \(C\)-cycle alternates \(g_3(i),g_0(Pi)\), so its word telescopes using \(x_{1_i}=x_{3_i}\). At \(hbbb\) the old \(g_2g_1\) bigons persist. At \(hhbb\) the two other possibilities are \(g_0(Mi)g_0(i)\) or \(g_2(i)g_1(i)\). At \(htbb\) the second type of orbit has the weights \(g_1(i)g_2(i)g_0(Mi)g_1(Mi)g_2(Mi)g_0(i)\). At \(hthb\) the second word is obtained by interchanging the paired endpoints in the displayed relation and cyclically rotating. At \(hthh\) its complementary word has the triples \(g_3(i)g_0(i)g_1(i)\) and \(g_3(Mi)g_0(Mi)g_1(Mi)\). These follow by the two-state permutation above. The compulsory \(B\) words contribute just the same \(C\Pi\) words as \(bbbb\) after the light substitutions.

For one representative of each pair introduce \(s_i=w_i u_i^{-1}\). Eliminating the two mate names gives exactly \(s_i^2=1\); \(u_i\) is unrestricted. Thus the independently produced involutions are genuine in this precise capped presentation. Imposing more mixed stages may impose relations between them. To obtain the desired lower bound this route still requires an additional family of actual returns yielding a finite group for sufficiently many inputs, at total native observation cost smaller than the logarithm of their count.

The [checker](verify_exchanged_odd_markers.py) verifies 60 guarded tables. It tests the actual excursion tree, both numerical rosters, every light row, both seams and the heavy routing. In the matching cases it checks every reduced uniform word in the stated free product and checks that each claimed defining relation occurs.
