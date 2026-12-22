# Both generators cubic in fixed twists

Use right actions. For fixed numerical $J,K$ on $3m$ sites, transitive
together and consisting entirely of triples, count the permutations $R$
such that
$$
             KR=RJ,\qquad R\text{ consists entirely of triples},
             \qquad W(R;J)\cong C_3.                         \tag{1}
$$
Here $W$ has one letter per $J$ cycle and the positive words around
the $R$ cycles. It always maps onto $C_3$ by sending every letter to
the same generator. Let $U_m$ be the maximum of this count over $J,K$.
For absolute $C,L$,
$$
                 S_N\le C^N \max_{\substack{m\le LN\\m\equiv -1\bmod 27}}
                                    U_m .                    \tag{2}
$$
In particular an exponential bound on these fixed-pair counts would
suffice for the unrestricted bound. The mother for $J,R$ is $C_3*C_3$.
We use the positive group in (1), with no converse transfer claimed.
In the construction below $m=27\ell-1$ and a transversal replaces the
three doublets of the [preceding construction](three-doublets-in-cubic-twists.md)
by a propagation rule on a single cycle of addresses.

## Input with phases

Use the [six copies](triples-in-the-three-by-six-mother.md#six-copies-of-the-original-names)
of the [Nielsen input](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md#every-flag-table-embeds-in-this-positive-problem-with-lengths-two-and-three).
On $n=9\ell$ names we have $P,T$ of type $2^{3\ell}3^\ell$,
$Q=TPT^{-1}$ and $W(T;P)=1$. A phase $c_x\in\mathbb Z/3$ is constant
on each $P$ cycle. Give the Nielsen letters $u_i,w_i,z_k$ phases
$0,2,1$ respectively. Every $T$ triple reads phases decreasing by
one at each step. Every $T$ doublet has distinct phases. Indeed the
triples read $u_i w_i z_{\rho(u_i)}$ and the doublets read
$w_i z_{\rho(w_i)}$ or $k z_k$ with $k$ of type $u$ or $w$.

In the six-copy model write $J_0,K_0,R_0$ for the original permutations.
The old $J_0$ letters $X_i,Y_i$ occur on $o_i,z_i$, respectively.
The $o,z$ words read $X$ around $T$ and $Y$ around $T^{-1}$. The
internal words at each $i$ are
$$
 \begin{array}{c|c}
       (s_i,u_{iT})&Y_i X_{iT}\\
       (t_i,v_{iT})&Y_i X_{iTP}.
 \end{array}
$$
Choose one representative per $T$ cycle, also one per $Q$ cycle.
The square incidence matrix of $T,P$ is unimodular by abelianization.
Transport by $T^{-1}$ replaces $P$ cycles by $Q$ cycles without
changing the $T$ orbits. A nonzero determinant term therefore supplies
the representatives.

## Addresses and fixed marks

Write each $T$ cycle starting at its representative $i$. On a doublet
$(i,k)$ choose the address $a$ so that the ordered pair $(x,a)$ of
its two sites has $c_a=c_x-1$. This allows either $a=i$ or $a=k$.
On a triple $(i,j,k)$ take $a=j$. Distinguish one triple. The address
set $D$ has $4\ell$ members. Fix a full cycle $b$ on $D$, for example
in increasing numerical order.

Use fresh letters $B_a$ indexed by addresses. For each doublet use
a fresh $A$ indexed by its address. For each triple use a fresh $A$
indexed by its **representative** $i$, and a further letter $C$
indexed by $i$ unless this is the distinguished triple, where $C=A$.
Write $B=B_a$ and $B'=B_{ab}$ locally. Insert one occurrence after
each indicated old site.
$$
\begin{array}{c|c|c|c|c}
 T\text{ cycle and address}& A & B & B' & C\\\hline
 (i,k),\ a=k &o_k,z_k,u_k&v_k&s_k,t_k&-\\
 (i,k),\ a=i &o_i,z_i,s_i&t_i&u_i,v_i&-\\
 (i,j,k),\ a=j &s_i&v_j&s_j,t_j&u_i,v_i
\end{array}                                                     \tag{3}
$$
For each nondistinguished triple add the pure word $A A C$.

The three occurrences of each $B$ are its own entry and the two
entries at the preceding address on $b$. Each $A,C$ also occurs
exactly three times. Every old doublet receives exactly one insertion
and the old triples are unchanged. In particular for $(i,j,k)$ the
two internal words at $i$ receive $A,B$ at opposite ends, those at $j$
both receive $B'$ after $Y$, and those at $k$ both receive $C$ after $X$.
Use the [site insertion rule](one-extra-return-in-cubic-twists.md#adding-occurrences-with-no-unknown-identifications)
with any fixed ordering of occurrences of each letter. The $J$ triple
is on its occurrences and the matching $K$ triple on their predecessors,
so $KR=RJ$. All three permutations consist of triples. The count is
$$
                  m=2n+8\ell+(\ell-1)=27\ell-1.
$$

Only sets with finite marks are needed for (3). Mark the two types of
doublet addresses, the triple representatives with the distinguished
one indicated, and the triple addresses. No matching of representatives
to addresses is supplied. For the triple row all $A,C$ entries and
the pure word use only $i$, and all $B,B'$ entries use only $j$.
Thus $J,K$ are fixed by these marks and $J_0,K_0$ with its six site
types, independently of $R_0$. The numerical indices on the copies
are read from $o_i$ as in the six-copy model. For example $u_i=o_iJ_0$,
$z_i=u_iK_0^{-1}$ and $v_i=u_iK_0$.

## Solving the words without commuting letters

At every nonrepresentative the two internal words have the same
insertion at corresponding positions. Equating them gives
$X_{iT}=X_{iTP}$. The omissions are one per $P$ cycle since $QT=TP$.
Thus every such equality holds, and $X$ is constant on each $P$ cycle.

On $(i,k)$ with address $k$ the equations at $i$ read
$Y_i X_k A=Y_i X_k B=1$, so $A=B$. The $o$ word $X_i X_k A=1$
gives $Y_i=X_i$. The equation at $k$ gives $Y_k=X_i^{-1}(B')^{-1}$.
Substitution in the $z$ word $Y_i Y_k A=1$ gives $B'=A$.
For address $i$ the equations read $Y_i A X_k=Y_i B X_k=1$,
and $X_i A X_k=1$. Again $A=B$ and $Y_i=X_i$. Now
$Y_k=(B')^{-1}X_i^{-1}$, and $Y_i A Y_k=1$ forces $B'=A$.
Thus in either case the $o$ word reads $X_x X_a B=1$ cyclically.

On $(i,j,k)$ the internal equations give
$$
 Y_i A=X_j^{-1}=B Y_i,\qquad
 Y_j=X_k^{-1}(B')^{-1},\qquad Y_k=C^{-1}X_i^{-1}.
$$
The $o,z$ words are $X_i X_j X_k=Y_i Y_k Y_j=1$. Hence
$$
 B'=Y_i C^{-1} X_i^{-1}X_k^{-1}
    =Y_i C^{-1}X_j=Y_i C^{-1} A^{-1}Y_i^{-1}.
$$
For the ordinary triples $C=A^{-2}$ gives $B'=B$. For the distinguished
one $C=A$ gives $B'=B^{-2}$. As $b$ is one cycle, all $B$ coincide
with some $g$ and $g^3=1$.

Write $X_x=g^{c_x}h_x g^{1-c_x}$, so the $h$ are again constant on
$P$ cycles. In each $o$ word the powers between successive $X$ letters
cancel by the phase rule. On a doublet take the order $X_x X_a g$
and include its final $g$ in the cancellation. Each resulting word
is conjugate to the original $T$ word on the $h$ letters. The input
test $W(T;P)=1$ forces every $h_x=1$, hence $X_x=g$. The binary
equations now give $Y_i,Y_k,A$ in $\langle g\rangle$. On a triple
$B Y_i=X_j^{-1}$ gives $Y_i$ in the same subgroup, then $A,C,Y_j,Y_k$
also lie there. Consequently $W(R;J)$ is generated by $g$, of order
dividing three. Sending every letter to a generator of $C_3$ shows
the order is exactly three.

## Counting and translated ranks

The old $J_0,R_0$ action is recovered by restriction and first returns.
All inserted sites on old words are reached by $R$, and the pure words
share letters with the old words. Thus $J,R$ are transitive together.
The square matrix $M$ counting intersections of $R$ cycles with $J$
cycles has determinant $\pm3$ by (1). Transitivity of $J,K$ follows
by the [orbit argument](one-extra-return-in-cubic-twists.md#what-happens-for-triples)
over $\mathbb Q$. Indeed for a $J,K$ invariant function $f$ the two
$J$ invariant functions $f(x)$ and $f(xR^{-1})$ have equal sums on
all $R$ cycles. They agree by invertibility, hence $f$ is constant.

The original $J_0,K_0$ are connected plane pairs with at most
exponential inventory up to simultaneous renaming. Fix a numerical
representative and finite marks as above. First returns of $R$
on the old $J_0$ ends recover $R_0$ exactly. Thus the count at
these data is at most $U_m$. The exponential mark cost and the
original comparison in the six-copy construction give (2).

In fact for every twist in (1) with $3\nmid m$, the indicators of the
cycles of $R,J^{-1}RJ,JRJ^{-1}$ together have rank **$3m-2$** over
$\mathbb F_3$, and any two of these permutations generate a transitive
group. To see this, let $V$ be the span of the $R$ indicators, $L$
transport by $J$, and $N=1+L+L^2=(L-I)^2$. Since $|\det M|=3$,
$NV$ has dimension $m-1$. Its coordinates on $J$ cycles sum to zero
since each $R$ cycle has length three. Pick $m-1$ vectors in $V$ with
independent $N$ images. Their images by $I,L-I,(L-I)^2$ are independent
by the [translate test](one-extra-return-in-cubic-twists.md#the-translate-test).
Within their span the $L$ fixed subspace is exactly $NV$. The all-ones
vector lies in $V$ but outside that span since $3\nmid m$. This gives
rank at least $3m-2$, and equality follows from the two dependencies
equating the sums of the three lists. Any additional common vector
of two lists besides constants would give an additional dependency,
so their joint orbit count is one.

[Checks of the insertions, words, first returns and ranks](verify_both_cubic_twists.py).
