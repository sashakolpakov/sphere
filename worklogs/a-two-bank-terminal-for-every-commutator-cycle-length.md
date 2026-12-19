# A two-bank terminal for every commutator cycle length

In the [free product formula for the partial matching](free-product-decomposition-of-the-matching-returns.md) the fixed permutations are $U,V$, the unknown labelled permutation is the involution $J$, and
$$
                    c=JV,\qquad Q=J(UJ)^2J(UJ)^{-2}.
$$
For every $\ell\ge1$ there is a terminal on $8\ell+11$ sites with the following properties.

* Its $(U,J)$ action is transitive and the group $R_D$ after filling the $U,J,Q$ first returns is trivial.
* Its $(U,Q)$ action is transitive with the required cycle equality. There is exactly one pair of $J$-exchanged $Q$ cycles, each of length $\ell$. The only other $Q$ cycle is invariant, of length $6\ell+11$, prime to three.
* After taking the unique cube root on that invariant cycle, the internal $U,V$ graph consists of $\ell$ trees. Each tree joins one port on each exposed cycle, and the partner map on the exposed sites is precisely $Q^{-1}J$.
* Joining two such terminals at a degree-three event with one exchanged pair on a core induces the matching $QJ$ on the core pair. The interleaving phases cancel.

Thus two degree-one neighbours in the incidence tree of the free product test can be removed before checking the $U,V$ tree, using these $\ell$ specified edges on the core $U$ cycles. There is no freedom to shift these particular edges by changing the terminal phases.

## Permutations and the filled group

Set $m=4\ell$ and $b=4\ell+11$. Use two cyclic banks $A_x$ for $x\in\mathbb Z/m$ and $B_x$ for $x\in\mathbb Z/b$. Let $R$ add one in both banks. Take $J$ to negate the subscript in each bank except that $A_0,B_0$ are exchanged. Put $U=RJ$. Then $UJ=R$, and $U,J$ act transitively. Away from the exceptional four sites $U$ sends $x$ to $1-x$ within its bank; the exceptions form the cycle $(A_0,B_1,B_0,A_1)$. Consequently $J$ has one fixed site and $4\ell+5$ pairs, and $U$ has $4\ell+5$ cycles.

Each odd $A_x$ has $Q A_x=A_{x-4}$. The residues $1,3\bmod4$ give two cycles exchanged by $J$. All other sites form one $Q$ cycle of length $L=6\ell+11$. Here is its order starting at position zero, writing the index within each consecutive range as $k$:
$$
\begin{array}{c|c|c}
\text{position}&\text{range}&\text{site}\\\hline
 k&0\le k<\ell&A_{-4k}\\
 \ell+k&0\le k\le2\ell+5&B_{-4k}\\
 3\ell+6+k&0\le k<\ell&A_{-2-4k}\\
 4\ell+6+k&0\le k\le2\ell+4&B_{-2-4k}.
\end{array}
$$
Indeed $Q$ subtracts four until a zero changes banks in one of the two $J$ steps. The four transitions closing the ranges are $A_4\to B_0$, $B_2\to A_{-2}$, $A_2\to B_{-2}$ and $B_4\to A_0$, with subscripts taken modulo the corresponding bank length. As $J$ exchanges the zero sites and inverts $Q$, its action on positions in this list is $j\mapsto\ell-j$. Each odd residue class has a $U$ arrow to the invariant cycle. Hence $(U,Q)$ is transitive. In particular $2c(U)+c(Q)=8\ell+13$ is the required degree plus two; here $c(\cdot)$ in a count denotes the number of cycles.

After filling the first returns of $U,J$ the group is infinite cyclic. Contract the $U$ cycles after filling their returns, and use one directed edge per $J$ pair. The connected graph has the same number of vertices and edges. The pair $(A_0,B_0)$ is a loop at the exceptional four-site $U$ vertex, hence deleting this loop leaves a tree. Give the $J$ step out of $A_0$ weight $+1$, its reverse $-1$, and every other $J$ or $U$ step weight zero. This records the exponent in that free cyclic group. It also gives the $R$ step out of $A_0$ weight $+1$ and the $R$ step out of $B_0$ weight $-1$.

Read $Q=JR^2JR^{-2}$ around the cycle $x\equiv1\bmod4$ in the $A$ bank. The direct $J$ steps in these words start at odd sites. The backward $R^2$ step crosses the distinguished arrow exactly once, at $x=1$, with sign $-1$. The forward $R^2$ step starts at $2-x$ and could cross that arrow only at $x=2,3\bmod m$, both outside this cycle. Thus this one $Q$ return kills the generator, proving $R_D=1$.

## The partition on the two exposed cycles

Set $c=Q^{2\ell+4}$ on the invariant cycle; the exponent is the inverse of three modulo $L$. The forced $V=Jc$ on its positions is reflection $j\mapsto-\ell-4-j$. Temporarily fix the exposed ports under $\widehat V$, extending this forced permutation. In the graph on $U$ cycles with one edge per internal $\widehat V$ pair, the exposed ports $A_x$ and $A_{4-x}$ lie in the same tree for each odd $x$.

For an explicit check, the permutation $U\widehat V$ has the following $\ell-1$ cycles indexed by $1\le j<\ell$:
$$
 ( A_{2j}, B_{2j+7}, A_{2j+3}, A_{m-2j-2}, B_{m+5-2j}, A_{m+1-2j} ).
$$
The remaining cycle, read from $A_0$, consists of
$$
\begin{gathered}
 A_0,\ B_{m+7},\ B_3,\quad (B_{m+10-4j})_{j=0}^{\ell+2},\quad
 B_{m+9},\ B_5,\ B_1,\quad (B_{m+8-4j})_{j=0}^{\ell+2},\\
 B_7,\ A_3,\ A_{m-2},\ B_{m+5},\ A_1 .
\end{gathered}
$$
These lists follow by reflecting the position in the four ranges above and applying $U$; $U$ alone acts at an exposed port. They cover all sites, also when $\ell=1$. Each cycle contains one exposed port from each residue class, with their indices summing to four modulo $m$.

There are $4\ell+5$ vertices from the $U$ cycles and $(L-1)/2=3\ell+5$ internal $\widehat V$ edges. Hence their graph has at least $\ell$ components. It has at most $\ell$ since $U\widehat V$ has just $\ell$ cycles. It is therefore a forest with exactly the stated pairs on its components. On the exposed sites the map $x\mapsto4-x$ is $Q^{-1}J$.

## Effective matching for a degree-three join

On a core and two copies of the terminal let $E_{g,i}$, $g=0,1,2$, denote one selected cycle from each exchanged pair, with $g=0$ the core and $QE_{g,i}=E_{g,i+1}$. Write $F_{g,i}=J E_{g,i}$, so $Q$ decrements the $F$ indices. At the degree-three join the merged $E$ cycle has steps $c E_{g,i}=E_{g+1,i+r_g}$ modulo three on $g$, where $\sum r_g=1\bmod\ell$. The other merged cycle is forced by $JcJ=c^{-1}$. Thus $V$ pairs $E_{g,i}$ with $F_{g+1,i+r_g}$. The result above joins $E_{g,i}$ inside either terminal to $F_{g,i+1}$, regardless of which of its two exposed cycles was selected as $E$.

From $E_{0,i}$ the first edge leads to $F_{1,i+r_0}$; suppressing that terminal tree gives $E_{1,i+r_0-1}$. The next edge and terminal give $E_{2,i+r_0+r_1-2}$. The remaining edge ends at $F_{0,i-1}=QJ E_{0,i}$. All internal components in this join are trees with exactly these two external ends. Replacing them by the matching $QJ$ preserves connectedness and cycle rank, including loops and repeated edges after passing to the core $U$ cycles. It settles the local $U,V$ calculation. The full construction still requires the resulting core graph to be a tree and the spanning-tree assignment of the free product theorem.

[Checks of winding, cycle orders, all terminal components, and the degree-three join](verify_two_bank_commutator_terminal.py)
