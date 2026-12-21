# Interlacement of a spanning tree in a common order of the mother

Use the balanced [matching test](two-orders-of-one-red-and-blue-matching-in-the-free-mother.md)
on $n=2m$ cosets. The permutations $R,U,W$ are pairwise compatible,
$R$ is a perfect matching, and $c(U)+c(W)=m+2$. Compatibility
means joint transitivity and $c(X)+c(Y)+c(XY^{-1})=n+2$.
The counting bound here needs only these permutation hypotheses.

Take any full order $L$ with $U,W\le L$. Such orders exist by
[successive merges](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
Use any subset $A$ of pairs of $R$ forming a spanning tree on the
cycles of $U$. It exists by transitivity of $R,U$. The unused
pairs need not be a tree on $W$.

Colour the tree edges arbitrarily, with $k_i>0$ pairs of each
used colour $i$. In each separate colour let $r_i$ be the binary
rank of the alternating-endpoint matrix in $L$. This matrix has
one row and column per edge of that colour, with entry one if
the ends of the two pairs alternate. Put
$$
        b=\sum_i \left(2k_i\log\frac{n}{2k_i}+\log(r_i!)\right).   \tag{1}
$$
For an empty tree put $b=0$. Minimize over all the choices above,
also allowing exchange of $U,W$.

**Count.** The number of simultaneous conjugacy classes with
minimum at most $B$ is at most
$$
                              C^n e^B .                           \tag{2}
$$
In particular it is exponential if the tree can be divided into
a bounded number of noncrossing submatchings. The number of
colours may also grow. It suffices that successively removing
one noncrossing colour always takes at least a fixed positive
fraction of the remaining pairs. More generally that conclusion
still holds when each removed class of $k$ pairs has rank
$O(k/\log(2k))$.

## Encoding both orders

Record $(R,U)$ up to names at exponential cost by compatibility.
Mark which pairs belong to the tree, with one bit per pair.
Independently, in numerical $L$ order give $U,W$ at exponential
cost as two noncrossing prefixes. Record the ordered nonempty
colour sizes by a composition, costing $O(n)$ bits. Mark the
sites in each colour in $L$ order. The number of choices is at most
$$
            \prod_i {n\choose 2k_i}
              \le e^n\prod_i (n/(2k_i))^{2k_i}.
$$
On the $2k_i$ sites of one colour let $L_i$ be the restricted
order and $M_i$ the matching of that colour. By the
[successor calculation](the-successor-matrix-and-signed-interlacement-on-the-cubic-clock.md#switching-a-successor),
$c(M_i L_i)=1+k_i-r_i$. The
[ordered permutation pair bound](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices)
therefore gives at most $C^{2k_i} r_i!$ choices, marking the
origin to fix the numerical positions. The ranks can be given
in unary.

Now $A,U$ are known in both records. Together they act
transitively by the spanning tree. Thus one image of a site
specifies the identification completely by propagation.
This recovers $R,U,W$ and proves (2). The same proof applies
to the fixed first order in the two-order count, where the
fixed $R,U$ permit at most $n$ renamings per triple.

For the successive removals, if a fraction $\epsilon$ is taken
each time, $k_i\le n(1-\epsilon)^{i-1}$. Use
$x\log(1/x)=O(\sqrt x)$ on $[0,1]$ to bound the first terms
of (1) by a convergent geometric sum times $n$. The rank terms
sum to $O(\sum k_i)$ under the stated hypothesis.

## A bound independent of the common order

For a partial matching $T\subseteq R$ write $d_W(T)$ for
the graphic rank of its edges on the $W$ cycles. It is
$c(W)-o(T,W)$, with isolated vertices counted. For every
choice of the common order,
$$
          \operatorname{rank} I_L(T)\le 2d_W(T).                  \tag{3}
$$
The same holds for $U$. Here $I_L(T)$ is the alternating-endpoint
matrix on the indicated pairs. Indeed, multiply $W$ successively
by the pairs of $R$, beginning with those of $T$. Each edge joining
two graph components merges permutation cycles. In the whole
process there are precisely $c(W)-1$ merges by compatibility,
all accounted for by graph joins. Thus
$$
                       |T W|=|W|-|T|+2d_W(T).
$$
Since $W\le L$, the triangle inequality gives
$|T L|\le |L|-|T|+2d_W(T)$. The successor calculation with
unmatched sites fixed gives (3).

In the two-order form, take the original red tree $A$ on $U$ and
the original blue tree $B$ on $W$. The value $d_W(A)$ is exactly
the rank of the red against blue crossing matrix in $K$. Indeed
use binary differences along the blue tree as coordinates for
potentials on $W$ cycles modulo constants. Since $W^{-1}=B K$,
the jump from the predecessor of a site to that site in $K$
is the difference across its blue pair, zero on red sites.
Summing between the two red ends gives exactly the crossings.
The resulting map has rank $d_W(A)$ by incidence. The other
order gives $d_U(B)$ by the same argument with $U=A C$.
Consequently the count is at most
$$
                    C^n \big(2\min(d_W(A),d_U(B))\big)! .
$$
This bound tolerates arbitrarily many crossings at low rank.

## A necessary condition for a superexponential family

Fix $0<\epsilon<1$ and $D>0$. Whenever the normalized logarithm
of the passing count is unbounded, there are examples in which
**every** common order and **every** spanning tree on either
side contain arbitrarily large subsets $T$ of tree edges with
the following property. Every $J\subseteq T$ with
$|J|\ge\epsilon |T|$ has
$$
           \operatorname{rank} I_L(J)>D|J|/\log(2|J|).
$$
Here the subset can depend on the order and the tree.
Indeed otherwise one can repeatedly remove a qualifying
low-rank class down to bounded size, then use singletons.
Equation (2) gives an exponential count. This implication uses
the unrestricted reduction and the fact that naming at fixed
$R,U$ costs only a linear factor.

## Why a single noncrossing tree is insufficient

For instance, on twelve sites in image order from zero take
$$
\begin{aligned}
 R(i)&=i\mathbin{\mathrm{xor}}1,\\
 U&=(11,7,9,10,4,2,5,8,3,6,1,0),\\
 W&=(9,8,6,2,7,10,5,4,3,0,1,11).
\end{aligned}
$$
The triple passes the group test. Each of the eight common
orders $L$ forces an alternating pair in every spanning tree
on either side. The two-colour bound still applies.

[Verification](verify_common_order_ranks.py) checks the group
by free eliminations, enumerates just the common orders for
this example, and compares both ranks over the two trees.
