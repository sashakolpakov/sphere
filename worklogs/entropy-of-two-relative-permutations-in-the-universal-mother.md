# Two relative permutations retain all but linearly many bits

Let $P,Q$ be **independent** random permutations on $n$ names,
with arbitrary laws. Use rightmost-first products and logarithms
to base two. There is an absolute constant $c$ such that
$$
 H(P,Q\mid P^{-1}Q,PQ^{-1})\le cn .                              \tag{1}
$$
For involutions both products are $PQ$. In particular for arbitrary
sets $\mathcal B,\mathcal C$ of involutions in $S_n$,
$$
       |\mathcal B\mathcal C|\ \ge\
                     2^{-cn}|\mathcal B|\,|\mathcal C| .         \tag{2}
$$
If $BZ$ is the unknown permutation in the
[universal involutive chart](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
of the flag mother, its entire passing family satisfies (2).
We give additional constraints on its product set below.

A particular product can have factorially many factorizations.
For instance the identity has one for every element of
$\mathcal B=\mathcal C$. The assertion in (1) concerns conditional
entropy averaged over the actual law of the product.

## Reading one alternating cycle

Use the two permutations as matchings between distinct left and
right copies of the names. Start each cycle at the least left
name outside all previously read cycles. Follow $Q$ forwards,
then $P$ backwards, repeating until returning to the start. This
reads a cycle of $L$ edges, possibly a doublet. The total of
the lengths is $2n$.

Given the products, all its even positions on the left are known,
including its length. Its odd positions on the right follow from
any one of them by iterating $QP^{-1}$. Consequently the image
of **any one** edge from its known left end suffices for the
whole cycle.

At the start of a cycle condition only on the previously read
cycles, leaving the products out of the conditioning. These data
prescribe individual entries of each matching. The minimum-start
rule and all stopping decisions are determined by entries already
read. Thus the conditional law is still a product, also after
every prefix of this traversal in which we have read individual
edges. In particular all such histories are rectangles in the
space of matching pairs.

For an actual edge of $P$ between $j$ and $a$, put its initial
cost equal to $-\log \Pr(Pj=a)$ in this start-of-cycle law,
and use the analogous cost for $Q$. This is also the cost of
the reverse query, since the events coincide. Let $m$ be the
smallest initial cost on the cycle. With the products as side
information, send a position attaining $m$ in at most $L$ bits,
then its right endpoint by a prefix code for that initial
marginal in at most $m+1$ bits. The decoder now knows the
complete cycle and can use the corresponding new history to
choose the next code. It never needs to infer which edge would
be cheapest. We must bound the expectation of $\sum m$.

## The potential

For the current posterior marginal arrays $p_{ja}=\Pr(Pj=a)$
and $q_{ja}=\Pr(Qj=a)$ use
$$
 \Phi=\sum_{j,a}(p_{ja}^{3/2}+q_{ja}^{3/2})\le 2n .
$$
The posterior here always refers to revealing edges in traversal
order without conditioning on either product or the choice of
a cheap edge. Each entry is a bounded martingale, so $\Phi$ is
a submartingale. Write $\Phi_0,\Phi_L$ for the initial and last
values on one cycle. We prove
$$
 \mathbb E[m]\le 6\mathbb E[L]
           +K\,\mathbb E[\Phi_L-\Phi_0]                         \tag{3}
$$
in its start-of-cycle law, with $K$ absolute.

For $1\le r\le L$ let $s_r$ be the negative logarithm of the
conditional probability of the actual answer at step $r$, given
the preceding steps. Append a repeat of the first query, so
$s_{L+1}=0$. If $m>6L$, take the first $r$ with
$$
                         s_r<m-2(r-1).
$$
Such an $r$ exists and is at least two. With $b=s_{r-1}$ we have
$$
 b\ge m-2(r-2)>m/2,\qquad b\ge 2r,\qquad
 s_r<b-2,\qquad s_r<m-2 .                                      \tag{4}
$$
Indeed $L\ge2$ and $r\le L+1$. This also works when the drop is
first seen at the repeated query.

Fix a possible index $r\ge2$. Look just before query $r-1$,
stopping the history at the end of the cycle if already finished.
Only histories still needing that query will be used. Denote its
possible answers by $a$ and their probabilities by $q_a$, writing
$b=-\log q_a$ for the corresponding cost. The following query
is at $a$ in the **other** matching, in the opposite direction.
Call its possible answers $j$. Let $p'_{ja}$ be these probabilities
just before query $r-1$, and $p_{ja}$ their values at the start
of the cycle. We allow transposing and interchanging the names of
the arrays in this calculation.

By independence in this history the two successive answers have
probabilities $q_a p'_{ja}$. This applies also to the last edge
followed by the repeated query. A pair witnessing (4) must have
$$
                  q_a<p'_{ja}/4,\qquad p_{ja}<p'_{ja}/4.
$$
Here the second inequality follows because $m$ is no larger than
the initial cost of the actual edge queried at $r$.

For $u,v\ge0$ set
$$
 D(u,v)=u^{3/2}-v^{3/2}-\tfrac32\sqrt v\,(u-v).
$$
Convexity gives $D\ge0$, and $v\le u/4$ gives
$D(u,v)\ge u^{3/2}/4$ by dropping the positive $v^{3/2}/2$ term.
Thus on the indicated pairs, with $u=p'_{ja}$ and $v=p_{ja}$,
$$
 2b q_a u\ \le\ 2b\,2^{-b/2} u^{3/2}
       \ \le\ K_0\,2^{-r/2}D(u,v).
$$
We used $q_a\le u$, $b\ge2r$ and boundedness of $b\,2^{-b/4}$.
This bounds the contribution $m\le2b$ even though the event
specifying the first drop can depend on the rest of the cycle.
Sum over $a,j$, permitting every entry in both arrays on the right.

The expectation of the full sum of $D$ at this history is exactly
$\mathbb E[\Phi_{\min(r-2,L)}-\Phi_0]$, by cancellation of the
linear terms in the martingale. It is at most
$\mathbb E[\Phi_L-\Phi_0]$ by conditional Jensen applied to
the arrays at the end of the cycle. Summing the geometric series
in $r$ and including $m\le6L$ proves (3).

Now sum (3) by conditional expectation over successive cycles.
The potential differences telescope, the lengths sum to $2n$,
and the number of cycles is at most $n$. This proves the linear
expected code bound and hence (1). Taking independent uniform
laws proves (2). No distributional assumptions within either
permutation were used.

## An exact reduction to products in the mother

Fix $Y,Z$ in the universal chart above. Write $\mathcal B$ for
its set of passing involutions, retaining its prescribed cycle
lengths for $BZ$. For a proposed product $M$ put
$$
 U=ZMZ^{-1},\qquad V=YMY,\qquad K_M=\langle M,U,V\rangle .
$$
The following test uses one simultaneous transport on the named
$K_M$-orbits. Find an involution $B$ with
$$
      B M B=M^{-1},\quad B U B=M^{-1} V,\quad B V B=M^{-1} U.  \tag{5}
$$
Require $B\in\mathcal B$, and check the prescribed lengths
and return presentation for $(MB)Z$. Write $\mathcal T$ for the
set of $M$ for which this is possible, counting each only once.

Then
$$
  \mathcal T=\mathcal B\mathcal B,\qquad
  \sqrt{|\mathcal T|}\le|\mathcal B|\le 2^{cn/2}\sqrt{|\mathcal T|}.
                                                                    \tag{6}
$$
In particular, the natural logarithms for nonempty families
satisfy $\log_e|\mathcal B|=\tfrac12\log_e|\mathcal T|+O(n)$.
Maximizing the product count over the same coefficients tests both
growth questions for $S_N$ by the two inequalities of the
[universal chart](an-involution-and-short-cycles-in-the-universal-twisted-square.md).
No division by $n!$ occurs.

Indeed write $C=MB$ and suppose $B$ solves $BYB=ZBZ^{-1}$.
Then $C$ is involutive exactly when $BMB=M^{-1}$. Its matching
equation in conjugation form is
$$
    M (ZBZ^{-1}) M^{-1}= U (ZBZ^{-1}).
$$
Equivalently $U=M B V B$, giving the third equation in
(5). Conjugating by $B$ gives the second one. This proves
the exact test in both directions, and (2) proves (6).
For example we can reject $M$ unless $M$, $M^{-1}V$ and
$M^{-1}U$ all have the same cycle type.

The right sides of (5) generate $K_M$ again. The assignment
on its generators squares to the identity if it is well defined.
One can test (5) by propagation along generator arrows from a
single chosen image in each orbit, checking consistency, bijection
and involutivity. In particular the number of candidate involutions
at this stage is at most
$$
                 2^{O(n)} k^{k/2}, \qquad k=\#(\Omega/K_M).
$$
Indeed the orbit permutation is an involution. Mark its lesser
ends and fixed points, then give the destination of each lesser
end. After this, one point per orbit costs at most the product of
the sizes, at most $2^n$. This last bound is worst case, while
(1) applies without a bound on $k$.

## Consequences for a proposed family

One cannot obtain more than exponential stock from involutions
having only exponentially many relative products, even if those
products have large centralizers. More quantitatively, if the
support of the product distribution for two uniform independent
choices has size at most $K|\mathcal B|$, then
$|\mathcal B|\le 2^{cn} K$. Also, outside a set of pairs of
probability at most $\eta$, each product admits at most
$2^{cn/\eta}$ ordered factorizations within the family. Indeed
the conditional law is uniform on each fibre and one applies
Markov's inequality to its logarithmic size.

An upper bound on $\mathcal T$ still needs control of which
products occur. The entropy argument itself uses no return
hypothesis and does not bound the number of different products.

[Checks of alternating replay, posterior calculations and the three simultaneous conjugations](verify_relative_permutation_entropy.py).
