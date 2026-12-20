# Interleaving inverse pairs and two incidence trees

Let $L=(1,\ldots,2m)$ and let $R$ be any perfect matching on its
sites. Choose words in $F_m$ with
$$
 d_{Ri}=d_i^{-1},\qquad Q_{Ri}=Q_i^{-1},\qquad
                      \prod_{i=1}^{2m} d_i Q_i=1.                 \tag{1}
$$
Require the $d_i,Q_i$ together to generate $F_m$ and the products
$d_iQ_i$ to **normally** generate it. Charge
$b=\sum_{i<Ri}(|d_i|+|Q_i|)$. This allows arbitrary interleaving of
the two visits to each pair.

## Exact transfer

The number of distinct $R$ passing at cost at most $b$ is at most
$E_{2m,2m+4b}$ in the [one-walk test](one-walk-in-a-free-group-for-the-unrestricted-mother.md).
Conversely, even with $b\le7m$ the growth question is unrestricted.
Indeed in the [one-letter conjugator test](one-basis-letter-per-conjugator-in-the-free-mother.md)
take the first list followed by the reverse of the second list,
matching identical indices. On the first list set
$d_i=H_i^{-1}$ and $Q_i=H_iJ_i$. The products on the two visits are
$J_i$ and $H_iJ_i^{-1}H_i^{-1}$. The matching reads the permutation.

For the forward direction add a fresh letter $z_i$ for each $i<Ri$
and set
$$
        W_i=z_i,\qquad W_{Ri}=d_i^{-1}z_i Q_i^{-1}.
$$
Thus $d_j=W_jQ_j^{-1}W_{Rj}^{-1}$ for **both** visits. Killing the
$W$ kills all $z$ and imposes $d_i^{-1}Q_i^{-1}=1$, equivalent to
$d_iQ_i=1$. Write $Q_0=Q_{2m}$ and
$$
    u_0=1,\qquad u_j=u_{j-1} Q_{j-1} d_j,\qquad u_{2m}=1
$$
where the last equality follows by cyclic rotation of (1).
Use all $2m$ sources in order with walk values $Q_0$, then the
targets in order $R1,\ldots,R(2m)$ with walk values $u_1,\ldots,u_{2m}$.
The pair words are $W$. The target product is
$$
 \prod_j u_j W_{Rj} u_j^{-1}
    =\prod_j Q_{j-1}d_j W_{Rj}
    =Q_0\left(\prod_j W_j\right)Q_0^{-1},
$$
as required. Multiply all walk values on the left by $Q_0^{-1}$ to
start at one. The target values include $Q_0^{-1}$ at the end,
so the generated group contains all $u_j$ and $W_j$. It recovers
$Q_j$ successively from $u_{j-1}^{-1}u_j=Q_{j-1}W_jQ_j^{-1}W_{Rj}^{-1}$,
then all $d_j$. This proves joint generation. The pair words cost
at most $2m+b$ and the steps at most $|Q_0|+2b$. The target list
alone reads $R$.

## Two necessary trees

Use any noncrossing permutation $C$ in $L$ order, so
$c(C)+c(L^{-1}C)=2m+1$ with $c$ counting cycles. Suppose each
$C$ cycle separately reads
$$
                     \prod_{j\text{ along the cycle}} Q_{L^{-1}j}d_j=1.
                                                                  \tag{2}
$$
The single cycle $C=L$ always works. Additional cuts give additional
tests. Use rightmost-first composition and put
$$
 A=L^{-1}C,\qquad H=A^{-1}RAR.
$$
Write $o(X,Y,\ldots)$ for the number of joint orbits. Call a pair
plane if $c(X)+c(Y)+c(XY)=2m+2o(X,Y)$. The left side is always at
most the right side. For instance, build $Y$ by transpositions
merging its cycles from the identity. Each drop in the orbit count
also merges two $XY$ cycles.

* Both $(A,H)$ and $(C,H)$ are plane, and $c(CH)=c(C)$.
  Their orbits form the two sides of a tree with one edge per
  $H$ cycle joining its two containing orbits.
* $R$ exchanges the $(A,H)$ orbits in pairs. A second tree has
  sides the $(A,R)$ orbits and the $(C,H,R)$ orbits, with one
  edge per $(H,R)$ orbit, each comprising two $H$ cycles.

Here are two rank estimates proving this. Regard the $2m$ words
$d_i,Q_i$ for $i<Ri$ as formal generators in (2). Each has one
positive and one negative occurrence. On the $4m$ slots let $V$
rotate each row and $I$ pair inverse occurrences. Write
$c=c(C)$ and $k=o(C,H,R)$. The incidence graph on the rows has
$k$ components, since $d$ pairs sites by $R$, the shifted $Q$ by
$L R L^{-1}=C A^{-1} R A C^{-1}$, and $A^{-1}RA=HR$.
Also $f=c(VI)=c(CH)$, since $(VI)^2$ on the $Q$ slots acts by
$C R (L R L^{-1})$, conjugate to $CH$.

Over either $\mathbb Q$ or $\mathbb F_2$, signed slot values
$x_{Ii}=-x_i$ summing to zero in each row have dimension
$2m-c+k$ by incidence rank. Evaluation by the actual free words
gives an $m$-dimensional subspace by joint generation. Over
$\mathbb F_2$ it meets the subspace killing $d_iQ_i$ only in zero
by normal generation. This latter subspace contains all assignments
$d_i=Q_i$ constant on $(A,R)$ orbits, since $L^{-1}C=A$.
Consequently
$$
                           g=o(A,R)\le m-c+k.                     \tag{3}
$$

Over $\mathbb Q$ the evaluation subspace is isotropic for the
alternating form
$$
    \omega(x,y)=\sum_{\rm rows}\ \sum_{i<j}(x_i y_j-y_i x_j)
$$
in row order. Indeed map the free basis to the group of triples
$(a,b,t)$ with additive first two coordinates and last coordinate
$t+t'+ab'-ba'$, using the two evaluations as first coordinates
and zero as last. On summing the last coordinates of (2), the
individual contributions cancel between inverse occurrences.

The radical has dimension $f-k$. Choose row primitives
$x_i=\lambda_i-\lambda_{V^{-1}i}$. Then
$\omega(x,y)=\sum_i(\lambda_i+\lambda_{V^{-1}i})y_i$.
This vanishes for all allowed $y$ exactly when the coefficient
differences across mates are a row incidence coboundary. Equivalently
one can shift $\lambda$ by row constants to make the coefficients
equal across mates, since the shifts add twice those constants.
Together with $x_{Ii}=-x_i$ this says precisely
$\lambda_i=\lambda_{V^{-1}Ii}$. These choices have dimension
$c(V^{-1}I)=f$, with kernel the $k$ component constants.
The dimension bound for an isotropic space gives
$2m\le (2m-c+k)+(f-k)$, hence $f\ge c$.

Now write $h=o(H,R)$, $u=o(A,H)$ and $v=o(C,H)$.
The product $H$ of two perfect matchings has two cycles in each
$(H,R)$ orbit, by following alternate edges. Both proposed
incidence graphs are connected since $A,C$ generate $L$.
Thus $h\ge g+k-1$ and $u+v\le 2h+1$. As $RAR=AH$ and
$RHR=H^{-1}$, $R$ permutes the $(A,H)$ orbits. The cycle inequality
for $(A,H)$ and (3) give
$$
   2g\ \ge\ u\ \ge\ m+1-c+h\ \ge\ m-c+g+k\ \ge\ 2g.
$$
All are equal. For $(C,H)$ we get
$v\ge c+h-m=2h+1-u$ using $f\ge c$. This too is equality, proving
both assertions. In particular $h=2k-1$ when $C$ is a matching.

## When both cuts are matchings

Let $C$ be a noncrossing perfect matching. If $R$ preserves parity
there is no pass. Indeed $C$ reverses parity, so $A,H$ preserve it
and each $(C,H,R)$ orbit contains at least two $(H,R)$ orbits.

More generally, with $t$ fixed sites of $CH$, the number of possible
$(C,R)$ is at most
$$
                            2^{O(m)} m^{O(t)} .                  \tag{4}
$$
This is exponential whenever $t=O(m/\log(m+1))$. It includes all
parity-reversing $R$, since then $H$ preserves parity and $t=0$.
More generally, if $b$ sites are in the less frequent parity type
of $R$ (preserving or reversing), then $t\le 2b$. A fixed site of
$CH$ must change parity under $H$, requiring different parity types
at its two $R$ steps.

To prove (4), first count a single $(C,H,R)$ orbit of size $s$
up to naming. Set $a$ equal to the number of sites there at which
$CHi\ne H^{-1}Ci$. It counts sites on cycles of $CH$ longer than
two. Since $c(CH)=m$, the total excess over length two of these
cycles is $t$, so $\sum a\le3t$.

Fix $H$ up to naming, with $b_j$ cycles of length $j$. Its centralizer
has size $Z=\prod_j j^{b_j} b_j!$. An involution inverting $H$
permutes its cycles by an involution of equal lengths and uses one
shift per exchanged pair or preserved cycle. There are at most
$2^{O(s)}\sqrt Z$ such choices. Indeed an involution on $b$ objects
uses a subset of $2l$ moved objects and a matching on them, with
$(2l-1)!!\le\sqrt{(2l)!}$, and all shift choices cost at most
$\prod j^{b_j}\le2^s$. This applies to $R$.

For $C$ record the exceptional sites and their images under $CH$
in at most $s^{2a}$ choices. On each $H$ cycle meeting an exception,
propagate $C$ from the given images by $CHi=H^{-1}Ci$ until the
next exception. Each remaining whole cycle maps to a whole cycle
in reversed order. Its image is also nonexceptional since $C$ is
an involution. The preceding estimate therefore bounds the remaining
choices by $2^{O(s)}\sqrt Z$. Divide the joint count by at least
$Z/s$, since simultaneous conjugation by the centralizer of $H$
has stabilizer of size at most $s$ by transitivity. The cycle types
of $H$ cost at most $2^s$ choices.

Each $(A,R)$ orbit costs only exponentially many choices in its
size. It consists of two plane $(A,H)$ orbits. Connected plane pairs
have exponential inventory by the rooted plane map encoding
(cut a spanning tree and pair remaining ends in noncrossing order).
The action of $R$ from one half to the other is determined by one
image, since $RAR=AH$ and $RHR=H^{-1}$.

Record the second tree as a rooted ordered tree. In each recorded
orbit canonically order the incident $(H,R)$ orbits, mark the parent
edge and list children in the induced order. For gluing across each
edge, the image of one site determines the entire identification by
transitivity on that edge. The sizes of the edge sets sum to $2m$
and the sizes of the vertex sets sum to $4m$, so these choices
including the sizes and exception counts have exponential inventory.
This recovers the glued permutations up to naming. Since
$L=C A^{-1}$, returning to the fixed full order costs at most $2m$
choices, proving (4).

As an explicit check when $R$ reverses parity, write the order as
$T_i,B_i,T_{Si},B_{Si},\ldots$ for $S$ a full cycle on $m$ indices,
and $C T_i=B_{pi}$, $R T_i=B_{ri}$. On the $B$ indices the pair
$X=r p^{-1}$, $Z=p S r$ commutes. Indeed $H_B=ZX^{-1}$ and
$(RC)_B=X$, while $R,C$ both invert $H$ since $t=0$. The second
tree then glues plane $(A_B,H_B)$ orbits to commuting $(X,Z)$
orbits along $H_B$ cycles. The even words in $R,C$ are generated by
$RC$ and an inserted $H$ can be moved to the start up to inversion.

[Checks of the transfer, ranks, trees and parity charts](verify_interleaving_inverse_pairs.py)
include all cuts through six sites and matching cuts on eight. Use
`--full` to check every noncrossing cut on eight sites.
