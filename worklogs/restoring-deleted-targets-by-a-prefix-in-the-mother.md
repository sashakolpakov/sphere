# Restoring deleted targets by one prefix in the mother group

Use the [three-block action](a-twisted-square-in-the-three-block-mother-action.md)
of the free subgroup $F_3$ of $\Gamma=A_4*_{C_3}S_3$. Compose rightmost
first. Take **any** permutation $t$ on $n$ names satisfying
$$
                 t^2=YtZ,\qquad D=Y^{-1},\qquad W=ZD .
$$
Write $c$ for cycle count and $|p|=n-c(p)$. Let $P$ be a set of
$r$ rows. Use the modified group
$$
 G_P=\langle x_i\mid x_i x_{ti}=x_{Zi}\ (i\notin P),\qquad
                           x_i x_{ti}=1\ (i\in P)\rangle .
$$
Define $A=Zt$, $B=Z(P)$. Keep precisely the arrows of $A$
**starting** in $B$. Close every directed path to a cycle, including
isolated names, and keep the intact cycles. Call this permutation $J$.

Suppose the pair $Y,Z$ is transitive and satisfies
$c(Y)+c(Z)+c(W)=n+2$. The test
$$
                J\le W,\qquad |J|+|J^{-1}W|=|W|                 \tag{1}
$$
suffices to restore ordinary, unmasked return words, at three new
names per deleted target. It is also necessary for the particular
substitution below. Neither the order of $t$ nor the lengths of
consecutive runs of deletions are restricted.

Let $N_{n,r}$ count simultaneous classes of $(t,Y,Z,P)$ with these
hypotheses, (1) and $G_P=1$. For $s=n+3r\ge3$,
$$
                   N_{n,r}\ \le\ \binom{s}{n}\,144s\,S_{6s}.       \tag{2}
$$
Thus even when a positive fraction of the targets are deleted this
is a sufficient lower-bound test. At fixed coefficients and mask
there is a cost to that freedom. The prefix specifies
$$
                        t b=Z^{-1}J b\qquad(b\in B),              \tag{3}
$$
so all these images together have at most $4^n$ possibilities.
The remaining rows may still vary.

## The three new names

The two identities
$$
                    D=t A t^{-3},\qquad W=A^2 t^{-3}
$$
follow from the numerical square. For each $j\in P$ put $i=t^{-1}j$
and $H=Ai=Zj$. Insert three new names into the arrow of $A$ as
$$
                  i\ \to a\ \to b\ \to c\ \to H .
$$
Use separate names for each insertion. Extend $t$ by the disjoint
cycles $(a\ b\ c)$. Write $A',t'$ for the results and put
$$
           Z'=A'(t')^{-1},\qquad D'=t'A'(t')^{-3},\qquad
                      Y'=(D')^{-1}.
$$
Then $(t')^2=Y't'Z'$ automatically. On $Z'$ the old arrow from $j$
to $H$ now goes via $a$, with $b,c$ fixed. On $D'$ the old arrow
from $t^3i$ to $tH$ now goes via $b,a,c$ in order. Consequently
$$
              c(Z')=c(Z)+2r,\qquad c(D')=c(D).
$$
The two first returns give back the old coefficients. In particular
transitivity is preserved.

In the ordinary group the three new equations are
$$
             x_a x_b=x_H,\qquad x_b x_c=x_b,\qquad x_c x_a=x_c .
$$
They eliminate $x_c=x_a=1$ and $x_b=x_H$ uniquely in arbitrary
groups. The changed old equation at $j$ now has right side one.
These eliminations work simultaneously, even if $H$ itself is a
changed row. This proves the isomorphism with $G_P$.

## The cycle calculation

Let $u$ count $A$ cycles contained in $B$. Then $|J|=r-u$. We claim
that $W'=Z'D'=(A')^2(t')^{-3}$ has first return $J^{-1}W$ on the
old sites and has exactly $u$ other cycles.

Start at $t^3 i$ and follow steps of size two in the expanded
$A$ list from $i$, since $(t')^3$ fixes every new site. If $Ai\in B$,
the first old arrival is $Ai$ via the intermediate $b$. This is
$J^{-1}A^2i$. Otherwise the first step of the list takes us to
$Ai$ without insertion. The next old arrival at an even position
is the first target outside $B$ strictly after $Ai$, since each
arrow with target in $B$ takes four steps and the others take one.
This is again $J^{-1}A^2i$ by the closure rule, including when
$Ai$ is the only name outside $B$ on its cycle. A cycle on new
names alone must be a parity class of a cycle of $A'$ missed by
all old names. This happens exactly once on each wholly expanded
cycle. Indeed any unexpanded step puts old names in both parities
when the expanded length is even. This proves the claim.

In particular the deficit in the required cycle sum on $s$ names is
$$
 \begin{aligned}
 s+2-c(Y')-c(Z')-c(W')
   &=r+c(W)-c(J^{-1}W)-u\\
   &= |J|+|J^{-1}W|-|W|.
 \end{aligned}
$$
This proves (1). Formula (3) follows from $Jb=Ab$ on $B$.
Prefixes of $W$ are noncrossing choices on its cycles, giving
the stated bound by the product of the Catalan numbers.

## Counting and the disconnected case

For (2), extend $Y'$ by successive merges to a full cycle also
having $Z'$ as prefix, by the
[common prefix argument](factorial-registrations-with-fixed-pins-in-the-order-three-square.md#the-arbitrary-bijection).
Name the sites in this order. The ordinary three-block count bounds
the number of such named triples by $144s S_{6s}$. Mark the original
subset. Its first returns recover $Y,Z,t$. The old sources sent to
new names by $Z'$ recover $P$. This recovers the whole input class.

More generally let $k$ be the original number of coefficient orbits,
and $k'$ the new number. Use the deficit with $2k$ in place of $2$
and similarly with $2k'$ after insertion. Its change is exactly
$$
               |J|+|J^{-1}W|-|W|-2(k-k').                       \tag{4}
$$
One can compute $k'=o(Y,Z,J)$ without inserting any new names.
The two subdivided arrows identify the original component through
$H$ with that through $tH$, by their common new name $a$.
These are precisely the joins from $H$ to $JH=ZtH$ for $H\in B$.
Closing the paths adds no further joins.

The change (4) is nonnegative. In a shortest transposition word for
$J$, each transposition either splits or joins cycles when the
inverse prefix is applied to $W$. Twice the number of joins is
$|J|+|J^{-1}W|-|W|$. The transpositions connect exactly the
parts of the cycle partition of $J$, so $k-k'$ of them join
previously distinct enlarged coefficient components, necessarily
joining cycles. Thus if the original deficit is zero, $k'=1$ and
(4) vanishes, (2) applies also to those inputs, with the same proof.

## The factorial family

For $t^3=1$ and a transitive plane coefficient pair one has $W=A^2$.
On an even cycle of $A$ any retained $J$ arrow crosses the two parity
classes of $A^2$, which a prefix cannot do. On an odd cycle a single
selected source gives a transposition, or the identity on a singleton,
and works. Two consecutive selected sources force three consecutive
names of $A$ on one cycle of $J$ in their $A$ order. Their $A^2$
order is different. Two nonconsecutive selected sources with no
adjacent sources anywhere give crossing chords, since the chords
joining consecutive $A$ names are all of maximal length in the odd
$A^2$ polygon. Indeed on $2l+1$ names each has $l-1$ interior names
on one side and $l$ on the other, so disjoint chords of this length
must cross. Hence at most one selection per odd cycle works.

In the [factorial masked system](factorial-registrations-with-fixed-pins-in-the-order-three-square.md)
every selected source lies on a distinct four-cycle of $A$.
The $m$ transpositions of $J$ join different pairs of cycles of
$W$. The deficit is exactly $2m$. This calculation concerns the
specific restoration above. The test for arbitrary $t$ is (1).

[Checks of group substitutions, first returns, runs and deficits](verify_restored_targets.py).
