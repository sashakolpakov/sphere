# Commuting permutations and a tree in the free mother

Use rightmost-first products. Let $r=(0,\ldots,m-1)$, $m\ge2$.
Choose **commuting permutations** $h,s$ of these $m$ indices. Put
$$
             v=hs,\qquad t=vr,\qquad H=ts,\qquad K=Hr .
$$
Require
$$
                       c(H)+c(K)=m+1 .                              \tag{1}
$$
Equivalently, form a bipartite graph with the cycles of $H,K$ on
opposite sides, with edge $i$ joining its two cycles. This is a
tree since $H^{-1}K=r$ is transitive.

One needs just **one variable per $K$ cycle**. Write $Z_i$ for the
variable of the cycle containing $i$, and set
$$
                   y_i=Z_{t^{-1}i} Z_i .
$$
Impose the following relations in an ordinary group $G$.
$$
            y_i=y_{H i},\qquad
            \prod_{i\in L}y_i=1 \quad(L\text{ a cycle of }h).       \tag{2}
$$
Read each product in forward cycle order. There is always a quotient
$C_2$, by sending every variable to its generator. **It suffices
to prove $G=C_2$.** More generally, let $D_{m,d}$ count the numbered
choices of $h,s$ obeying (1) for which $|G|=d<\infty$. Then
$$
 D_{m,d}\ \le\ 576\, m\,54^{6m}
                \binom{54md-1}{d-1} S_{1296md}.                   \tag{3}
$$
For example a factorial number of choices and any $d=o(\log m)$
would suffice. A bounded $d$ allows an arbitrarily slowly diverging
rate. The parameter $s$ may act independently between cycles of $h$
of equal length, subject to (1) and (2).

## Two registers of positive words

Use $6m$ names $A_i,B_i,C_i,D_i,E_i,F_i$. The cycles of a permutation
give its positive words, read in order. The starting permutation
$P$ has the following cycles.
$$
               (F_i A_i E_i D_i)_{i\in r},\qquad
               (B_i C_i)_{i\in L} \quad(L\in h).
$$
Here the first expression denotes one long cycle, and $L\in h$
means that $L$ is a cycle of $h$. In the first step of each arm
leave the $B,C$ cycles alone and replace the long cycle by the
following $m$ cycles, one per index. Write $j=r^{-1}i$ in formulas
at index $i$.
$$
       L_1:\ (F_i A_i E_i D_i),\qquad
       R_1:\ (E_j D_j F_i A_i).
$$
For the second step use the following cycles for each $L\in h$.
$$
\begin{aligned}
 L_2 &: (B_i D_i F_i A_i E_i C_i)_{i\in L},\\
 R_2 &: (C_{s i} D_j F_i A_i E_j B_{v i})_{i\in L}.
\end{aligned}
$$
In $R_2$ the next index after $i$ is $h i$ and $s h i=v i$, as
required for insertion after $C_{s i}$. For the third step leave the
$A$ letters in their $h$ cycles on both arms and split off
$$
\begin{aligned}
 L_3 &: (B_i D_i F_i),\quad (E_i C_i),\\
 R_3 &: (C_{s i} D_j F_i),\quad (E_j B_{v i}).
\end{aligned}
$$
Finally let $J$ differ from $L_1$ only by splitting the four-letter
cycle at 0 into $(F_0 A_0)$ and $(E_0 D_0)$. Use the nine phases
$$
          P,\ L_1,\ J,\ L_1,\ L_2,\ L_3,\ R_3,\ R_2,\ R_1
$$
cyclically. Each arm from $P$ to its third step costs
$(m-1)+m+2m$ transpositions. Each number is attained by splitting
or joining cycles and is necessary by cycle counts.

For the middle comparison $L_3^{-1}R_3$ the $A$ letters are fixed,
the $D$ letters follow $r$, and the first returns on $F$ and $B$ are
$H$ and $K^{-1}$ respectively. Indeed $F_i$ goes through $E_{s i}$
to $F_{v r s i}$, and $B_{v i}$ goes through $C_j$ to
$B_{r^{-1}s^{-1}j}$. This accounts for every letter. Thus the middle
step costs $6m-(m+1+c(H)+c(K))=4m-2$. With the two extra steps at
$J$ the total is $12m-2$.

## Elimination over arbitrary groups

Use lower-case letters for generator values. $L_1,R_1,J$ imply
$f_i a_i=e_i d_i=1$ because all the $f_i a_i$ are equal and
$J$ pins one. The rows of $L_3$ and the two-letter rows of $R_3$
give
$$
        d_i=c_i=e_i^{-1},\quad a_i=b_i c_i,\quad
        c_j=b_{v i},\quad c_i=b_{t i}.
$$
The remaining triples give
$$
        b_i b_{t i}=b_{H i} b_{t r^{-1} i}.                       \tag{4}
$$
The two uses of $h$ on $A$ and on $B,C$ give the same products
$\prod b_i b_{t i}$. The full rows at $L_2,R_2$ follow by joining
the third-step rows. This leaves precisely (4) and the $h$ products.

Temporarily use a separate $Z_i=b_{t i}$ at every index. Then
$y_i=b_i Z_i$. Since $K^{-1}H=r^{-1}$, (4) is
$$
            Z_i^{-1}Z_{K^{-1}i}=y_i^{-1}y_{H^{-1}i}.
$$
Call this common value $w_i$. The $w$ products along $K^{-1}$ cycles
and along $H^{-1}$ cycles all telescope. At any leaf of the tree
in (1) the unique remaining $w$ is therefore one. Delete its edge
and repeat. Conversely setting both sides to one implies (4).
This gives exactly (2), with no commutativity assumption on the
variables.

## Subgroups and counting

For finite $G$ the rational exponent matrix of the nine phases has
full column rank. The phases are transitive together, since $P$
connects the first register and $L_2$ meets every name. The consecutive
right differences $P_i^{-1}P_{i+1}$ are therefore transitive too.
Indeed a rational function $f$ invariant under them makes
$f(P_i^{-1}x)$ independent of $i$. Then $f(x)-f(P_i^{-1}x)$ is in
the kernel of the exponent matrix by telescoping, hence zero.
Transitivity of the phases makes $f$ constant.

Use the free mother $F(p,q)$ on $M=54m$ sites $(x,i)$ with $x$
a name and $i$ a phase. Let $p$ increase $i$ cyclically and
$q(x,i)=(P_i x,i)$. The [full turn graph and return calculation](individual-cycle-thinning-in-the-commutator-mother.md#the-return-words)
uses only transitivity of the differences and their total length
here. Indeed on the full list $p^{-1}q^{-1}p q$ has
$M-12m+2$ cycles, with $12m$ vertices in the connected turn graph.
Consequently for a point stabilizer $U$ the quotient $U/N$ is
exactly $G$, where $N$ is generated by all first returns of
$p,q,[p,q]$ with access paths.

Take the subgroup **$N$ itself**. Its index in the free mother is
$Md$. For each conjugate of any of the three cyclic subgroups,
its intersections with $U$ and $N$ coincide. Indeed the former is
contained in $N$ by definition and $N\subset U$. Thus the return
subgroup for $N$ equals $N$. The [free-mother transfer](origami-sphere-lifts-on-one-four-cube-base.md)
gives an unmarked sphere with $24Md$ tetrahedra and at most 576
possible simultaneous classes of the new action per output.

In a fixed representative of the new action fix a site. The
projection to the old action is recovered, up to renaming, from the
block of size $d$ containing that site. All its translates are the
other blocks. This costs at most $\binom{Md-1}{d-1}$ choices.
In the old action mark phase zero on each $p$ cycle and give it one
of the six name types, at most $54^{6m}$ choices together. The
initial long cycle gives the $r$ order and all its indices up to
$m$ origins. $L_2$ identifies $B_i,C_i$ and gives $h$ on the
$A$ letters by first return. In $R_3$ the successor of $F_i$
is $C_{s i}$, giving $s$. This proves (3).

For $d=2$ the action above the old one can be written directly.
Keep the bit unchanged on $p$ arrows and add one on a $q$ arrow
exactly when its target has type $B,C,D$ or $E$. This is the value
of that target in the indicated $C_2$ quotient. Each pure return
has zero total by the relations. In a commutator excursion the two
$q$ steps use the same target name in opposite directions. On $U$
the bit is the surjection $G\to C_2$ from (2), by the same return
calculation. Hence when $|G|=2$ the new stabilizer is exactly $N$.

[Checks of the phase distances, group substitutions, lifts and decoder](verify_commuting_packet_registers.py)

For a check with both permutations nonidentity and $t$ not commuting
with $h$, take $m=5$, $h=(3\,4)$ and $s=(0\,1\,2)$. The $K$
cycles are $(0\,4),(1\,2\,3)$, with respective variables $a,b$.
The $y_i$ in order are $ba,ab,ab,bb,ba$. The $h$ products force
$ba=1$ and $b^2=1$. The sign quotient proves the order is exactly
two. The counting problem in (3) requires a growing family.
