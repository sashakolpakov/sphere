# Three coefficients for a positive extension in the mother

Use rightmost-first permutations and traversal-order words. Take
permutations $A,B,\beta$ on $m$ names. Require a transitive joint
action and
$$
           c(A)+c(\beta)+c(BA^{-1})+c(B\beta)=2m+2,              \tag{1}
$$
with $c$ counting cycles. In particular one can take $B$ full and
independently take $A,\beta^{-1}$ to be prefixes of $B$ in
transposition length. Choose an extension $P$ satisfying
$$
       P^2 B^{-1} P^2\beta=A P^3,\qquad \alpha=B^{-1}P^2\beta.    \tag{2}
$$
Use one letter $x_i$ per name and the equations
$$
    x_i x_{Pi} x_{P^2i}
        =x_{\beta i}x_{P\beta i}x_{\alpha i}x_{P\alpha i}.       \tag{3}
$$
Up to simultaneous renaming the number of quadruples
$(A,B,\beta,P)$ passing (1), (2) and triviality of (3) is at most
$48 S_{240m}$. With $B$ a prescribed full order the count on the
named set is at most $48m S_{240m}$.

## The two permutations on occurrences

Take $2m$ letters $x_i,y_i$ and these $2m$ positive cyclic words,
using $r,s$ to distinguish the two kinds:
$$
 r_i=(x_i\, x_{Pi}\, y_i),\qquad
 s_i=(x_i\, x_{Pi}\, x_{P^2i}\, y_{\alpha i}\,y_{\beta i}).
$$
Eliminating the $y$ letters gives exactly (3). On the $8m$
occurrences let $t$ follow each word forward. Number positions
within a word starting at 1. Let $v$ cycle the occurrences of
each letter in the following orders, including all repeated
occurrences:
$$
       x:\ (s1,r1,s2,r2,s3),\qquad y:\ (r3,s4,s5).
$$
Thus $c(t)=c(v)=2m$. We check the plane test of the
[positive commutator transfer](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
by its [two copies of each letter](recovering-positive-letter-mates-from-marked-return-edges.md).
An occurrence gives an edge from the outgoing copy of its
letter to the incoming copy of the next letter. Use the orders
of $v$ on outgoing copies and their reverses on incoming copies.
The number of face circuits is $c(t^{-1}vtv^{-1})$.

Use the following names for the four types of vertices of this
graph. Subscripts on the right refer to the actual letters.
$$
     X_i^-=x_i^-,\quad Y_i^+=y_i^+,\quad
     X_i^+=x_{P^{-1}i}^+,\quad Y_i^-=y_{P^{-2}i}^- .
$$
The three edges from $X_i^+$ to $X_i^-$ have consecutive
outgoing types $(s1,r1,s2)$ and corresponding incoming types
$(s2,r2,s3)$ in reverse cyclic order. Delete two of these
edges to remove two digon circuits and contract the third.
The four remaining ends occur in order $(r2,s3,r1,s1)$.
Here is the complete list of other edges.

| Initial type | Final type | Word positions |
| --- | --- | --- |
| $X_i^+$ | $Y_i^-$ | $r2,r3$ |
| $X_i^+$ | $Y_{A i}^-$ | $s3,s4$ |
| $Y_i^+$ | $X_i^-$ | $r3,r1$ |
| $Y_i^+$ | $X_{\beta^{-1}i}^-$ | $s5,s1$ |
| $Y_i^+$ | $Y_{B i}^-$ | $s4,s5$ |

Indeed the $s3,s4$ transport is $P^2\alpha P^{-3}=A$ and the
$s4,s5$ transport is $P^2\beta\alpha^{-1}=B$. Conversely these
two equalities are exactly (2). Contract the first and third
edges in the table at every name. Orient the $\beta$ edges
oppositely to the fourth row. The resulting three permutations
on $m$ names have local rotation
$$
              (B^-,A^-,A^+,B^+,\beta^-,\beta^+).
$$
The graph is connected precisely by transitivity in (1), hence
the original pair $t,v$ is transitive as well. Following an edge
and taking the next end gives single-type circuits on $A^+$
and $\beta^+$, two-type circuits on $(A^-,B^+)$, and two-type
circuits on $(B^-,\beta^-)$. The return permutations have
the four cycle counts in (1). Contracting the tree edges did
not change the number of circuits. Restoring the digons gives
$$
          c(t^{-1}vtv^{-1})=2m+2+2m=8m+2-2c(t),
$$
as required.

The cited transfer thus has size $30(8m)$. It recovers $t,v$ up
to simultaneous renaming. The lengths distinguish $r,s$ among
the $t$ cycles and $x,y$ among the $v$ cycles. Each cyclic word
has a unique first $x$ after its run of $y$ letters. The $r$
words identify $x_i$ with $y_i$ and recover $P$. The $s$ words
recover $\alpha,\beta$, so the table recovers $A,B$. When $B$
is prescribed full, there are at most $m$ ways to restore its
numbering. This proves both counts.

## Conjugates and squares

The numerical equation has the equivalent forms
$$
 \begin{aligned}
 P&=(P^{-1}AP)(P^2\beta^{-1}P^{-2})B,\\
 (PB)^2&=(P^3\beta P^{-3})A^{-1}P^3 B .
 \end{aligned}                                                   \tag{4}
$$
Both follow by solving (2) for $B$ and cancelling. When $\beta=1$
one recovers $P^2=A P B$, with (3) reducing to
$x_{Bj}=x_jx_{Pj}$.

When $P^3=1$, take $R=PB$. The remaining numerical test is
$$
                R^2=W=\beta A^{-1} B,\qquad (RB^{-1})^3=1.
$$
Thus $R$ permutes the cycles of $W$ by an involution. Its fixed
cycles have odd length, and a transposition interlaces two cycles
of equal length with one shift. Also $\alpha=R^{-1}\beta$.
The special case $W=1$ forces $R$ itself to be an involution.
For full $B$ this occurs when $\beta=B^{-1}A$ and the two
prefixes are complementary.

There is a necessary binary test on these square roots. Form
the matrix of intersection sizes between cycles of $P$ and
cycles of $R$. Its columns must be independent modulo two.
Indeed in (3) additionally kill
$L_i=x_i x_{Pi}x_{P^2i}$. Then $x_i x_{Pi}=x_{P^2i}^{-1}$.
In the resulting binary equations put $u_i=x_{P^2i}$. The
remaining equations identify $u$ along $R$ cycles and require
its sums on $P$ cycles to vanish, including singleton cycles.
This is exactly the displayed matrix test. In particular when
$W=1$ and $P$ has no fixed points, the nullity is at least
$m/2-m/3=m/6$. For 4-cycles of $R$, the same dimension count
permits full column rank.

## An example with both coefficients active

Take a full $B=P$, set $A=P^3\beta P^{-3}$ and let $\beta$ be a product of disjoint
transpositions of consecutive sites in $B$ order, with at least
one fixed site between successive pairs around the cycle.
Equations (1) and (2) hold, with $\alpha=B\beta$.
Write $i+1=Bi$. At a fixed site $i$, (3) forces $x_{i+1}=1$.
For a pair $(i,i+1)$ we therefore have $x_i=x_{i+3}=1$.
The first row of the pair gives $x_{i+2}x_{i+3}=1$, and then
the second gives $x_{i+1}=x_{i+1}^2$. This kills every letter.

[Checks of the rotations, equations and square test](verify_three_coefficient_extension.py)
