# Non-involutive prefixes in the cubic mother

Use the [full-square construction, equations (1) and (5)](the-cubic-mother-at-six-tetrahedra-per-sheet.md#one-full-square-and-two-independent-prefixes)
of [commit 357c710](https://github.com/sashakolpakov/sphere/commit/357c710).
Permutations compose rightmost first. A word follows the cycle order
of the permutation which indexes it. Write $c$ for the cycle count
including fixed points. On $k\ge1$ letters take $U=(1\,2\,\dots\,k)$
and write $a\le U$ for
$$
                       c(a)+c(a^{-1}U)=k+1.
$$

Choose a pair of permutations $\theta,F$ with
$$
                   \theta\le U,\qquad
                   \eta=F\theta F^{-1}\le U.                     \tag{1}
$$
Use one generator $w_O$ per cycle $O$ of $\theta$. Write $[i]$ for
the cycle containing $i$. The group is
$$
       G(\theta,F)=
       \left\langle w_O\ \middle|\
       \prod_{i\in K}^{\text{cycle order}}w_{[i]}=1
                  \quad(K\text{ a cycle of }F)\right\rangle.     \tag{2}
$$
Let $B_k$ count **named** pairs in (1) with trivial group (2).
There is no restriction on $c(F)$. Then
$$
                              B_k\le144 S_{24k}.                  \tag{3}
$$
The construction uses three perfect matchings and one other return
permutation. One prefix has order $k$ and the other has the order
of $\theta$. For instance, for $k\ge4$ both are non-involutions
when $\theta=(1\,\dots\,k-1)$ and $F=(2\,\dots\,k)$. In that
example (1) holds, the singleton row kills the first generator and
the other row kills the second.

## Two layers, two banks in each

Use $m=4k$ names arranged in two layers. In each layer the names
are the $2k$ sites $X_i,Y_i$ for $1\le i\le k$. A permutation with
a bank subscript acts just on that bank. On the $2k$ sites put
$$
 \begin{gathered}
 b=U_X,\qquad a=(\theta^{-1})_Y,\qquad
 J(X_i)=Y_i,\quad J(Y_i)=X_{F\theta i},\\
 f=Ja,\qquad g_0=J^{-1}a^{-1}=a f^{-1}a^{-1},\qquad
 t=(X_1\,g_0^{-1}X_1),\qquad g=g_0t .
 \end{gathered}                                                   \tag{4}
$$
Here $g_0^{-1}X_1=Y_{\theta^{-1}1}$, so $t$ joins the two banks.
It splits $X_1$ off its old $g_0$ cycle as a singleton.

Write $L(h)$ for the matching from layer zero to layer one by $h$
and back by $h^{-1}$. Define
$$
 \begin{aligned}
 P&=L(1), & M&=L(b), & N&=L(a),\qquad D=f\oplus g,\\
 R&=MP, & T&=NP, & Z&=ND^{-1}R .
 \end{aligned}                                                   \tag{5}
$$
Thus $R=b^{-1}\oplus b$ and $T=a^{-1}\oplus a$. The four
permutations $P,RP,TP,RZ^{-1}TP$ are exactly $P,M,N,D$.

## The full cycle and both prefix tests

The permutation $Z$ exchanges layers. Its square on layer zero is
$$
        a^{-1}g^{-1}b a f^{-1}b^{-1}
        =(a^{-1}t a)\,(JbJ^{-1})b^{-1}.
$$
The last two factors give the separate cycles $U_Y,U_X^{-1}$.
The first factor joins them. Thus $Z$ is full.

Now $ZR^{-1}=ND^{-1}$ and $ZT^{-1}=ND^{-1}MN$, the latter
conjugate to $D^{-1}M$. Each cycle count is obtained by taking
the square on one layer. This gives
$$
 \begin{aligned}
   c(ZR^{-1})&=c(f a^{-1}g a)=c(a^{-1}t a)=2k-1,\\
   c(ZT^{-1})&=c(f b^{-1}g b).
 \end{aligned}
$$
Since $c(R)=2k+2$, the first prefix test always holds. For the
second, before inserting the transposition,
$$
 f b^{-1}g_0 b
     =(J a J^{-1})(J b^{-1}J^{-1})a^{-1} b
     =(\eta^{-1} U)_X\,(U^{-1}\theta)_Y.
$$
Right multiplication by $b^{-1}t b$ merges one cycle from each bank.
It follows that
$$
 c(T)+c(ZT^{-1})=2k-1+
       \big(c(\eta)+c(\eta^{-1}U)\big)+
       \big(c(\theta)+c(\theta^{-1}U)\big).
$$
Both parentheses are at most $k+1$ by transposition length.
Consequently $T\le Z$ is equivalent to both conditions in (1).

In fact $Z$ and $R$ can be fixed before choosing the input. Rename
layer one by $J$ and keep layer zero unchanged. In these coordinates
$$
 \begin{aligned}
 Z(0,i)&=(1,b^{-1}i),&
 Z(1,i)&=(0,(X_1\,Y_1) U_Y i),\\
 R&=U_X^{-1}\oplus U_Y,&
 T&=\theta_Y\oplus(\eta^{-1})_X,\qquad P=L(J).
 \end{aligned}
$$
For the second formula for $Z$ use $a^{-1}t a=(X_1\,Y_1)$.
Thus fixing $\theta,\eta$ fixes $R,T,Z$ and only $P$ varies.

## The exact positive quotient

The four return families are positive cycle words on the same $4k$
letters. The matching $P$ makes the two layer letters at each site
inverse. The matching $M$ then identifies the layer-zero letters
along $b$, and $N$ identifies them along $a$. Thus all $X_i$ in layer
zero carry one letter $z$ and each $Y_i$ carries $w_{[i]}$.

Since $f(X_i)=Y_i$ and $f(Y_i)=X_{Fi}$, its words are the rows of
(2) with $z$ before each occurrence. Before the change $g_0\mapsto g$,
the words of $g_0$ are their inverses up to cyclic shift. Indeed
$g_0=a f^{-1}a^{-1}$, the labels are constant on $a$-cycles and
layer one carries their inverses. The transposition replaces one
of these inverse words by a singleton $z^{-1}$ and the word with
that occurrence removed. After setting $z=1$ the shortened word
again follows from the corresponding $f$ word. This is a reversible
elimination and proves that the group is precisely (2).

## Recovering the names

The cubic mother construction costs $6m=24k$ tetrahedra and has at
most 144 readings as a cover of the named base. Each reading gives
$(R,T,P,Z)$ up to simultaneous conjugacy, using the fixed spanning
tree convention of the full-square calculation. In particular it
also gives $D,M,N$.

The two layers are the cycles of $Z^2$. Exactly one layer has
a fixed point of $D$, since $f$ exchanges the banks and $g$ fixes
$X_1$. This determines layer one. Use $P$ to identify it with layer
zero. The maps from layer zero to layer one in $M,N$ give $b,a$,
and $D$ gives $f,g$. Now $J=f a^{-1}$ and $t=g_0^{-1}g$ are known.
For $k\ge2$ the support of $b$ is exactly the $X$ bank. Its unique
intersection with the support of $t$ is $X_1$. Iterating $b$
names that entire bank, and $J$ names the $Y$ bank. The restriction
of $a^{-1}$ to $Y$ recovers $\theta$ and the restriction of $f^2$
to $X$ recovers $F$. At $k=1$ there is only one input pair.
This gives (3) without the $m$ possible rotations of an arbitrary
full-square input.

## Comparison with the positive Nielsen count

The [positive commutator calculation](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
uses $30k$ tetrahedra and at most 48 simultaneous-conjugacy classes
per output. Its balanced inputs have $c(F)=c(\theta)=q$, trivial
group (2), and
$$
       c(\eta\theta^{-1})=k+2o-2q,\qquad
       o=\#\text{orbits of }\langle F,\theta\rangle .            \tag{6}
$$
Every one of these classes has a naming satisfying (1). Indeed
$\langle\eta,\theta\rangle$ is a subgroup of $\langle F,\theta\rangle$,
so its orbit count $o'$ is at least $o$.
For the reverse inequality choose one free letter per
$\langle\eta,\theta\rangle$-orbit and write $v_i$ for the letter
at $i$. The assignment
$$
                w_{[i]}=v_i^{-1}v_{Fi}
$$
is well-defined since $F$ carries $\theta$-cycles to
$\eta$-cycles. It telescopes around every $F$-cycle. Triviality
of (2) therefore forces $F$ to preserve all these orbits, giving
$o'=o$. This uses no balance assumption.

Now (6) attains equality in the sum of the cycle inequalities for
$\eta,\theta$ on their joint orbits. Each orbit is plane, so on
each orbit there is a
[common full cycle above both](three-positive-cycle-systems-from-complementary-packet-transports.md#exact-factorization-over-the-common-orbits).
Concatenate the resulting circular lists and name their sites in
order. Each concatenation merges two cycles in the full cycle and
one pair in each complementary permutation, hence preserves the
prefix equalities. This yields (1) with the numerical $U$.

Conversely two prefixes of a common full cycle attain the plane
equality on every joint orbit. To check this directly start with
$\theta,U$ and split $U$ down to $\eta$ by transpositions along a
shortest path to the identity through $\eta$. At a split the joint
orbit count stays fixed or increases by one. If it stays fixed,
the cycle score cannot increase by two since it already attains
the upper bound. If it increases, the reverse transposition joins
two distinct new orbits and hence joins cycles in both the changed
permutation and its ratio with $\theta$. In either case equality
persists. Applying $o'=o$ gives (6) for a passing pair.

Thus in the balanced sector (3) uses $24k$ instead of $30k$
tetrahedra, a saving of one fifth. The inverse bound changes from
48 classes to 144 named pairs. The direct construction also allows
unbalanced positive presentations. It does not give an unbounded
normalized logarithm for the number of passing pairs.

[Prefix equalities, signed substitutions and inverse checks](verify_noninvolutive_cubic_prefixes.py)
