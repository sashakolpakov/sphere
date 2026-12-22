# Only three doublets in cubic twists

Use the right-action notation of [one extra return](one-extra-return-in-cubic-twists.md).
For fixed numerical $J,K$ consisting of triples on $3m$ sites,
with $\langle J,K\rangle$ transitive, count $R$ satisfying
$$
                  KR=RJ,\qquad W(R;J)=1,\qquad
                  R\ \text{of type}\ 2^3 3^{m-2}.                 \tag{1}
$$
Write $D_m$ for the maximum over the fixed pairs. For absolute
constants $C,L$,
$$
                     S_N\le C^N\max_{m\le LN} D_m .
$$
In particular an exponential bound at this one type suffices
for the unrestricted upper bound. As before this is one way.
Here $c(R)=m+1$, and these are exactly the lengths forced by
that minimum if all cycles have length two or three. The translate
test implies $J,K$ have positive genus. We stay in the mother
$C_3*C_6$.

## The old words

Use the [six copies](triples-in-the-three-by-six-mother.md#six-copies-of-the-original-names)
of a Nielsen input with $n=9j$ sites, $P,T$ of type $2^{3j}3^j$,
$q=c(P)=c(T)=4j$, and $Q=TPT^{-1}$. Write $J_0,K_0,R_0$ for
the six-copy permutations. There are letters $X_i,Y_i$ read on
$o_i,z_i$ respectively. The old words are as follows.

* On the $o$ and $z$ sites read $X$ in $T$ order and $Y$ in
  $T^{-1}$ order.
* For every $i$ read the two internal words
  $Y_i X_{iT}$ and $Y_i X_{iTP}$, on the respective ordered
  pairs $(s_i,u_{iT})$ and $(t_i,v_{iT})$.

Choose one representative $i$ per $T$ cycle so as also to have
one per $Q$ cycle. Indeed the incidence matrix of $T,P$ cycles
is unimodular by abelianization of $W(T;P)=1$. Translating
the second list by $T^{-1}$ gives $Q$ and leaves all $T$ cycles
unchanged. A nonzero determinant term gives the desired common
transversal. There is no condition on the relative lengths
of the cycles paired by this choice.

For each $T$ cycle define an address $a$ and position $d(a)$
as follows, with the order starting at its representative $i$.
$$
\begin{array}{c|cc}
    T\text{ cycle} & a & d(a)\\\hline
          (i,k)&k& k\\
          (i,j',k)&i& j'
\end{array}
$$
Thus $d$ is a bijection from the address set $D$ to the
position set $E$. We will have to specify these two sets and
the type of each address, but **not** the bijection $d$.

## Insertions at fixed ports

Distinguish one doublet address $a_*$, which exists since $j\ge1$.
Introduce letters $A_a,B_a$ for all addresses, omitting
$A_{a_*}$. Use any bijection $b:E\longrightarrow D$.
Insert a letter after the indicated site in the old word.
$$
\begin{array}{c|c|c}
     \text{index}&\text{letter}&\text{sites}\\\hline
  a\ \text{doublet},\ a\ne a_* &A_a& u_a,\ o_a,\ z_a\\
  a\ \text{doublet}           &B_a& v_a\\
  a\ \text{triple}            &A_a& s_a,\ u_a,\ v_a\\
  a\ \text{triple}            &B_a& t_a\\
  l\in E                       &B_{b(l)}& s_l,\ t_l
\end{array}                                                     \tag{2}
$$
These are disjoint sites since the triple addresses are outside
$E$. Each new letter occurs exactly three times. Apply the
[site insertion rule](one-extra-return-in-cubic-twists.md#adding-occurrences-with-no-unknown-identifications):
split a site into two, keep its $J_0$ end on the first part
and its $K_0$ end on the second, and insert the second part
immediately after the first in $R$. At each new letter use
the three second parts for one $J$ cycle and the three first
parts in corresponding order for a $K$ cycle. This gives
$KR=RJ$. In particular for fixed $b$ and the indicated sets
and types, the new $J,K$ do not use the unknown $R_0$.

Every old internal doublet receives one extra occurrence except
$(s_i,u_{a_*})$ for the representative of the distinguished
doublet. To check this, for $(i,k)$ in $T$ the two words at
$i$ receive insertions after their $X$ letters and the two
at $k$ after their $Y$ letters. For $(i,j',k)$ the two words
at $i$ and at $j'$ receive insertions after their $Y$ letters,
and the two at $k$ after their $X$ letters. Among the old
$o,z$ words the only unchanged doublets are those of the
distinguished cycle, and the triples are unchanged. There
are $2q-1$ new letters and no new words. Hence
$$
             m=2n+2q-1=26j-1,\qquad c(R)=2n+2q=m+1,
$$
with exactly three doublets as claimed. The action of $J,R$
is transitive by first returns. Once the positive test holds,
the [orbit argument](one-extra-return-in-cubic-twists.md#what-happens-for-triples)
also gives transitivity of $J,K$.

## Solving the positive words

For every nonrepresentative $i$ the two internal words received
the same inserted letter in corresponding positions. Equating
them gives $X_{iT}=X_{iTP}$. The omitted comparisons, one per
representative, are precisely one per $P$ cycle since $QT=TP$.
Thus all comparisons hold. The two words at each representative
now imply $A_a=B_a$, interpreting the absent $A_{a_*}$ as the
identity. Write $Z_a$ for the common value, so $Z_{a_*}=1$.

We show
$$
                       Z_a=1\quad\Longrightarrow\quad
                       Z_{b(d(a))}=1 .                         \tag{3}
$$
For $Z_a=1$ both words at the representative $i$ give
$Y_i=X_{iT}^{-1}$. For a triple $(i,j',k)$ both words at
$k$ give $Y_k=X_{kT}^{-1}$ as well, since their insertions
are both $A_a$ by $kT=i=a$. For either type all the sites
in the cycle except $l=d(a)$ now have $Y_x=X_{xT}^{-1}$.
The $o,z$ words reduce to the unmodified products of $X$
and $Y$ around this cycle in opposite orders. Therefore
$Y_l=X_{lT}^{-1}$ also. Indeed the inverse in reverse order
of the $X$ word is exactly the $Y$ word with this substitution,
up to cyclic shift. The word on $(s_l,u_{lT})$ now reads
$Y_l B_{b(l)} X_{lT}=1$, proving (3).

If $a\mapsto b(d(a))$ is a single cycle on $D$, (3) kills
all new letters. The restored words then give the original
trivial group. No commutativity or abelianization was used in
this implication.

## Accounting for the bijection

Fix the old $J_0,K_0$ and marks as well as the two sets $D,E$,
the types and $a_*$. For any one of the old choices of $R_0$
giving these data, a uniform random $b$ makes $b\circ d$
a full cycle with probability $1/q$. This is true for each
choice separately. Hence there is **one** $b$ retaining at
least a $1/q$ fraction of them all, by averaging the number
retained. We need no code for $b$ because for this entire
fraction we use the same numerical $J,K$ in the maximum $D_m$.
Distinct old numerical twists give distinct new ones by first
returns to the old $J_0$ ends.

The original plane pairs have at most exponential inventory up
to simultaneous renaming. Take one numerical representative of
each. The six site types are finite marks, and the numerical
indices on the six copies are then read from the $o$ names
using $J_0,K_0$ as in the six-copy calculation. The two sets,
the types, and the distinguished address cost at most
exponentially many choices. No lists of matched addresses are
supplied. The factor $q$ from averaging and these costs are
absorbed into the original exponential allowance. This proves
the comparison.

[Checks of the lengths, the simultaneous transversal, propagation
and recovery](verify_three_doublets.py).
