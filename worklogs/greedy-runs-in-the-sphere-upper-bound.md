# A smaller upper bound from the lengths of greedy runs

For unlabelled generalized triangulations of the three-sphere and, more generally, of rational homology three-spheres, the original tetrahedron count satisfies
\[
 S_N\le H_N\le C_\epsilon^N N^{(434670375683/1508064897630+\epsilon)N}
 \qquad(\epsilon>0).
\]
The coefficient is about \(0.288230551\). In particular \(H_N\le C^N N^{49N/170}\) for an absolute \(C\), since \(49/170\) is strictly larger. Counting runs of classes in a meridian diagram first gives \(1381207/4787325\), about \(0.288513314\). Giving multiple-occurrence classes precedence in ties gives \(88334/306315\), about \(0.288376345\). Counting the raw planar edges gives \(10193298397/35361855747\). Giving multiple-occurrence classes precedence also in that planar edge count gives the displayed bound.

## How often a large greedy count can occur

Use the rooted plane blocks and quotient classes of the [previous estimate](postponing-low-count-classes-in-the-sphere-bound.md). Place the old classes, including the attachment, first. Place each new class with the maximum number \(r\) of earlier distinct neighbours. Each of the \(f\) new classes has degree at least four in the simple quotient and \(r\ge1\). Call a class low if \(r=1\), and write \(L,H\) for the numbers of low and remaining new classes. Then
\[
             \#\{r\ge5\}+4L\ \le\ 2f.                         \tag{1}
\]

Each high class has at most two earlier low neighbours. When its last such neighbour was chosen, every unplaced class had at most one earlier neighbour. Let \(U\) count high classes with fewer than two earlier low neighbours. Every low class \(y\) has \(\deg(y)-1\) later neighbours, all new. Low receivers account for at most \(L\) of these edges; high receivers account for at most \(2H-U\). Thus
\[
                 U+\sum_{y\ {\rm low}} (\deg(y)-4)\le 2f-4L .
\]

Split the high classes into their consecutive runs in the greedy order. Before the first low all high classes contribute to \(U\). In the run after a low class \(y\), any high class with two earlier low neighbours must meet \(y\), since it had at most one earlier neighbour immediately before \(y\) was placed. The run therefore has length at most \(\deg(y)-1+U_y\), where \(U_y\) counts its high classes with fewer than two earlier low neighbours. The first three classes of this run have \(r\) at most two, three and four, respectively. The number with \(r\ge5\) is at most \(\deg(y)-4+U_y\), including runs shorter than three since \(\deg(y)\ge4\). Sum over all runs to obtain (1).

More generally, declare each class with \(r\le s\) low and take an integer \(b\ge0\). Write \(d\) for the guaranteed degree of the class, four for a single occurrence and eight for a multiple occurrence. The same count yields
\[
 \#\{r\ge s+b+1\}
    +\sum_{r\le s}\bigl(s+1-r+\min(\max(d,r)-r,b)\bigr)
           \le (s+1) f.                                       \tag{2}
\]
Indeed a high class has at most \(s+1\) earlier low neighbours. If it has that many, the last low class before it in the order must be one of them. A run following \(y\) contains at most \(\deg(y)-r(y)+U_y\) high classes, counting in \(U_y\) the ones with fewer than \(s+1\) earlier low neighbours. Its first \(b\) have \(r\le s+b\). Summing the outgoing degree \(\deg(y)-r(y)\) at low vertices counts at most \(\sum_{\rm low} r(y)+(s+1)H-U\) received edges, including the initial run in \(U\). Subtract the smaller of \(\deg(y)-r(y)\) and \(b\) for each run and use \(\deg(y)\ge\max(d,r(y))\). Taking \(s=1,b=3\) gives (1).

## Counting at the original tetrahedron size

For a class placed after \(r\) neighbours the cost bound is \(p(r)=1/((r+1)(r+2))\). Mix the two [planar order bounds](four-neighbour-peeling-in-the-sphere-count.md), the greedy order, and the two orders that postpone and reverse the classes with \(r\le2\) or \(r\le4\). Let
\[
 A=1381207/9574650,\qquad C=214568/4787325,\qquad B=3C/2 .
\]
The [rational certificate](verify_greedy_run_sphere_bound.py) gives all five weights. It uses the seven threshold constraints from the previous estimate and adds (1) with multiplier \(21749/12766200\). For each guaranteed degree \(d=4,8\) it checks that the weighted cost per class is bounded by \(t_d(A-3C)+B\) plus these signed charges, where \(t_4=1,t_8=2\). There are sixteen rational inequalities. For \(r\ge8\) all charges are constant while the costs decrease. The weights on the two planar orders charge the edge deficit \(D=3k-m\) at exactly \(C\), where \(k\) counts removed raw vertices and \(m\) counts block edges. Summing the signed charges gives a nonpositive quantity. Since \(k\ge\sum t_d\), one order has total cost at most \(Ak+Bf-Cm\).

The certificate also checks the individual degree-one, -two and -three peeling inequalities. Summing over the [full diagram and seed decoder](postponing-low-count-classes-in-the-sphere-bound.md#an-exact-certificate) gives at most \(2Ag+(1-2A)b_0\) seed registrations, with diagram genus \(g=N+o(N)\) and exceptional count \(b_0=o(N)\). Encoding the partners at these registrations gives the intermediate coefficient \(1381207/4787325\).

## Giving multiple-occurrence classes precedence

Among the unplaced classes attaining the maximum number of earlier neighbours, always choose a multiple-occurrence class if one is available. All the previous greedy bounds still hold. Fix \(s\ge1\) and choose the low set \(L\) and receiving caps \(c_x\) by any row of the following table. Write \(H\) for the new classes outside \(L\).

| Low set \(L\) | \(c_x\) for a single | \(c_x\) for a multiple |
|---|---:|---:|
| All classes with \(r\le s\) | \(s+1\) | \(s+1\) |
| Single classes with \(r\le s\) | \(s+1\) | \(s\) |
| All classes with \(r<s\), and single classes with \(r=s\) | \(s+1\) | \(s\) |

Immediately before choosing any low class \(y\), each other unplaced \(x\) has at most \(c_x-1\) earlier neighbours. For the last two rows a low vertex with \(r(y)=s\) is single, so an unplaced multiple with \(s\) earlier neighbours would win the tie. Consequently each \(x\in H\) receives at most \(\min(r_x,c_x)\) edges from earlier low classes. Counting all later neighbours of the low classes gives
\[
 \sum_{x\in L}\bigl(\max(d_x,r_x)-2r_x\bigr)
          -\sum_{x\in H}\min(r_x,c_x)\le0.                         \tag{3}
\]
Here \(d_x=4\) for a single and \(d_x=8\) for a multiple, both guaranteed lower bounds on the actual degree.

For each integer \(b\ge0\) the corresponding run inequality is
\[
 \sum_{x\in L}\bigl(\min(\max(d_x-r_x,0),b)-r_x\bigr)
 +\sum_{x\in H}\bigl(\mathbf 1_{\{r_x\ge c_x+b\}}-c_x\bigr)
 \le0.                                                            \tag{4}
\]
Let \(U\) count high classes receiving fewer than \(c_x\) edges from earlier low classes. Outgoing edges from \(L\) go to at most \(\sum_L r_x\) low or \(\sum_H c_x-U\) high receiving slots. In the high run after \(y\in L\), every saturated high must be adjacent to \(y\): it had at most \(c_x-1\) earlier neighbours before \(y\), and no later low precedes it. Of the first \(b\) high vertices in that run, the \(j\)-th has at most \(c_x-1+j<c_x+b\) earlier neighbours. Thus this run contributes at most \((\deg(y)-r_y-b)_++U_y\) to the indicated high count, where \(U_y\) counts its unsaturated high vertices. The initial high run consists entirely of unsaturated classes. Summing these bounds, using the outgoing-edge estimate to eliminate \(U\), gives (4).

Use the two previous planar bounds with weights \(958/6807\) and \(5056/6807\), respectively, and the priority greedy order with weight \(793/6807\). Put \(A=44167/306315,\ C=13771/306315,\ B=3C/2\). The weights sum to one and charge \(D=3k-m\) at exactly \(C\). The [exact certificate](verify_greedy_run_sphere_bound.py) gives ten nonnegative multipliers for (3) and (4). For each \(d=4,8\), it checks that the weighted per-class cost is at most \(t_d(A-3C)+B\) plus the weighted charges. The checks \(1\le r\le11\) suffice: from \(r=11\) onward all charges are constant and the greedy cost decreases. Summing drops every charge and gives \(Ak+Bf-Cm\). The same single-vertex peeling and diagram summation now give the coefficient \(2A=88334/306315\) at the original tetrahedron count.

## Counting the edges left on the planar spots

Fix an integer \(s\ge1\), with \(L=\{x:r_x\le s\}\) and \(H\) the remaining new classes. Define
\[
 P_s(x)=
 \begin{cases}
 3t_{d_x}-r_x,&x\in L,\\
 -(s+1),&x\in H .
 \end{cases}
 \qquad\text{Then}\qquad \sum_x P_s(x)\le D.                     \tag{5}
\]
Every quotient edge whose later endpoint is low is counted in \(\sum_L r_x\). The remaining edges touching a low class go from an earlier low to a high class, and number at most \((s+1)|H|\). All other edges have their two endpoints among old and high classes. Their distinct raw edges lie in an induced simple planar graph on at most \(1+k-\sum_L t_{d_x}\) spots, including the attachment \(c\). A simple planar graph on \(a\ge1\) vertices, connected or otherwise, has at most \(3(a-1)\) edges, including \(a=1,2\). Thus
\[
 m\le\sum_L r_x+(s+1)|H|+3\left(k-\sum_L t_{d_x}\right).
\]
Rearranging gives (5). This argument counts any edges between old classes, and remains valid when a high class has arbitrarily many raw occurrences.

For the final certificate take \(A=10193298397/70723711494\), \(C=1593986852/35361855747\), \(B=3C/2\). The two planar order weights are \(1106664438/7858190166\) and \(5751217133/7858190166\); the priority greedy weight is \(1000308595/7858190166\). Use five run constraints (4) and six bounds (5) at \(s=4,\ldots,9\). Each of the latter uses the **same** \(D\). If \(a_{18},a_{20}\) are the two planar order weights and \(\mu_s\) are the nonnegative multipliers of (5), the [rational verifier](verify_greedy_run_sphere_bound.py) checks
\[
         a_{18}/18+a_{20}/20+\sum_{s=4}^9\mu_s=C.
\]
Thus all uses of \(D\) together cost at most \(CD\). For \(d=4,8\), the verifier checks the per-class bound at \(1\le r\le11\). At \(r\ge11\) every run indicator has reached its final value, every \(P_s\) is constant, and the only varying cost \(p(r)\) decreases. Summation again gives \(Ak+Bf-Cm\). The single-vertex and global diagram inequalities give the asserted coefficient \(2A\).

## Giving multiple-occurrence classes precedence in the planar remainder

Take either the first or third low-set rule in the table above (3), with its receiving caps \(c_x\). An exact replacement for (5) as a valid charge against the same planar deficit is
\[
   \sum_{x\in L}(3t_{d_x}-r_x)-\sum_{x\in H}\min(r_x,c_x)\ \le\ D.
\]
An edge with a low later endpoint is counted once among its earlier neighbours. For a high later endpoint \(x\), immediately before its last earlier low neighbour was chosen it had at most \(c_x-1\) earlier neighbours. Therefore at most \(\min(r_x,c_x)\) of its earlier neighbours can be low. The edges still uncounted have both endpoints among the old or high classes, and their raw planar subgraph has at most \(3(k-\sum_L t_{d_x})\) edges, exactly as in (5). This proves the charge even when a multiple with \(r_x=s\) is high. In the third rule that multiple receives at most \(s\) edges from earlier low vertices, and a single at the same threshold contributes its low-vertex charge.

Take \(A=434670375683/3016129795260,\ C=68017923527/1508064897630,\ B=3C/2\). The two planar orders and priority greedy order have weights \(14407656486/100537659842,\ 72394672175/100537659842,\ 13735331181/100537659842\). The [exact certificate](verify_greedy_run_sphere_bound.py) supplies four nonnegative run multipliers and eight planar-deficit multipliers. They satisfy the same total deficit budget as (5). For each of the two degree types the per-class tests through \(r=11\) suffice, since all charges are then constant and \(p(r)\) decreases thereafter. With the same individual peeling bounds and original-table reconstruction this gives the coefficient \(2A\) for every rational homology three-sphere. Since \(2A<49/170<10193298397/35361855747\), the new single-constant exponent is also below the previous limsup bound.

One can also keep the coefficient \(2A\) itself with an explicit order of remainder. In the [original-size normalization](patch-potentials-and-external-bundles.md#consequence-on-the-original-tetrahedron-scale) take \(D_0=\lceil\log(2+N)\rceil+4\) for the red degree cap and \(B_0=\lceil\log(2+N)\rceil^6\) for the patch size. The normalized genus is \(N+O(N/\log N)\), the separator cuts \(O(D_0 N/\sqrt{B_0})=O(N/(\log N)^2)\) turns, and the new number of crossings is \(O(N)\). Thus the seed count is at most \(2AN+O(N/\log N)\). The pairing of its marked ends costs at most \(2AN\log N+O(N)\) nats. The cut maps, class and serial data, and stabilization inverse cost \(O(N\log(2+B_0))=O(N\log\log N)\) nats. This yields
\[
 \log H_N\ \le\ \frac{434670375683}{1508064897630}\,N\log N
                      +O(N\log\log N).
\]
