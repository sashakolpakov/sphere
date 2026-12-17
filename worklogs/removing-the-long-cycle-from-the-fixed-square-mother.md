# Removing the long cycle from the fixed-square mother

The [square reduction](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md) has one potentially long permutation cycle. One can discard its cyclic order entirely. The resulting growth problem counts conjugacy classes of transitive permutation actions of the fixed group
\[
          \langle A,B,c\mid A^2=B^2=(AB)^2=c^6=1\rangle
           \;=\;V_4*C_6 .
\]
On \(4q\) sites fix the usual regular Klein four action on each square. Allow the variable \(c\) only cycles of lengths one, two and three. Its nonempty set of fixed sites \(E\) is determined by the action. Write \(e=|E|\).

For \(M=A,B\) use the ribbon graph with vertices the \(c\)-cycles and edges the matched pairs of \(M\). Every fixed site is a leaf. Require every connected component to be planar, incident to a leaf, and to have **all** its leaves on the boundary of a single face. This can be tested on the permutations: the face walks are the cycles of \(cM\). Write \(T_M\) for first return of \(cM\) to \(E\). Its cycles are precisely the port sets of the individual components, in their exposed face orders.

Form the bipartite graph \(J\) with one vertex for each \(T_A\)-cycle and each \(T_B\)-cycle and one edge per port, incident to its two cycles. In the connected stock require \(\langle T_A,T_B\rangle\) transitive and
\[
       c_0(T_A)+c_0(T_B)+c_0(T_A^{-1}T_B)=e+2,
\]
where \(c_0\) counts cycles, including singletons. This is a planar ribbon map test on the ports. Give all fixed sites the identity letter and each other \(c\)-cycle a separate letter. On every square impose \(d_0d_1^{-1}d_2d_3^{-1}=1\), in its A-corner convention. Require the resulting group to be trivial.

Let \(H_q\) count these connected records up to simultaneous conjugation. The following are equivalent:

* \(\limsup_N \log S_N/N=\infty\) for unmarked sphere triangulations.
* \(\limsup_q \log(1+H_q)/q=\infty\).

In particular an exponential bound on these bounded-cycle actions is equivalent to an exponential bound for all sphere triangulations. Connected \(J\) indeed implies the full action is transitive: \((A,c)\)- and \((B,c)\)-components meet along the ports of \(J\), and all their components have such a port.

## Completing a deleted cycle

For a normalized square table with restored exceptional cycle \(R\) on the set \(E\), put \(c=1\) on \(E\) and leave all other cycles alone. In either plane chart this opens its root vertex into individual leaf ends. Every remaining component is plane with all its exposed ends on a common face, the face from which the old root was accessible. An old loop at the root becomes one component consisting of an edge with two leaf ends. Conversely these cut pieces reattach within a disk once the port sets form noncrossing stars with their prescribed boundary orders.

More explicitly, restoring \(R\) changes the face return permutation on \(E\) from \(T_M\) to \(RT_M\). It retains faces missing \(E\). If there are \(a=c_0(T_M)\) cut components, Euler characteristic says that their junction into a connected plane chart requires and suffices that
\[
                       c_0(RT_M)=e+1-a .
\]
Equivalently, the stars whose boundary rotations are \(T_M^{-1}\) fit in a disk on the circle \(R\). This follows by replacing each exposed component by its star, or by applying Euler characteristic to the incidence map of the two permutations \(R,T_M\).

Draw the A-stars inside this circle and the B-stars outside it. The combined graph is \(J\) with rotations \(T_A^{-1}\) and \(T_B\), using opposite orientations of the two disks. Thus a simultaneous completion forces these rotations to be planar on every component. This necessity is sufficient even if \(J\) is disconnected. In one connected planar component join all black vertices by an embedded tree avoiding all white vertices and all edge interiors. For example, use the bipartite incidence between black vertices and face centres, with radial arcs in each occupied corner. Consecutive black neighbours of a white vertex share a face, so the black vertices all lie in one component of this radial graph. Take a tree containing the black vertices. The boundary of a thin regular neighbourhood of the tree crosses each original edge once near its black end, contains all black vertices on the inside, and has all white vertices outside. The order of crossings produces the two disk charts and hence a common \(R\). For multiple components concatenate the component orders, drawing successive systems in separate disk sectors. The square group is unchanged throughout, since the reference exceptional letter equals one regardless of the chosen cyclic order.

For **fixed cut data with connected \(J\)**, there are at most \(2e\,4^e\) labelled linear readings of such a cyclic order. Its rotations already prescribe the sphere embedding of the connected \(J\). A separating circle crosses each edge once. In a face with \(d\) boundary edge sides, its arcs give one noncrossing matching of those \(d\) boundary marks, also when a bridge contributes both sides. The number is at most \(2^d\). Multiply over faces and choose a starting edge and direction. The selected arcs and the matched edge sides recover the circle when they form one circuit. No conjugacy-class cost enters this bound.

## A free quotient splits the disconnected case

Now allow \(J\) disconnected, still insisting that all cut components touch \(E\). For a site \(v\) let \(\alpha(v)\) and \(\beta(v)\) be the components of the A- and B-charts containing it. These are vertices of \(J\); bracket such a vertex to denote its connected component. Give each connected component \(i\) of \(J\) a free symbol \(z_i\). Assign to the letter at \(v\) the word
\[
                        z_{[\beta(v)]}^{-1}z_{[\alpha(v)]}.
\]
This is well defined on every nonroot \(c\)-cycle. At a port its two components are joined in \(J\), so the word is the identity as required. In an alternating square the two consecutive A flags have the same \(\alpha\), and the two consecutive B flags have the same \(\beta\). The four words telescope to one. In particular, if the square group is finite, every assigned word is the identity. More quantitatively, form a graph on the \(J\)-components with an edge \([\beta(v)]\to[\alpha(v)]\) for every nonroot letter. If it has \(j\) vertices and \(w\) components, the exhibited image is free of rank \(j-w\): take the endpoint differences along a spanning forest as basis.

When the assigned words all vanish, each flag has one common \(J\)-component. It is constant across both matchings and each nonroot cycle. Every four-site square therefore belongs to a single component. Restricting the exceptional rotation to the ports of one component preserves planarity and turns this part into a connected-\(J\) square table with its own identity reference. The groups of these tables form the free factors of the original presentation: their nonroot generators and square rows are disjoint. Thus every component of a sphere table passes. Its new reference may have only one, two or three ports, which the construction allows.

## Counting the assembly

Let \(D_q^\bullet\) denote the full square count with the exceptional cycle distinguished, even when all original cycles were short. Any cut table counted by \(H_q\) has a completion, and a completed table together with its distinguished cycle determines the cut permutation. Hence \(H_q\le D_q^\bullet\). Conversely, encode the interleaving of the connected components by the **connected** plane graph consisting of \(J\) plus the separating circle, subdivided at each of the \(e\) crossings. Mark both edge types, a root and a direction. This marked plane graph has \(O(e)\) flags, so its unlabelled rooted inventory is at most exponential in \(e\). Removing the circle edges recovers the port sets of the \(J\)-components. Distinct sets may interleave along the circle.

List the connected cut tables in order of their first encounter on this circle. For each, its ribbon \(J\) is determined by its cut permutations. Its identification with the corresponding part of the marked plane graph needs at most \(2e_i\) choices for one directed edge image, where \(e_i\) is its port count. The component is connected, so the image and rotations propagate the entire identification. The marked circle now restores the full global root cycle. Since \(\sum e_i=e\le4q\), these identifications cost only exponentially many readings. Therefore for an absolute \(K\)
\[
  H_q\ \le\ D_q^\bullet\ \le\
      K^q\!\!\sum_{\substack{q_1+\cdots+q_m=q\\q_i\ge1}}
                              H_{q_1}\cdots H_{q_m}.
\]
Distinguishing the cycle multiplies the unmarked \(D_q\) of the universal reduction by at most \(4q\). Ordered compositions of \(q\) have exponential inventory. These inequalities and the universal square comparison prove the claimed equivalence.

The [independent verifier](verify_removed_exceptional_cycle.py) tries **every** restoring cyclic order on all 4,706 labelled one- and two-square cut tables and on 300 additional three-square tables. The genus and cofacial tests give precisely the same yes/no decisions. Among the two-square tables, 2,289 admit some restoration and 1,057 have trivial group as well. Eighty-one of those have disconnected \(J\); in all 81 every square restricts to a single predicted component and all its restricted group tests pass.

## In fact the finite factors can both have fixed order

The mother group can be reduced further to \(V_4*C_3\). In the connected stock require **every nonfixed \(c\)-cycle to have exactly three flags**. A record on \(q\) squares with \(b\) transpositions is converted into one on \(q+b\) squares, with exactly the same port graph \(J\), common-face return permutations and square group.

For each transposition letter \(x\), take a fresh square \((x,y,y,y)\) in that cyclic order. Insert its \(x\)-flag into the transposition, extending it to a 3-cycle. Cycle the three new \(y\)-flags. The new square imposes precisely \(x=y\). In **each** cut chart the new flags add an edge from \(x\) to \(y\) and a loop based at \(y\). Draw the connecting edge in the corner at \(x\) prescribed by its enlarged rotation. A small disk at its end has room for the pendant loop in either rotation. The loop cuts off one face containing no old flag, and all old face returns between ports are unchanged. Marking the added squares and the \(x\)-flag on each lets the inverse delete its sites, restricting \(x\) to its old two flags. The number of marks is exponential in \(q+b\le3q\). Thus the rate equivalence holds for the ternary stock.

One may now regard the underlying action as a connected bipartite graph. A square is a 4-valent vertex with the fixed Klein action on its flags. A \(c\)-cycle gives a 3-valent cyclically ordered vertex or a leaf. With \(e\) leaves the cycle rank of this graph is exactly \(1+(5q-2e)/3\), from its \(4q\) edges, \(q\) square vertices, \(e\) leaves and \((4q-e)/3\) trivalent vertices. Its rotation and port tests above use only this bounded-valence data.
