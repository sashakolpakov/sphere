# A matching opposite returns of length at most four

Use the positive flag action of $\Gamma=A_4*_{C_3}S_3$. Write $c$ for the number of cycles including fixed points, multiply rightmost first, and call $P,Q$ compatible if they generate a transitive group and
$$
                 c(P)+c(Q)+c(P^{-1}Q)=n+2.
$$
Start with the [one-matching reduction](one-free-involution-in-the-flag-mother.md). Its three final permutations $A,B,C$ can always be chosen with
$$
           C\ \text{a perfect matching},\qquad
           D=A^{-1}B\ \text{having all cycle lengths at most four}.       \tag{1}
$$
There is no increase in the degree $n=12N$ or in the exponential factor for the inverse. In particular $D^{12}=1$. The two pair actions with $C$ can be fixed up to renaming at exponential cost. Their relative identification is one element of $C_2\wr S_{n/2}$. Below we bound the order of **every subgroup** of successful changes to this identification by $K^n$ and give a constraint on arbitrary pairs of successes.

## Joining the original coset actions

We use the [join rule and its group proof](a-universal-order-three-conjugator-with-one-fixed-site.md#connecting-the-three-pairs-with-no-new-sites). Until the last step, each pair has the Euler equality with twice its orbit count in place of 2. The initial $AB$ orbits are copies of the regular $A_4$ action. In one such copy the four $D$ triples are indexed by the first entry $v$ of the flag $(v,w,x,y)$, and the four $A$ triples by the last entry $y$. The incidence is all $v\ne y$. Each $AC$ orbit joins two $A$ triples and gives an edge of the connected multigraph on $AB$ orbits. Loops are allowed.

Choose a rooted spanning tree of this multigraph. Each tree edge gives a bijection of the three available first entries at its ends. Indeed, writing $A_0,B_0$ for the initial rows, the site $i$ at one end corresponds to $j=A_0^{-1}Ci$ at the other, with first entry the transported $v$. This is a bijection of the corresponding $A_0$ triples.

Choose a corresponding pair of entries on each tree edge so that the entries used at any one vertex are distinct. At the root, the lists of available entries are distinct three-element subsets of four, so they have distinct representatives. At a nonroot vertex the parent has used one entry. Each remaining list has size at least two, and three such lists together contain all three remaining entries since they omit different original entries. This proves the assertion by descent.

For each edge perform $A\gets A(i\,j)$. The chosen sites are in distinct initial $D$ triples globally, so no earlier change has affected $A^{-1}Ci=j$. Each step joins two current $AB$ orbits while keeping the $AC$ orbits fixed. It changes $D$ to $(i\,j)D$. Consequently the result consists of $N-1$ six-cycles, one per tree edge, and untouched triples.

## Splitting all six-cycles

One may now use $A\gets A(p\,q)$ whenever $p,q$ lie in one current $D$ cycle and in different $AC$ orbits. This joins the two $AC$ orbits and splits the $D$ cycle. Indeed the $A$ cycles merge, and the $A^{-1}C$ cycles merge because the sites are in different $AC$ orbits. The two Euler equalities persist. The two merged letters at the common $AB$ end can be included in a tree of the presentation graph, so the same group argument as for the original join applies.

For each six-cycle list as candidates all pairs of **nonconsecutive** sites. Regard each pair as an edge on the current $AC$ orbits. One can select one candidate per list forming a forest on these orbits. Here is the rank proof.

Take $k>0$ lists and let the corresponding tree edges form a forest of $t$ nonempty components on $k+t$ original vertices. In each list the graph of nonconsecutive pairs is connected, even after labels are identified. Its labels include three $A_0$ triples at each end of the tree edge, namely those meeting the chosen first entry. Lists incident at a vertex thus have common labels. All the chosen lists together have at most $t$ components on their incident labels. They touch at least $3(k+t)/2$ labels, since an $AC$ orbit contains just two $A_0$ triples. The union of the candidate lists therefore has graphic rank at least
$$
                        3(k+t)/2-t\ \ge\ k.
$$

For completeness this rank condition gives the claimed selection by induction. If a nonempty proper subfamily has rank equal to its size, solve it first and contract its forest. Rank in the contraction is the rank after adjoining that subfamily minus its size, so the inequalities persist. Otherwise take any nonloop in the first list and contract it. Every nonempty subfamily of the remaining lists had at least one unit of slack. This includes the induction with just one list, for which there are no remaining inequalities.

Use the selected pairs in any order. Independence keeps the two labels distinct until their turn, and each split leaves lengths $2,4$ or $3,3$. Finish connecting $AC$ by way of $B$, and $BC$ by way of $A$, using the ordinary joins. Each of these merges two cycles of the row being changed and preserves the connected $AB$ equality, so it only splits $D$ cycles. This proves (1). Both initial rows are prefixes of the final rows, so $4^{2n}$ choices still suffice for their recovery.

## Counting at fixed pairs

For each even $n$ put $C=(0\,1)(2\,3)\cdots(n-2\,\, n-1)$ and let $W_n=C_{S_n}(C)$. Fix $A,B$ with $A,C$ and $B,C$ compatible. For $h\in W_n$ write $B_h=h^{-1}Bh$. Count $h$ such that $A,B_h$ are compatible, (1) holds with $B_h$, and the group
$$
   \langle a,b,c\mid a_0=b_0=1,\quad a_i b_i c_i=1\ (0\le i<n)\rangle
                                                                \tag{2}
$$
is trivial, using one letter per cycle of its row $A,B_h,C$. Denote the largest count for one choice of $A,B$ by $M_n$. Then
$$
                  S_N\le K^n M_n,\qquad M_n\le48 n^2 S_{2n}
                    \qquad(n=12N).                            \tag{3}
$$

Indeed there are at most $4^{2n}$ simultaneous conjugacy types for each of the two fixed pairs by the common-prefix bound. After naming their matchings identically, the choices of relative identification exhaust the triples. This and the preceding inverse prove the first inequality. Conversely the [three-row transfer](native-sphere-tables-from-three-set-partitions.md) gives at most 48 triple types per unmarked output. Simultaneous renamings preserving $A,C$ cost at most $n$ by transitivity, and equality of $B_h$ costs at most $n$ choices of $h$ by transitivity of $B,C$. The reverse inequality works for every even degree.

## A test on two identifications in the wreath product

Use a first identification as the reference by absorbing it in $B$. Let $h$ be the relative second identification. Suppose $h$ fixes 0, $A,B_h$ are compatible and (2) passes. Assign group elements $z_i$ in any group, constant on cycles of the reference $D=A^{-1}B$. Put $x_i=z_i^{-1}z_{hi}$. If
$$
                 x_{Ci}=x_i=z_{A^{-1}i}^{-1}z_{A^{-1}hi}
                          \quad\text{for every }i,               \tag{4}
$$
then $x_i=1$ everywhere.

Indeed in (2) try $c_i^{-1}=x_i$ and solve $a_i b_i=x_i$. On the bipartite incidence graph of $A,B_h$ this just asks for potentials at the two ends, with $a_i^{-1}$ at the first and $b_i$ at the second. The necessary and sufficient test is that the products of $x_i x_{B_h i}^{-1}$ around the cycles of $A^{-1}B_h$ vanish, by the [two-tree word argument](one-full-cycle-and-three-fixed-permutation-distances.md#the-group-test-on-fixed-words). By (4) the product step is
$$
 z_i^{-1}z_{hi}\ z_{A^{-1}h B_h i}^{-1} z_{A^{-1}B_h i}
                         = z_i^{-1} z_{A^{-1}B_h i},
$$
since $A^{-1}h B_h i=Dhi$. The products telescope. The first part of (4) gives one value per $C$ cycle. The pins are consistent since $h0=0$. Thus (2) gives the claim. Over an additive field, vanishing of first homology over that field suffices.

In binary coordinates this gives a rank identity on **any family** of changes $h$ passing the second test and fixing 0. Use one variable per $D$ cycle, and stack the two linear equalities in (4) for every $i$ and every $h$ in the family. The rank of the stack is exactly
$$
        c(D)-o\big(D,\{h,A^{-1}hA\}\big),                                \tag{5}
$$
where $o$ counts joint orbits of $D$, all the changes and their displayed conjugates. Indeed the conclusion $x_i=1$ and the second equality in (4) force invariance under both $h$ and $A^{-1}hA$, and these invariances suffice.

## The subgroup bound

Form the simple graph on sites with the matching $C$ and a clique on $F\cup AF$ for each cycle $F$ of the reference $D$. Each site belongs to at most two cliques of size at most eight, giving maximum degree at most 15.

For **each** passing change fixing 0, every cycle of $h$ lies in one component of the graph induced on its support, apart from fixed points. To see this, give every component of the induced graph a different symbol. Set $z$ on $F$ to the symbol of the component meeting $F\cup AF$ if any, and to one otherwise. At each moved site $i$, the values at $i,Ci,A^{-1}i$ are the symbol of its component. This uses $hC=Ch$ to keep $Ci$ in the support. At fixed sites both differences in (4) are trivial. Thus (4) holds and the conclusion forces $h$ to preserve every component.

Now let an entire coset $uH$ of a subgroup of $W_n$ pass. Take $u$ as reference, so $B$ becomes $B_u$ and the changes are precisely $H$. Apply the [support component theorem](exponential-order-of-subgroups-preserving-support-components.md) to the point stabilizer $H_0$ in the displayed graph. It gives $\log |H_0|=O(n)$ and $[H:H_0]\le n$. Consequently
$$
                            |H|\le K_1^n.
$$
Only one reference needs the length bound for this argument. The conclusion permits arbitrary block systems for $H$. A lower construction in (3) must in particular require more than exponentially many cosets if decomposed into cosets contained in the successful set.

[Coset joins, short cycles, orbit rank and support checks](verify_short_opposite_returns.py)
