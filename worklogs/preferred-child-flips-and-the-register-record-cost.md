# Preferred-child flips and the recursive register cost

Use a full balanced spatial tree of height $h$. Below, an **original** projection contains only genuine visits. The [physical recursive cost](subdividing-record-hit-rows-into-virtual-register-visits.md) also projects newly inserted virtual visits. The distinction enters after the first split where virtual visits occur.

## An exact source and its raw record law

Put one independent fair preferred-child bit at every node. At each of the $h$ nodes on an access path, independently flip its preferred child with probability $p$ and follow the updated choice, for $0<p<1$. The initialized product of fair bits is stationary. At the root this follows from symmetry of the two-state kernel. Given the resulting choice, exactly that child subtree updates; induction shows that both subtree states remain independent and stationary. Equivalently use independent streams of flips at nodes, each consumed only on a visit there. Every projected node therefore sees the same preferred-child source at its own height. Decisions at its ancestors determine how many visits it receives independently of its internal streams.

One access chooses $h$ independent flips and has conditional entropy $hH(p)$ given the initial preferences and earlier accesses, using natural logarithms. The flips are recoverable from these data and the leaf. Thus a length-$n$ word has entropy $nhH(p)+O_h(1)$ and an expected $n hp+O_h(1)$ original child switches. Its stationary finite-word law is invariant under reversal: the first bit observed on each visited internal node is fair, and every subsequent choice in its projected word contributes $p$ for a switch or $1-p$ for a repeat. Reversal preserves all these counts. Reflection of the numerical leaf order also preserves the law.

For a height-$k$ source stop independently after each visit with probability $q$, $0<q\le1$, starting with one visit. Let $F_k(q)$ be the expected number of strict prefix maxima, *including the initial visit*. Write
\[
 a=(1-q)p,\qquad q_L=q+a,\qquad q_R=q+\frac{aq}{q+a}.
\]
Then
\[
 F_0(q)=1,\qquad
 F_k(q)=\tfrac12 F_{k-1}(q_L)+\frac{q_R}{2q}F_{k-1}(q_R).
\]
Indeed, left-child values can supply records only in the initial uninterrupted left run, if the first choice goes left. Its length is geometric of parameter $q_L$. Right-child values supply all the records of the right projection. Starting on the left, the probability of reaching the right before stopping is $a/(q+a)$. Including the initial fair choice, the probability of seeing the right at all is $q_R/(2q)$. After a right visit the process fails to reach another right with probability $q+a\cdot q/(q+a)=q_R$. By the Markov property the nonempty right projection has geometric length with this parameter; its internal values are independent of that length. These observations prove the recurrence. In particular they apply for every $p,q,k$, including the single-visit case $q=1$. No independence of successive leaf values is assumed.

A run at a split in an original projection has length geometric of parameter $p$. Conditional on its chosen side, the run values form the independent height-$k$ child source of that length. The expected charge of its forward scan with the [empty-bookend convention](verify_uncut_register_record_cost.py) lies in $[F_k(p)-2,F_k(p)-1]$: subtract the initial visit, and discard at most one more strict maximum when the final extreme differs from the initial key by at most one. The same holds in the reverse scan by reversal invariance and for minima by reflection. In a long word there are $p$ runs per visit in expectation. At any depth the projected lengths sum to $n$. Thus the expected **original** record burden per input visit, in the fixed-height long-word limit, is between
\[
 2p\sum_{k=0}^{h-1}\bigl(F_k(p)-2\bigr)
 \quad\hbox{and}\quad
 2p\sum_{k=0}^{h-1}\bigl(F_k(p)-1\bigr).
\]
Finite first and last runs affect the total divided by $n$ by $o_h(1)$. The finite child alphabet bounds the number of lost records per such run independently of its length. There is no requirement that all leaves have equal occupancy.

In particular take $h\ge2$ and $p=1/h$. For $0\le k\le h$ the recurrence gives $F_k(p)\ge c\sqrt{k+1}$ with an absolute $c>0$. At depth $j$ of the recurrence started at $q=p$, every parameter satisfies $q\le(j+1)p$ and $1-q\ge (1-p)^{j+1}$. This follows at once from $q_R\le q_L=1-(1-q)(1-p)$. The sum of the child coefficients is
\[
 1+\frac{(1-q)p}{2(q+(1-q)p)}
   \ \ge\ 1+\frac{1}{2(j+2)}-\frac p2 .
\]
Use $(1-p)^{j+1}\ge1-(j+1)p$ for the numerator and $q+(1-q)p\le(j+2)p$ for the denominator. Multiplying the levelwise bounds costs at most a constant factor compared with $\prod_{j<k}(1+1/(2(j+2)))$, because $kp\le1$. The latter product has order $\sqrt{k+1}$ by summing its logarithm.

Consequently the original record burden is $\Omega(\sqrt h)$ per input visit under this source. The source entropy is $hH(1/h)=\log h+O(1)$. This compares the preferred source with its *original* projections only. A virtual visit at the end of a lower run can become its facing extremum and suppress several former suffix records. The recursion does not assign the original burden to the actual physical compiler.

## Checks using the physical statistic

For four leaves every open bookend is empty, so the physical cost is precisely $n$ plus the switches in the two-level paths. Initializing the previous choice at every node changes the switch count by $O(1)$. At each step each choice to keep or switch along the two nodes on the path is independent in the enumerator. The generating weight per step is $t(1+t)^2$, giving an exact rate equal to the reciprocal of its positive unit root. This is a rate per unit of $n+K_0$ in the [uncut enumeration](counting-register-words-by-a-finite-weighted-automaton.md).

At eight leaves only the root can insert virtual visits. If it inserts $d$ between $z,e$, then $d$ lies strictly numerically between $z,e$ in the same four-leaf child. They straddle that child's middle split, since two leaves on the same side are numerically consecutive. Subdividing that transition leaves its child switch unchanged. In the bottom pair visited by $d$, one insertion can add at most two switches, and the other pair is unaltered. The same argument applied successively covers all insertions.

For $p=1/4$, a forward scan in one stationary root run has expectations
\[
 R=3555/15022\quad\hbox{charged records},\qquad
 U=127089/5528096\quad\hbox{inserted visits}.
\]
The [rational checker](verify_preferred_register_record_law.py) uses all eight states of the two-level subtree. Conditional on the initial key $i$, it augments each state by the maximum seen so far. On a strict increase it charges the probability that the ultimate maximum reaches $i+2$, and charges a virtual insertion only when the previous key was below the old maximum. That probability is a finite hitting probability for the same geometrically stopped chain. Both sets of finite linear equations have unique solutions by contraction. The reverse scan has the same expectation. The run frequency is $p$, giving mean physical $n+K_0$ per original input at most $1+3p+2p(R+2U)=1.8913161059\ldots$. For word distribution $P_n$, Jensen's inequality gives
\[
 \log\sum_{|w|=n}t^{n+K_0(w)}
 \ \ge\ H(P_n)+\mathbb E[n+K_0]\log t .
\]
The eight-leaf rate is therefore at least $\exp(3H(p)/(1+3p+2p(R+2U)))>2.4399$. This finite-height number measures the visit statistic; the native tetrahedron estimate has an additional absolute constant and marking loss.
