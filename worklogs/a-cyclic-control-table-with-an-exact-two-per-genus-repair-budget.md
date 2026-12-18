# A cyclic control table with an exact two-per-genus repair budget

Let \(T\) be a full permutation on \(d\) names and \(P\) a fixed-point-free involution. Write \(g\) for the nonnegative integer given by
\[
                        c(P)+c(PT)=d+1-2g.
\]
It is the genus in the permutation Euler formula for \(P,PT\), since their product is \(T\). The table below keeps the entire matching \(P\) in \(13d\) positive occurrences. Its commutator count falls short of the sphere test by exactly \(2g-2\). Choosing a tree of matching edges makes the *nonabelian* normal-generation part of a proposed repair automatic.

Take four letters \(a_i,b_i,c_i,u_i\) per index and four positive cyclic words
\[
 \begin{array}{ll}
 L_i=a_i b_i c_i, & S_i=a_i b_i c_{Pi}u_i,\\
 H_i=a_i b_i c_{PTi}u_{Ti}, & Z_i=b_i a_{Ti}.
 \end{array}
\]
Use roles \(0,1,2\) in \(L\), \(3,4,5,6\) in \(S\), \(7,8,9,10\) in \(H\), and \(11,12\) in \(Z\). The row permutation \(t\) rotates each word as written. For the letter permutation \(v\) take cyclic lists in role orders
\[
            a:(0,3,12,7),\quad b:(1,4,11,8),\quad
            c:(2,5,9),\quad u:(6,10),
\]
with the indices dictated by the actual letter.

Before any repair, \(C=t^{-1}vtv^{-1}\) satisfies
\[
                  c(C)=4d+3+c(P)+c(PT)=5d+4-2g.
\]
Here is a return computation. More generally replace \(Ti\) in the \(H\)-word by \(Ri\) and leave \(Z\) unchanged. For the following table read a product of registrations *from left to right* as successive sheet moves. On each listed circuit of roles the first-return permutation has the indicated conjugacy class.
\[
\begin{array}{c|c@{\qquad}c|c}
(3)&1 &(12)&T\\
(7)&T^{-1} &(0)&1\\
(4)&P^{-1} &(11,8,10)&T^{-1}R^{-1}TR\\
(1)&PR &(5,6,2)&R^{-1}\\
(9)&1&&
\end{array}
\]
To obtain the table, ordinary row steps never change the row index. At each role the map from row index to letter index is the identity except for roles \(5,9,10,12\), where the successive moves are respectively \(P,RP,R,T\) in this table's convention. A \(v\)-step applies the old role's map and the inverse of the new role's map. Applying \(v^{-1},t,v,t^{-1}\) and taking the first return gives the displayed products, up to cyclic conjugation. Setting \(R=T\) gives the asserted count. In particular the two occurrences of \(PT\) under the two product conventions have the same cycle count. The [positive-return sphere test](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md) requires \(13d+2-2(4d)=5d+2\).

## Killing the group without losing the registration

Use [retained row replacements](retaining-cyclic-conjugation-rows-while-anchoring-their-controls.md). Choose \(h\ge1\) rows \(H_i\) to replace, at indices \(i\in D\); this cuts the directed \(T\)-circuit into \(h\) paths. At these \(h\) replacements use one singleton on a \(c\)-letter and \(h-1\) singletons on letters \(u_j\). Require the \(h-1\) matching edges \(\{j,Pj\}\) to connect the paths as a tree. Replace one \(Z_b\) as well, using a singleton on \(a_{Tb}\). The group is trivial for any positions of all the new sites.

In detail, put \(m_i=a_i b_i\). The intact \(L,S\) rows eliminate \(c_i=m_i^{-1}\) and \(u_i=m_{Pi}m_i^{-1}\). The surviving \(H_i\) rows identify \(m_i=m_{Ti}\) along the paths. Each singleton \(u_j\) identifies the two endpoint values of its matching edge. The singleton \(c\) kills one value and hence every \(m_i\). The surviving \(Z\)-rows identify consecutive \(a_i\) along one open \(T\)-path, rooted at value one by the last singleton. The \(b_i,c_i,u_i\) and all the private letters now vanish.

For any \(h-1\le d/2\), tree-valid choices exist algebraically. Start with any \(h-1\) distinct matching edges and open the \(T\)-circuit into a spanning path. The chosen matching is a forest. Extend it to a spanning tree using edges from the open \(T\)-path, possible since their union is connected. The omitted \(T\)-arrows, including the initially opened one, give the required \(D\). There are no old singletons on either bank, so first return away from the new fixed sites recovers the entire old table. A bounded number of role flags per old occurrence recovers \(P,T\); these flags cost at most \(C^d\) in counting.

The arithmetic minimum would be \(h=g-2\) if every insertion increased the count. In this particular rotation the four possible private gaps of an \(H\)-word have old endpoint circuit types \((7,0),(11,1),(9,5),(11,5)\), using the representatives in the table above. Thus each selected \(H\)-gap joins two different old circuits. Applying any one of those insertions first loses one cycle. The remaining \(2(h+1)-1\) insertions each gain at most one. Consequently \(h\ge g-1\) is necessary, even when their endpoint sets overlap. With \(h=g-1\), exactly one insertion must lose a cycle in any successive evaluation. In particular starting with any two private gaps on different circuit pairs, whose endpoint components still differ after the first, rules out that arithmetic minimum as well. The exact switch products with more replacements remain available, and every algebraically tree-valid choice with \(h=O(d)\) retains the full matching at linear cost.

There is a further constraint on moving the anchors to other row types. In the full return through roles \(5,6,2\), the sites occur as consecutive blocks \((2_i,5_{Pi},6_i)\) in \(T^{-1}\)-order. Replacing an \(L_i\) using its gap at \(2_i\) gives the chord with ends \(6_{Ti},5_{Pi}\). It cuts out just the single site \(2_i\). A singleton on \(u_{Pi}\) using its gap in role 10 gives the chord with ends \(2_i,6_{Pi}\). Thus these two cuts cross. Algebraically, keeping the \(H\) equations while removing some \(L_i\) leaves the corresponding \(c_i\) independent after the common \(m\) is fixed. Each \(u_{Pi}\) singleton kills its own missing \(c_i\); the two crossing ends above explain why all such repairs cannot independently earn their maximum cycle counts. No bound on the number of matchings passing the full interacting switch test is asserted here.
