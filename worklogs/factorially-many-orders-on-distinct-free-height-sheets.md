# Two positive return words meet the same distinct free heights in arbitrary orders

For every full circular order \(R\) on \(m\) sites there is a six-word comparison whose group is exactly \(F_{2m}=\langle t_i,v_i:i\in\mathbb Z/m\rangle\). Two compulsory positive words in its Cayley complex have specified corners at the sheets \(t_i^{-1}\). On one word the corners occur in order \(R\), on the other in numerical order. Both words return to the identity between successive specified corners. Thus the matching is certified by equality and inequality of actual group elements. The two words have linear length. The full set of auxiliary words used to prove those equalities here has quadratic total length.

## The comparison on local circles

Write \(P(i)=i+1\), choose \(I\) with \(R=I^{-1}P^{-1}I\), and take any permutation \(\phi\) on these same sites. Use positive stations \(0_i,1_i,2_i,3_i\). The \(C\)-clock now has \(m\) *separate* circles, each visiting its four phases in that order. Place guard \(g_{p,i}\) immediately after \(p_i\) on its \(C\)-circle. The positive \(A\)-arrows are
\[
     3_{Pi}\longrightarrow 2_{\phi i}\longrightarrow 1_i
            \longrightarrow 0_{Ii}\longrightarrow 3_{P R i}.
\]
The return of \(A\) to phase zero is \(P^{-1}\) and its return to phase one is \(R\). Put \(g_{p,i}\) immediately before \(p_i\) in \(A\) for \(p=0,1,3\); put \(g_{2,i}\) immediately after \(3_i\). The before- and after-insertions belong to their indicated ends of the original arrows.

Use the [five-site local states](an-anchored-five-site-schedule-and-its-insertion-cost.md). After applying the local permutations rotate all \(a\)-names by the guarded \(A\), all \(c\)-names by the guarded \(C\), and exchange \(y_{1_i}\) with \(y_{3_{Pi}}\) for each \(i\). Other labels retain their indices. At the compulsory \(B\) stage keep every cycle. Pin every \(a\) except one by excursions using its physical \(B\) predecessor. The station edges of these excursions form the full guarded \(A\) circle with one edge omitted. Uniform \(H_1\) gives the full \(a\)-word and all \(x_jd_j\) bigons. All \(a\)'s are now trivial. The four guards and four variables per packet give \(28m\) names. The local switch counts are \(32m\) for the variables and \(8m\) for the guards. The \(8m-1\) out-and-back excursion edges give total transposition length \(2(28m-1)\), with transitivity on the whole name set. [Native comparison theorem](realizing-selected-permutation-cycles-in-the-six-word-action.md)

Place all phase-zero variables at \(H_3\) with the rest at \(H_2\), initially leaving every guard off. Keep the cycles at this stage. Advance the other phases to \(T\) without further retained comparisons. Keep phase zero at \(H_3\) and turn on each special guard \(g_{0,i}\). Its return is the literal triangle
\[
                 c_{g_{0,i}}\ a_{0_i}\ y_{0_i}.
\]
The \(A\) exit of that guard runs to its adjacent \(0_i\); the \(C\) exit of that station runs directly to its own guard. Advance all remaining variables to \(T\). Retain the small \(T\)-return through \(a_{1_i}\) for each \(i\). It visits exactly the two \(y\)-sites \(y_{3_{Pi}},y_{2_{\phi i}}\); all other symbols there are \(a\)'s. At \(L_1\) retain the even \(y\)-singletons and the bigons \((y_{1_i},y_{3_{Pi}})\). All \(y\)'s are therefore trivial and every \(c_{g_{0,i}}=1\).

Process the \(C\)-circles individually on the light arm. On circle \(i\) the active locations follow the order
\[
    g_{0,i},1_i,g_{1,i},2_i,g_{2,i},3_i,g_{3,i},0_i .
\]
For each consecutive \(l,r\) turn on \(r\), retain the row through \(c_r\), turn off \(l\), and finally close the last location. At a positive site the on and off states are \(L_2,L_3\). Take every full \(C_i\)-word at final \(L_3\), and finish the local path back to \(B\). During the sweep an unfinished *other* circle is attached to the \(A\)-path by its single special switch. A detour there traverses its entire \(C\)-circle. All the positive sites on that circle remain at \(L_1\), so its freely reduced detour is a cyclic conjugate of its full \(L_3\) word after suppressing \(a,y\) and \(x_jd_j\). A finished circle has no active guard and cannot cause such a detour. On the current circle the ordinary two-neighbour calculation therefore gives \(c_j=x_j^{-1}\) at each positive site, and \(c_{g_{p,i}}=x_{p_i}\) at each ordinary guard. The full retained \(C_i\)-word gives \(x_{0_i}=c_{g_{0,i}}=1\). In particular, the guard and variable before \(3_i\) give the physically short row
\[
                   (c_{3_i},x_{3_i},a_{g_{2,i}}).
\]
This row has exactly three original columns regardless of the order of the other stations.

## Free group and the based inverse

After those substitutions, the uniform zero-phase comparison traverses one short segment of the main \(C\)-return at a time because the positive \(A\) return at phase zero is \(P^{-1}\). The original \(c\)-slots on segment \(i\), in cyclic order, are
\[
        c_{g_{0,i}},\ c_{1_i},\ c_{g_{3,Pi}},\ c_{0_{Pi}}.
\]
The other symbols contribute the identity. It follows that \(x_{3_{Pi}}=x_{1_i}\). Put \(x_{1_i}=t_i\), \(x_{2_i}=v_i\). The second \(B\) circle on the \(C\)-bank runs in reverse numerical order through phases two and three. The contribution starting after its phase-two slot has successive factors
\[
  x_{2_i}x_{3_i}^{-1} x_{1_{P^{-1}i}}x_{2_{P^{-1}i}}^{-1}
                  = v_i v_{P^{-1}i}^{-1},
\]
which telescope. This circle persists at the zero-phase comparison. The \(B\) word on the \(A\)-bank has only \(a\)'s and complete \(d_jx_j\) blocks. These observations account for every retained row. Conversely assigning independent free generators to the \(t_i,v_i\), setting \(x_{3_{Pi}}=t_i\), and using the substitutions already derived satisfies each relator. This proves the exact free-group assertion.

Start the \(A\) word at its \(a_{1_0}\) corner at the identity. The phase-one block is \(a_{1_i}d_{1_i}x_{1_i}\), whose middle vertex after \(d_{1_i}\) is \(t_i^{-1}\). Each positive block returns to the identity. Start the main \(C\) word just before \(c_{0_0}\) at the identity. Its packet is
\[
          c_{0_i}\ y_{0_i}\ c_{g_{0,i}}\ c_{1_i}\ y_{3_{Pi}}\ c_{g_{3,Pi}},
\]
whose successive values are \(1,1,1,t_i^{-1},1,t_i\). Its vertex just after \(c_{1_i}\) is the same \(t_i^{-1}\), again returning to the identity. The two lists of negative heights have precisely \(m\) cross-list coincidences because the \(t_i\) freely generate. Rooting and marking the indicated corners recovers \(R\) from those two based lists; allowing origins costs at most polynomially in \(m\). The \((m-1)!\) full choices of \(R\) are all available.

There is an alternative to reading the \(d,x\) corner at the first word. Its \(a_{g_{2,Pi}}\) loop is also at the identity, immediately following the \(3_{Pi}\) block. The three-column light row above, based at that very loop, visits \(x_{3_{Pi}}^{-1}=t_i^{-1}\). Because \(A^2(3_{Pi})=1_i\) on positive sites, these loop positions have the required \(R\)-order as well.

The two Cayley word boundaries and the optional three-column rows have \(O(m)\) total incidences. This counts their characteristic cells and designated corners. It does not price fillings for the loops made when different corners meet in the development, or a triangulated spherical completion. The current proof uses \(O(m)\) light rows of length up to \(28m\). Neither that direct cost nor the free group alone establishes the desired sphere lower bound. The [checker](verify_local_circle_height_satellites.py) tests both based prefix lists, both \(y\)-rows, the local triangles and the full comparison words on 42 guarded systems.
