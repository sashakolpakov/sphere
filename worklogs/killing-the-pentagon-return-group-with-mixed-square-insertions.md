# Four insertions per pentagon kill the material group

Use the [complete pentagon roots](factorially-many-complete-cube-roots-with-a-free-return-group.md) with $5\mid m$. Write $L$ for the numerical full cycle on the positive names, $\pi$ for their permutation with five-cycles, and $T=\pi^2$. In each cycle of $T$ select four of its names, making a set $U$ of size $r=4m/5$. Perform a type I insertion at role 0 on each selected positive name. The result solves the pure twisted square on $18m+r$ sites and its material group is trivial for **every** $\pi$. The two coefficient permutations are transitive. Their ribbon genus is exactly
\[
                         \frac{r+1-c(L^{-1}T)}2.
\]
In particular the common-prefix test for this construction is exactly $T\le L$. This determines the cost of killing its free group in the other condition. A second four-per-pentagon placement at role 5 kills the group at genus exactly $r$.

## The two sides before the insertions

Use the indices, inverse transports and coefficients of the [nine-sheet lift](a-nine-sheet-cube-and-square-lift-in-the-ternary-action.md). The visible pair $Y,Z$ is connected and planar. The row graph also has just one vertex, so its forest alone cannot delete a row. To see this, let $C=Y^{-1}D$ and $W=Y^{-1}Z$. On the nine roles the $C$ cycles are $(0,2,1,3),(4,7,6),(5,8)$ and the $W$ cycles are $(0,8),(1,5,2,4),(3),(6),(7)$, which together act transitively. On role 0, $W^2$ rotates all the positive names and fixes all the negative ones. Starting at this role the successive moves $C,W,W,C,C$ return to role 0 and interchange the two signs: the $W$ steps on roles 2 and 4 include one sign change and the $C$ steps introduce none along this path. Thus the row orbits $\langle C,W\rangle$ cover all the names in one orbit.

## Redundant rows not seen in the forest

In the dihedral presentation $k^3=Jk^2J$ write $a_i$ for the positive step from $i$ to $i+1$ on a pentagon, and $b_i$ for the negative step from $i$ to $i-1$ on its copy. Indices here are cyclic positions within this pentagon. The equations are
\[
 \begin{aligned}
      b_i b_{i-1}&=a_i a_{i+1}a_{i+2},\\
      b_i b_{i-1}b_{i-2}&=a_i a_{i+1}.
 \end{aligned}
\]
All five equations of the first kind and **any one** of the second suffice. Use the second at 0 and the first at 0 to obtain $b_3=a_2^{-1}$. The first equations at $4,0,1,2$ then give $b_4=a_4a_0a_1a_2,\ b_0=a_4^{-1},\ b_1=a_1a_2a_3a_4,\ b_2=a_1^{-1}$. The remaining first equation at 3 gives $a_1a_2a_3a_4a_0=1$, hence every $b_i=a_{i-1}^{-1}$. This proves all the equations and also works with the signs exchanged.

For role 5, use rows $0,6$ in the nine-sheet substitution to express $X_6=k^{-5}$ and $X_8=k^{-3}$. Row 5 is then just the dihedral cube equation. For role 0, use rows $5,6$ instead: they give $X_6=k^{-5}$ and $X_8=J k^{-2}J$, and row 0 imposes $X_8=k^{-3}$. Row 8 in each case uniquely eliminates the remaining transport $v$ via $v^{-1}=X_8^{-1}R k^{-2}$. Thus deleting any four positive rows of the same chosen role per pentagon preserves the group. The cancellations, inversion and sign swap used to write the cube equation permute origins within that orbit and do not change the four-out-of-five condition. The deleted rows can be replaced by the actual type I pins of the [pure-square theorem](universality-of-the-pure-twisted-square-in-the-flag-mother.md). In the original group the pinned $X_0=k^{-2}$ or $X_5=k^3$ reads a difference across a $T$-edge, up to reversal in the inverse convention. The four differences contract the five-vertex tree. The new material group is therefore trivial.

## The exact change in the visible face cycles

For type I at $i$ with fresh $j$, $Z'=Z(i\,j)$ and $Y'=(Di\,j)Y(Di\,j)$. Extending the original permutations by the identity on the new names, for a simultaneous set of these moves one has
\[
 W'=W\prod_i(W^{-1}Di\,j_i)\prod_i(Z^{-1}Di\,j_i)\prod_i(i\,j_i).
\]
At positive role 5 the three old darts in the respective switches are at roles $6,0,5$. The 6-dart is in a singleton face and the 5-dart is in a four-dart face used by no other insertion; the 0-dart is in the numerical-clock face. Thus each insertion merges three faces and costs one genus.

At positive role 0 the three old darts, read in the opposite order of the displayed products, are $0_i,5_{Ji'},0_{i'}$ with $i'=Ti$. The face containing $5_{Ji'}$ visits that role only once and is untouched by the other insertions. It is absorbed into the original numerical-clock face, which on its 0-darts has return $L^{-1}$. The modified first return to these 0-darts is $L^{-1}T$. For a selected $i$ the switches send $0_i$ first through the absorbed face and then past $0_{Ti}$ to its old successor. At the unique unselected terminal in its pentagon, the successive fresh darts walk backwards through the selected path to its start, exiting to that start's old successor. This supplies exactly the missing step of $T$ at the terminal. Thus
\[
              c(W')=c(W)-r-1+c(L^{-1}T).
\]
Transitivity follows from triviality of the material group and preservation of transitivity of $B,C$. The degree and $c(Y)+c(Z)$ both increase by $r$, proving the genus formula.

## A restriction on mixed placements, including every negative role

Allow any mix of I and II at any negative name, and at positive names in roles $0,5,6,8$. Require distinct omitted rows as in the simultaneous insertion lemma. Even with arbitrary selections depending on $\pi$, a trivial material group and a common clock imply that the five-element partition of the positive names is noncrossing on the numerical circle. These placements can therefore certify only exponentially many of the original $\pi$.

First the **material group is independent of $R$** between the full positive clock and the identity. On negative names all old transports and arrow equations are independent of $R$. The only cross-sign equations use $J$ in row 5 and involve roles $5,6,8$. On the positive names all of rows $1,2,3,4$ survive: neither their own roles nor their $D$ successors $1,7,2,3$ are eligible for a positive pin. Put $v=X_2$, $k=vX_1v^{-1}$. These four row systems give
\[
      X_1=v^{-1}kv,\quad X_3=v^{-1}k,\quad
      X_4=v^{-1}k^2v,\quad X_7=v^{-1}k^3,\quad X_5=k^3 .
\]
Row 7 says $X_7 X_0=X_3$, equivalently $X_0=k^{-2}$. The only omissions here come from type II at role 0. These omit the rows whose second input is at the selected $X_0$ sites, so after cancellation the condition $X_0=k^{-2}$ is relaxed at precisely those sites, independently of $v$. Row 8 now reads $X_8v^{-1}k^2v=Rv$. Cancelling its final $v$ gives one definition of a $v^{-1}$-arrow per retained row, with no $v$ on the other side. Any omissions, necessarily from type I at 8, leave that many free letters. No other remaining equation or pin uses the positive $v$. All remaining positive variables, their ordinary index transports and their unit or cube equations are the same with either choice of $R$. These eliminations are valid over every group-valued lift and hence give the asserted isomorphism.

Set $R=1$ for the old table, perform the same insertions, and call the result the local table. It splits over the pentagons. On each pentagon the old $B,C$ are transitive: the visible pair reaches all roles and both signs over a given name, and $D^2$ at role 5 advances the positive name by $\pi^2$. The insertions preserve transitivity there. If the full-clock group is trivial, so is every local group, hence its visible chart is connected on its pentagon.

To restore the numerical clock only $Z$ changes on the edited visible charts. Indeed the I and II changes to $Y$ use $Di$ and $Ci$ only for the selected sites, whose ordinary transports are independent of $R$. In $Z$, type I subdivides its old arrow and type II renames its old index by a fresh one. Before any edits there is one positive role-8 terminal in a distinct local $Z$-cycle for each numerical name. After the edits, each terminal is still on its own cycle, shifted to the inserted or renamed dart when necessary. Restoring $R$ now merges precisely these $m$ vertices into one in numerical cyclic order, up to reversal. If the resulting chart is plane, take a disk about the merged vertex and cut it back into the $m$ consecutive sectors. The connected graphs of the individual pentagons are drawn disjointly in the complementary disk with their five sectors on its boundary. Two distinct pentagon sets cannot alternate there. This proves the noncrossing condition, giving at most $\operatorname{Cat}_m 24^{m/5}$ possible $\pi$.

Consequently a larger stock from further mixed insertions needs a positive pin in one of roles $1,2,3,4,7$, whose transports involve the numerical clock. A common right transposition $D\mapsto Dt,\ Z\mapsto Zt$ with $t=(i\,j)$ keeps $B$ fixed. On the material rows it exchanges just the first letters of rows $i,j$ after swapping those two row names. This operation has different constraints from a tree pin.

Direct checks on five-cycles of sizes $m=5,10,15,25$ simplified both four-per-pentagon placements to zero generators and matched both genus formulas. On mixed selections at $m=5,15,25$ the binary abelianization ranks agreed before and after removal of the numerical clock in all 150 checks.
