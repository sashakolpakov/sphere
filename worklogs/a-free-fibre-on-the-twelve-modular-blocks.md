# A free fibre and one unknown permutation on twelve modular blocks

Use the generators and numbered blocks of
[twelve-block extensions](twelve-block-extensions-of-the-modular-mother.md).
Composition is rightmost first. We give coordinates for **all**
lifts of the block action, allowing the coefficient action to
vary. All tests below are on words and permutation actions.

## Two steps through the block image

In the order shown use four triples, with their coordinates in
$\mathbb F_3$ starting at zero,
$$
     U=(2,6,10),\qquad V=(0,7,11),\qquad
     W=(1,8,9),\qquad D=(3,4,5).
$$
The block generators act by translations on the coordinates
followed by permutations of triples. Their source shifts are
$$
\begin{array}{c|c|rrrr}
   & & U&V&W&D\\\hline
 z&(U\,V\,W)&0&0&0&1\\
 b&(U\,W)(V\,D)&-1&0&1&0\\
 y&(U\,V)(W\,D)&0&0&-1&1 .
\end{array}
$$
In particular the image on these four names is $A_4$ for
either generating pair. Let $\chi:A_4\to\mathbb F_3$ kill the
normal four-group and take $(U\,V\,W)$ to one. Then the
twelve-block group is
$$
      T=\{(s,\theta):\theta\in A_4,\ s\in\mathbb F_3^4,\
                         \textstyle\sum s_i=\chi(\theta)\}.
$$
Indeed the table gives inclusion. The translation $(yz)^3$
has vector $(0,1,1,1)$ and its conjugates span the entire
zero-sum space by taking differences. The section
$\theta\mapsto(\chi(\theta)\mathbf1,\theta)$ splits the
extension, so $T\cong \mathbb F_3^3\rtimes A_4$ on the
zero-sum module.

There is a parallel description of the signed image for the
symmetric coefficients of the linked theorem. Let
$\lambda=(1,1,1,0)$ in the same order of triples. Write $e_i$
for the sum modulo two of the three source signs on triple $i$,
encoding minus by one. Exactly the signs satisfying
$$
          e_i=\lambda_i+\lambda_{\theta i}+a
                   \quad\text{for a common }a\in\mathbb F_2
$$
occur over each $(s,\theta)\in T$. The condition is closed under
composition and holds on the generators by the signs in the
linked theorem. Over the identity, $(yz)^9$ is negative on all
sites except 2 and 10. Conjugate by translations to move these
two omitted sites around their triple. Adding two such sign
patterns realizes a pair of minus signs within that triple.
Permuting triples gives the eight-dimensional space of signs
even on each triple. The original pattern is odd on each
triple, giving the ninth dimension. This proves equality for
both generator pairs. After changing the signs on all three
sites of triple $i$ by $\lambda_i$, the condition is simply
that the four triple sums agree. In that convention the signed
image also splits over $T$.

## The stabilizers of a triple and of a block

The stabilizer of $U$ in $M=C_2*C_3$ has presentation
$$
            \langle a,c\mid c^3=1\rangle,\qquad
            a=zb,\quad c=z^{-1}bzbz .
$$
To see this, pin the $z$ steps from $U$ to $V$ and from $V$
to $W$, and the $b$ step from $V$ to $D$. The closing $z$
step is then bare. The other pair of $b$ arrows reads $a$ from
$U$ to $W$, and the $z$ loop at $D$ reads $c$. The two
relations of the modular mother give just the inverse arrows
and $c^3=1$.

Use instead $x=ca=(yz)^{-1}$. Here $y=bzbz^{-1}b$ and the
word being filled is a cyclic shift of $yz$. On the four
triples $yz$ fixes $U$ and cycles $(V\,D\,W)$. Its two first
returns, accessed from $U$, are $x^{-1}$ and
$$
                    s=z^{-1}(yz)^3z=ca^3ca^{-2}.
$$
On the three sites of $U$, $a$ has shift $-1$ and $c$ has
shift one. The stabilizer of site 2 is thus the kernel of
the map $x\mapsto0,c\mapsto1$ from this free product to
$\mathbb Z/3$. It is free on
$$
                     x_i=c^i x c^{-i},\qquad i\bmod3,
$$
by contracting the triangle of $c$ arrows using $c^3=1$.
Set
$$
               r_i=(x_i x_{i-1})x_{i+1}(x_i x_{i-1})^{-1}.
$$
Substituting $a=c^{-1}x$ gives $s=r_0c$. In particular the
second return advances the coordinate by one, and
$s^3=r_0r_1r_2$.

**Fibre test.** Up to simultaneous relabelling take any three
permutations $X_i$ of $n$ letters generating a transitive
group. They give a lift of the twelve blocks. The group to
test is the stabilizer of a name in the free group on the $x_i$
modulo the normal closure inside it of all first returns of
$$
                        x_0,\quad x_1,\quad x_2,\quad r_0r_1r_2 .
                                                        \tag{1}
$$
Indeed the first three words come from the three lifts of the
fixed triple and the last from the other nine sites. Inversion
of a return and changes of access path leave the normal closure
unchanged. Conversely every transitive lift over these blocks
is obtained by this restriction to the block stabilizer and
induction back to the modular group. Both torsion generators
act freely already on the blocks.

Forgetting the projection to the twelve blocks costs at most
twelve, since the image of one name specifies an equivariant map
from a transitive action. Thus if $L_n$ counts the passing triples
up to simultaneous relabelling and $E_n,U_r$ are as in the linked
results, then
$$
                        E_n\le L_n\le12 U_{2n}.
$$
The first inequality uses the distinct normal cores of the
prescribed extensions.

In fact that family already occurs with $X_0=1$.
In the notation $F,C,A=F^{-1}C$ of the linked proof,
the three transports of $x$ on $U$ are $1,Z^{-1},Y$.
For $g=(A,C,F^{-1})$ the transports of $c$ are
$g_{j+1}^{-1}g_j$ from coordinate $j$ to $j+1$.
Hence on the fibre of site 2, after conjugation by $A$,
$$
                     (X_0,X_1,X_2)=(1,C,F^{-1}).
$$
The last word then acts as $F^{-1}C F C F^{-1}C^{-1}$,
a cyclic shift of $YZ^{-1}$. For labelled lifts one must
also kill the returns of $x_0$ before erasing its arrows.

## A rank test for the three conjugates

Write $R_i$ for the action of $r_i$, $R=R_0R_1R_2$ and
$o$ for the number of joint $R_i$ orbits. Put
$$
               2g=2n+2o-\sum_{i=0}^2 c(R_i)-c(R)
$$
with $c$ denoting cycle count. This is a nonnegative even number.
For a direct proof, use the involution matching two ends of
each of $3n$ edges. On one side rotate the edges by their
individual $R_i$ cycles, on the other by the order of
applications $2,1,0$ at each name. The faces correspond to
the $R$ cycles. The rotation inequality gives the assertion.

**Necessary condition.** A pass even at binary rank requires
$2g\le o-1$. There are $3n-(n-1)=2n+1$ independent arrow
variables after fixing a tree. The list (1) has
$\sum_i c(R_i)+c(R)$ rows, since each $r_i$ is conjugate
to $x_{i+1}$. Replace the pure returns by those of the
$r_i$ via these conjugacies. In each joint orbit, summing
the $R$ returns reads each $R_i$ arrow exactly once, just
as summing the separate returns does. This gives $o$
independent binary row dependencies, since each uses a
different nonempty set of $R$ rows. Substitution of the
actual paths into the free arrows leaves these dependencies
valid, proving the inequality.

## One unknown over fixed $R_i$

Assume the $R_i$ are transitive together. They must satisfy
$g=0$ for a pass. In that case all the labelled $R_i$ arrows
become bare in a unique gauge fixing one name. Indeed replace
each cycle by a star using the pure cycle return. In the
plane rotation just described the remaining returns are the
face equations. Gauge a spanning tree to one, then remove the
remaining edges from the leaves of the dual tree. This
argument works after substituting the labelled paths, over
an arbitrary group. In particular there is no residual freedom
of gauge fixing one name.

The numerical problem over these $R_i$ has the following
single variable $P$. Start with $P_0=P$ and run
$$
 \begin{aligned}
    X_{i+1}&=P_i^{-1}R_iP_i,\\
    P_{i+1}&=X_{i+1}P_iX_{i+1}^{-1}
 \end{aligned}
                    \qquad (i=0,1,2),
$$
where $X_3=X_0$. Require just
$$
                              P=X_0X_2X_1 .                      \tag{2}
$$
Every solution recovers a different triple. To verify both
directions note that $P_i=X_i X_{i-1}X_{i+1}$ in the original
variables, so $R_i=P_i X_{i+1} P_i^{-1}$ and the two recursions
hold. Conversely (2) puts the initial product in the required
order, and conjugating gives the other two cyclic shifts.
Transitivity follows from that of the $R_i$.

These are group identities. Thus for any numerical solution
the **exact remaining group** is computed by placing a variable
on each of the $n$ arrows of $P$, keeping the $R_i$ bare and
imposing the $n$ label equalities of (2) after the recursion.
The old labelled triple recovers the lifted product $P$ and
the recursions recover all old labels. For counting solutions
at one fixed named tuple $R_i$ there is at most a factor $n$
from simultaneous relabelling, since a centralizer of a
transitive action acts freely.

[Checks of the two block systems, free identities, fibre coordinates and lifted label recursion](verify_modular_free_fibre.py)
