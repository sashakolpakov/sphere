# Exact cube erasure for sphere atoms, including nonatom cores

Fix a named reference colour \(c\) and a black root in a connected bipartite four-colour sphere table. Write \(x\) for a reference sheet, comprising \(B_x,W_x\) and their \(c\)-edge. The nonreference colours are permutations \(\sigma_i\) directed from black to white. Write \(A=Q_4-\{\text{one chamber}\}\) and \(P=Q_4-\{\text{one reference pair}\}\). We count atoms with no exposed \(A\) away from the root. These are all graphs obtained by the explicit positive sum below, even when their fully paired-reduced cores have two-edge cuts.

Take the unique paired-reduced rooted sphere core \(H\) with \(m\ge3\) sheets. Use the established group inverse, freezing the root and nonsimple sheets. In a twin group with two eligible sites freeze one by rooted traversal. Each remaining active sheet carries one ordinary ordered tree with seven child slots per node. Its weight is \(D=1+zD^7\), with \(z=t^6\) since a paired graft adds six sheets. Put \(w=D-1\) for a nonempty tree and \(h=D-1-z\) for a tree with at least two nodes. These three states (empty, exactly one, at least two) suffice to recover both target restrictions. [All-depth paired normal form](cube-twin-groups-and-the-exact-paired-forest.md)

## Precisely which two-edge cuts disappear

The physical fourteen-chamber puncture \(P=K_2\square(Q_3-\{0\})\) has internal edge connectivity at least three. A two-edge cut after a graft keeps its whole new puncture on one shore. Capping it projects this cut to exactly the same two coloured crossing edges of the old table, keeping both cap chambers together. Conversely each old two-edge cut that keeps the cap together extends across the entire graft. Both statements preserve the actual shores. Induction through a construction gives a bijection between the two-edge cuts of its output and the two-edge cuts of \(H\) whose crossing edges contain no reference sheet with a nonempty tree. [Physical puncture and cut argument](cube-bonds-preserve-the-ordinary-donor-exclusion.md)

All two-edge cuts in a four-colour table use a single colour. Indeed black-minus-white shore imbalance is the same signed crossing count for every colour. In particular a nonreference two-edge cut of \(H\) excludes that core entirely. In a connected bridgeless graph the relation on edges of belonging to a common two-edge cut gives disjoint equivalence classes after allowing equality. Two different edges form a cut if and only if they have identical incidences on every mod-two cycle. This uses the orthogonality of cut and cycle spaces, or follows by looking for a cycle through one edge after deleting the other. In the current graphs each edge is in a bicoloured cycle and hence no edge is a bridge.

Call the nontrivial equivalence classes of reference edges \(C\). The graph is an atom after grafting if and only if each \(C\) has **at most one empty sheet** and the core has no nonreference two-edge cut. If a class meets a twin pair \(x,y\), it is exactly \(\{x,y\}\). Any two-cut crossing the reference bond at \(x\) leaves both mutual transpositions uncut, forcing the two colours to keep \(B_x,W_y\) on the same shore and \(W_x,B_y\) on the other. Thus the second cut edge must be the reference bond at \(y\).

## Precisely when an ordinary cube occurs

An ordinary puncture away from the root in \(H\) contains an induced paired puncture away from the root, obtained by deleting the \(c\)-neighbour of its missing corner. All six nonreference ports of that smaller puncture go outside. For \(m>8\) it has at least two exterior sheets, contrary to paired reduction. At \(m<8\) there are too few chambers for an ordinary puncture. At \(m=8\) the only possibility is \(H=Q_4\) itself, since its one extra chamber must close the four ports by colour. The unique ordinary occurrence away from the root in that case is removed by any nonempty graft. The root-and-colour-labelled cross-polytope contributes one exceptional empty decoration to subtract.

Suppose now that \(H\) has no nonreference two-edge cut, but may have reference cuts. At every stage it still has no nonreference two-edge cut by the two-cut bijection. The [mixed chart comparison](cube-bonds-preserve-the-ordinary-donor-exclusion.md#the-mixed-overlap-is-impossible) then applies as follows. If an ordinary puncture meets the most recently inserted paired cube in the non-nested configuration, their union contains sixteen chambers. Every cube edge is present except possibly an edge from the ordinary missing corner to one of the two missing paired corners. This edge has a **nonreference** colour because a reference neighbour of either paired corner would be the other paired corner. Thus the union is either a whole component or separated by two edges of a nonreference colour. After any graft from a core of size at least three, the connected result has at least nine sheets. Both possibilities are excluded.

In the nested configuration the ordinary puncture consists of the newly inserted \(P\) and a single exterior chamber. Its three nonreference faces meet the three donor ports on the same chamber shore. Before that graft these were precisely three parallel nonreference edges between a black chamber \(B_x\) and white chamber \(W_y\) of two different sheets. Equivalently,
\[
                          \sigma_1(x)=\sigma_2(x)=\sigma_3(x)=y .
\]
Call this relation \(x\to y\). It forces the two reference edges \(x,y\) into the same cut class, by the cut around the two chambers. Both sheets are simple. Each sheet has at most one such successor and at most one predecessor. They cannot coincide at \(m\ge3\), since a pair linked both ways in all three colours forms an entire component.

Every original directed triple survives until one of its two chambers is removed. A paired graft creates no new parallel triple, since each fresh chamber has four distinct neighbours and no edge between two surviving old chambers changes to another old endpoint. A graft at \(x\), while \(y\) remains untouched, creates an ordinary cube consisting of its new puncture and \(W_y\). All three attaching nonreference edges are prescribed by the triple, and the remaining four ordinary ports go outside. A graft at \(y\) similarly produces the puncture plus \(B_x\). The latter ordinary occurrence is counted away from the root precisely when \(B_x\) is not that root. A later graft anywhere in that puncture, or at its extra exterior chamber's sheet, destroys the occurrence. A graft disjoint from it preserves it. Any subsequent *creation* must again come from a triple already present before that new graft, by the preceding overlap argument.

Apart from the undecorated \(Q_4\), the entire ordinary exclusion amounts to the following two forbidden states, tested on every triple of the paired-reduced core.
\[
 \begin{array}{c|c|c}
  \text{tree at }x &\text{tree at }y &\text{condition that forbids the pair}\\ \hline
  \text{single node} & \text{empty} & \text{always}\\
  \text{empty} & \text{single node} & B_x\text{ is not the root}.
 \end{array}
\]
Here the states are those of the normalized, one-frozen-twin description. It is an actual forward history and preserves the chosen root. Ordinary cubes with roots inside them are allowed, as in the usual single-type chamber erasure.

## Positive sum over disjoint classes

For \(v\) in a nontrivial reference cut class set
\[
 d(v)=\#\{u:u\to v\}+
        \mathbf1_{B_v\ne\mathrm{root}}\#\{u:v\to u\},
\]
and let \(F_C\) be the frozen members of \(C\), including a designated frozen twin even if the original site was simple. If \(k=|C|\), the exact contribution from that class is
\[
 W_C=
 \mathbf1_{F_C=\varnothing}w^k
  +\sum_{\substack{v\in C\\F_C\subseteq\{v\}}}
               w^{\,k-1-d(v)}h^{\,d(v)} .
\]
The first term makes every sheet nonempty. In a summand \(v\) is the sole empty sheet and exactly its \(d(v)\) neighbours must receive at least two nodes. All directed triples are internal to their reference cut classes. Thus every other active group supplies the independent factor \(D\).

Write \(g_0(H)\) for the number of active groups disjoint from the nontrivial reference cut classes. The desired series, over all sizes at least three, is exactly
\[
 \sum_{\substack{H\ \text{paired-reduced rooted sphere}\\
                  |H|\ge3,\ \text{no nonreference two-edge cut}}}
             t^{|H|}D^{g_0(H)}\prod_C W_C
                 \ -\ t^8 .
\]
Equivalently use \(D^7-1\) for the contribution from the seven free slots of the \(Q_4\) core. This makes positivity explicit. The counts at sizes one and two can be included separately. For a reduced atom core of size greater than eight the cut-class product is empty and every descendant qualifies. Nonatom cores appear with the mandatory grafts and the single-node restrictions determined above.

For an all-size example take three identical cyclic shifts of length \(m\ge3\) as the nonreference permutations. The dual is an alternating cycle of simple reference edges and triple bonds. It gives a sphere by successive insertion of three-dipoles along a reference edge of the two-chamber sphere. Its one reference cut class contains every sheet, and there are directed triples around the cycle. The protected root must be the one empty sheet. Its predecessor must have at least two nodes and the other \(m-2\) sites must be nonempty. This gives exactly \(t^m w^{m-2}h\) rooted ordinary-free atoms from that core. The general sum identifies which earlier states are admissible. Estimating the counts of the remaining cores is a separate growth question.

[Native graph and state checks](verify_joint_cube_erasure.py)

## Marking ordinary occurrences in the unrestricted atom stock

Put an indeterminate \(u\) on each currently exposed ordinary cube away from the root. In the sum for \(W_C\) replace \(h^{d(v)}\) by \((h+uz)^{d(v)}\). Each of the \(d(v)\) neighbours contributes its one occurrence exactly when its tree is a single node. Different neighbours give different chamber sets. Use the weight \(u\) for the undecorated \(Q_4\) core in place of its former removal. This marks exposed ordinary cubes in **all** rooted atoms of size at least three. In particular any one cut class accounts for at most two marked occurrences.

This has a full-rate consequence if \(R>0\) is the radius of all rooted atoms and \(V\) the radius after ordinary-cube erasure. For that erasure, the mark on a terminal ordinary node gives the ordinary slot stock
\[
       D_A=1+t^7(D_A^{15}-1+u), \qquad v=tD_A^2 .
\]
The host substitution gives \(v(1-v^7)^2=t(1+(u-1)t^7)^2\). Since \(V<0.075\) on the ordinary finite-rate branch, fixing \(v=V\) determines the perturbed atom radius \(R(u)\) analytically near \(u=1\). Its logarithmic derivative there is \(-R'(1)/R=2R^7\). Exponential tilting of the positive series at \(u\) just above or below one shows that either fixed tail away from this exposed density has strictly smaller upper rate. Hence, for every \(\epsilon>0\), atoms on \(n\) sheets whose paired-reduced core has fewer than \((R^7-\epsilon)n\) nontrivial reference cut classes with a directed triple have strictly smaller upper rate. This holds for each of the four choices of reference. [Subcriticality and the ordinary marked series](simple-bond-density-on-full-growth-reduced-hosts.md#existing-paired-copies-on-the-same-erasure)
