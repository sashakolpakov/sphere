# A square with prescribed arrows on one occurrence in the flag mother

Let $\Gamma=A_4*_{C_3}S_3$. In the index-24 free subgroup we
use the [cyclic three-block action](a-twisted-square-in-the-three-block-mother-action.md#cyclic-generator-of-order-three).
The [two-shore reduction](positive_shores.md) leaves two short
permutations and some deleted arrows. Here the entire choice at
a fixed coefficient table is **one bijection**, with no additional
matching at the deletions. Products act rightmost first.

## Fixed data and the count

On $I$ of size $q$ fix $A,C$ with cycles of length two or three,
a subset $J$ of size $f$, and an injection $d:J\to I$. Require
the $d_j$ to be in distinct transpositions of $A$, and write
$b_j=A d_j$. The following fixed permutations on $n=2q+f$ names
are part of the test on the data.

* Use names $\ell_i,e_i$ for $i\in I$ and $w_j$ for $j\in J$.
  On the $\ell$ names let $Z$ act by $C$. On the $e$ names
  take $A$, inserting $w_j$ between $e_{b_j}$ and $e_{d_j}$.
* Pair $e_i$ with $\ell_i$ if $i\notin J$ and $e_j$ with $w_j$
  if $j\in J$. Call the involution $Y$. Its fixed sites are
  exactly the $\ell_j$ for $j\in J$.

Require $\langle Y,Z\rangle$ transitive and
$c(Y)+c(Z)+c(YZ)=n+2$, with $c$ counting cycles. Neither
condition involves the unknown.

Vary $v\in S_I$. Set $t i=v i$ off $J$ and $t j=d_j$ on $J$.
Test
$$
                 \boxed{\quad t v C=A v .\quad}                 \tag{1}
$$
This forces $t$ bijective and $v(J)=d(J)$. Use one letter per
name of $I$ and impose
$$
 \boxed{\qquad x_{C^{-1} i}
       =\begin{cases}x_i x_{v i}&v i\notin J,\\
                      x_i&v i\in J.\end{cases}\qquad}           \tag{2}
$$
Count only trivial presentations. Equivalently, over every group,
lift the arrows of $v$ by right multiplication by $x_i$, use the
same labels on $t$ off $J$ and identity labels on its prescribed
arrows. Only the bare lift may solve (1). Indeed starting at
$C^{-1}i$ gives exactly (2).

Write $V_{q,f}$ for the maximum over fixed admissible data. For
$n\ge3$ and an absolute $K$,
$$
 V_{q,f}\le48n S_{6n},\qquad
 S_N\le K^N\max_{0\le f<60N} V_{216N,f}.                        \tag{3}
$$
In the second inequality both $A,C$ may have the single specified
cycle type $2^{72N}3^{24N}$. Even the bijection $v$ on $J$ is
redundant. The number being maximized counts distinct bijections
$I\setminus J\to I\setminus d(J)$ that extend successfully.

## The index-$72n$ subgroup

Pair $\ell_i$ with $e_{v i}$ and fix the $w_j$, giving the matching
$B$. Put $D=BZ$. Then $D^2=YDZ$ is equivalent to
$DB=YD$ because $B^2=1$. To check this intertwining, compare
$$
    D\ell_i=e_{v C i},\qquad
    D e_{v i}=
       \begin{cases}
           w_j&v i=b_j,\\
           \ell_{v^{-1}A v i}&v i\notin\{b_j:j\in J\}.
       \end{cases}
$$
Equation (1) makes the second entry the $Y$-partner of the first.
Conversely matching the partners forces (1), including at every
$w_j$. Since $D$ is bijective the remaining fixed sites then
correspond automatically.

With opposite inverse letters at $\ell_i,e_{v i}$ and identity
at $w_j$, the [one-row-per-pair calculation](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
gives $a_s a_{Z B s}=a_{Z s}$. At $s=\ell_i$ this says
$x_i=x_{C i} x_{v C i}$ unless $v C i\in J$, when the last
factor drops. Reindex by $C i$ to get (2). Hence (2) is the
first-return quotient of the point stabilizer in the flag mother.

Choose one common clock for $Y,Z$ by the
[transposition merge argument](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
The resulting degree-$3n$ action of the free subgroup, induced to
$\Gamma$, has index $72n$. It recovers $D$, hence $v$ on the
fixed names. The two fixed generators have simultaneous centralizer
of size $n$ for $n\ge3$. At most 48 colour and shore readings
of an unmarked output give the first bound.

## Recovering the input at exponential cost

Start with the [two-shore table](positive_shores.md#a-counting-criterion)
on $L_i,R_i,w_j$ with permutations $p,\bar r$ and deletions at $J$.
Use
$$
            e_i=D L_i=R_{p i},\qquad
            \ell_i=L_{\bar r i} \quad(i\notin J).
$$
The remaining $L$ sites are precisely the fixed sites of $Y$.
Number them arbitrarily by the remaining $\ell_j$. The $D R_i$
are the $Y$-partners in the table above, including $D R_j=w_j$.
Before inserting the $w_j$ the permutation on $e$ is
$A=p^{-1}\bar r p$ and the two neighbours of $w_j$ have indices
$b_j=p^{-1}j$ and $d_j=p^{-1}\bar r j$. On the $\ell$ names
$C$ is a conjugate of $p$. Reading $B$ gives $v$. In particular
no registration of the fixed sites of $Y$ needs to be guessed
in the word test. The inverse reads the $B$ pairs and takes
the two orders of $Z$, bypassing the $w_j$ and flagging the
deleted arrows.

There are only exponentially many fixed tables needed up to
renaming. Indeed the transitive pair $Y,Z$ can be put below a
single numerical clock, costing at most $16^n$ choices. Mark the
three sorts of sites and the fixed points of $B$. The $Y$ pairs
are indexed by their $e$ ends. Each $w_j$ and its index are
specified by $Y$, and $Z$ gives $b_j,d_j$. Use increasing order
to assign the unused $\ell$ names to the fixed points of $Y$.
The initial numbering of those fixed points was arbitrary.
This gives the second inequality of (3) by the two-shore bound.

## The missing arrows are forced

Each $C$ cycle meets $I\setminus J$, since otherwise its $\ell$
sites would be a separate $\langle Y,Z\rangle$ orbit. From $v$
off $J$ obtain $t$ and hence
$$
                     p=v C v^{-1}=t^{-1} A.
$$
One known value of $v$ on each $C$ cycle now supplies the entire
cycle by $v C=pv$. The same fact shows that two chosen numberings
of the unused $\ell$ sites giving the same $C$ must coincide.

On a pass each $p$ cycle also meets $I\setminus J$. Otherwise
its preimage by $v$ is a $C$ cycle whose rows in (2) sum to zero
in the exponent matrix. This contradicts invertibility. Thus
the sets of deleted arrows meet neither a whole $C$ cycle in
the fixed data nor a whole $p$ cycle in the conjugate.

[Checks of the maps and the group words](verify_prescribed_arrows.py).
