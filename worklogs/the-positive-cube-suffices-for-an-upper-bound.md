# A single positive cube equation suffices for the upper bound

Work in the mother $\langle a,b\mid a^3=b^3=1\rangle$. It suffices
to consider Schreier actions admitting three equal blocks on which
**both generators act by the same three-cycle**. In fact the
unknown reduces to one permutation of one block.

For fixed permutations $C,D$ on $n$ names with $\langle C,D\rangle$
transitive, let $b(C,D)$ count the permutations $W$ such that
$$
     W^2 C W=D,\qquad
     \left\langle z_1,\ldots,z_n \mid
       z_{C^{-1}i} z_{Wi} z_{W^2i}=1\ (1\le i\le n)
     \right\rangle\simeq C_3 .                                  \tag{1}
$$
Here and throughout the formulas on **one block**, permutations
act rightmost first. Put
$$
 \begin{aligned}
 B_n &= \max_{C,D} b(C,D),\\
 B_n^0 &= \max_{C,D\,:\,c(C)+c(D)+c(CD)=n+2} b(C,D).
 \end{aligned}
$$
Both maxima retain transitivity and $c$ counts cycles. For absolute
constants $A,L$ the unmarked sphere counts satisfy
$$
 \boxed{\quad B_n^0\ \le\ 48(8n)^2(1152n) S_{48n},
 \qquad S_N\ \le\ A^N
 \max_{\substack{1\le \ell\le LN\\ n\in\{51\ell-1,51\ell+2\}}} B_n .\quad}       \tag{2}
$$
The first inequality is the [positive cube comparison](a-positive-cube-equation-in-the-klein-mother.md)
at order three. We prove the second. The two tests now differ
only in the cycle sum, apart from the indicated degrees in the
upper estimate. In particular a uniform exponential bound on
$b(C,D)$ proves the unrestricted upper bound. Unbounded
$\log b(C,D)/n$ with the cycle equality proves the superexponential
lower bound. We do not assert the cycle equality in the second
inequality.

## Data retained through the reduction

Use the [cubic extension reduction](both-generators-cubic-in-fixed-twists.md).
On the whole site set we use its **right actions**, with $a,b$
acting by $J,R$, and $bab^{-1}$ by $K$. Thus $KR=RJ$.
The fixed data are $J,K$, plus marks from fixed finite alphabets.
One keeps $R$ as the unknown. The positive presentation has
letters indexed by $J$ cycles and relators read on $R$ cycles
in traversal order. The goal is to make every $R$ step advance
a colour modulo three, with each $J$ cycle meeting all three
colours. We can then rotate the $J$ cycles to advance this same
colour and recover $R$ from one block. The next two steps make
the colour assignment and preserve the entire positive group.

## Phase assignment before replacing the monochrome letters

We use the [cubic construction](both-generators-cubic-in-fixed-twists.md)
with all its notation, including the transversal and the insertion
table (3). There is a variant with the following three properties.

* $KR=RJ$, all three permutations have only triples and $W(R;J)=C_3$.
* There is a colour $\chi$ modulo three on the sites with
  $\chi(xR)=\chi(x)+1$. Each $J$ triple is either rainbow or
  monochrome.
* There are $4\ell$ distinguished $R$ rows. Each consists of three
  monochrome letters and includes a specified adjacent pair known
  from the insertion marks at fixed $J,K$. Every monochrome letter
  occurs exactly once among these rows.

The colour of an occurrence here is independent of the old phase
$c_x$ used in the group substitution.

### Joining two address lists

Let $D_1$ contain all triple addresses and the doublet addresses
of type $a=k$ in the notation of (3). Let $D_2$ contain the
doublet addresses of type $a=i$. Order both lists by the numerical
names. The first list is nonempty because there is a triple.

If $D_2$ is empty, use the original construction unchanged, with $b$
the cycle on $D_1$ in this order. If $D_2$ is nonempty, use $C$ distinct
from $A$ and the pure word $A A C$ at **every** triple. On each list
separately let $B'$ mean the own $B$ of the next address, except at
the last address. Write $X,Y$ for the own $B$ letters of the first
addresses of $D_1,D_2$ and use two fresh letters $U,V$ respectively
for $B'$ at the two last addresses. Here $X,Y$ have no subscripts
and are distinct from the old letters $X_i,Y_i$. Add the two words
$$
                           X Y V,\qquad Y U X .
$$
They bring $X,Y$ from one occurrence each to three and $U,V$ from
two each to three. In the previous group calculation the ordinary
triple rule $C=A^{-2}$ and both binary rules all give $B'=B$.
Hence the two lists give $U=X,\ V=Y$. The extra words give
$U=V=Y^{-1}X^{-1}$. Thus every $B$ equals one $g$ with $g^3=1$.
The same substitution in the $o$ words gives $W(R;J)=C_3$. Both
new rows connect through their letters to old rows. The old
transitivity argument and fixed-pair recovery still apply. All new
choices use only the previously specified finite marks. There are
$m=27\ell-1$ letters in the one-list case and $m=27\ell+2$ in the
two-list case.

### Colours and distinguished rows

Use the following colours on the old sites. Each six-digit string
lists the colours of $o,z,u,v,s,t$ at the indicated index.
Give an inserted site the colour of its predecessor plus one.
Colour the pure $A A C$ rows in order $2,0,1$ and both new rows
in order $0,1,2$.
$$
\begin{array}{c|ccc|c}
 T\text{ cycle}&i&j&k&\text{distinguished }R\text{ row}\\\hline
 (i,k),\ a=k&221022&-&000021&(u_k^+,s_i,u_k)\\
 (i,k),\ a=i&112011&-&000012&(s_i^+,u_k,s_i)\\
 (i,j,k)&010002&102021&221022&(u_i^+,s_k,u_i)
\end{array}
$$
Here $x^+$ denotes the inserted site immediately after $x$.
The directed step from last to first in each displayed row is
known from the insertion marks. In particular the last site of
the triple case is indexed by the marked triple representative.
The middle site need not be matched to this pair in the fixed data.

We check the colours. Along $o$ the old sites in traversal order
have colours $2,0$ for $a=k$, $1,0$ for $a=i$ and $0,1,2$
for the triple. In the binary cases the insertion follows the
address. Along $z$ the same binary rule applies and the triple in
reverse order starting at $i$ has colours $1,2,0$. For internal
words starting at $s,t$, the following pairs list the two full
colour sequences in that order.
$$
\begin{array}{c|ccc}
 &i&j&k\\\hline
 (i,k),\ a=k & (201,201)&-&(201,120)\\
 (i,k),\ a=i & (120,120)&-&(120,201)\\
 (i,j,k) & (012,201)&(201,120)&(201,201)
\end{array}
$$
These checks use only (3), the old pairs
$(s_x,u_{xT}),(t_x,v_{xT})$ and the displayed digits. Thus all
$R$ steps advance the colour by one.

For the old $J$ letters, $X_x$ has colours at $o_x,u_x$ and
$v_{xP^{-1}}$. Every $v$ has colour zero, so no assumption on
$P$ enters. The $Y_x$ colours are those at $z_x,s_x,t_x$.
On either binary the only monochrome old letters are $X_k,Y_i$.
On a triple they are $X_i,Y_k$. On a binary the fresh $A$ is
monochrome. On a triple with $C=A$ this common letter is monochrome,
and with $C$ separate only $C$ is monochrome since its two inserted
copies and its pure occurrence all have colour one.

Finally the own $B$ occurrence has colour one on $D_1$ and two on
$D_2$. The two $B'$ occurrences use the complementary two colours
in each case. At a cut in the two-list version, the two pure rows
complete exactly the missing colours of $X,Y,U,V$. All such letters
are rainbow. This proves the asserted partition of the $12\ell$
monochrome letters into the displayed rows.

Equivalently give each distinguished row coefficient $-2$ and all
others coefficient $1$. For a primitive cube root $\omega$,
the sum of coefficient times $\omega^{\chi(x)}$ at the three
occurrences of every letter vanishes. At a monochrome letter the
coefficients are $-2,1,1$, and at a rainbow letter the three
powers sum to zero.

[Checks of both list cases, colours, group substitutions and distinguished
rows](verify_cubic_phases.py).

## Seven rows replacing one

At a distinguished row $(x,y,z)$ we know the step $z\mapsto x$.
The pairing with $y$ must remain recoverable. Use $x,y,z$ also for
these three generators. Each has two other occurrences, called
external. All six lie on undistinguished rows. Remove this row and
replace its letters by nine, numbered $0$ through $8$ locally.
Use $0,1$ for the two external copies of $x$, $3,4$ for $y$ and
$6,7$ for $z$, in the order obtained by taking one and two $J$
steps from the removed site. Add the following seven rows with
columns coloured relative to $\chi(x)$.
$$
\begin{array}{c|ccc}
 &0&1&2\\\hline
 1&6&0&4\\
 2&3&7&0\\
 3&8&1&3\\
 4&5&8&1\\
 5&2&6&5\\
 6&4&2&8\\
 7&7&5&2
\end{array}                                                     \tag{3}
$$
Including external copies, every letter occurs once in each colour.
Compare rows sharing an ordered pair after cyclic rotation. The
successive comparisons and identifications are
$$
\begin{array}{c|c}
   3,4&3=5\\
   5,7&6=7\\
   1,2&4=3\\
   5,6&6=8\\
   2,3&0=1
\end{array}
$$
Putting $0=x,3=y,6=z$, the remaining words up to rotation and
repetition are $xyz$ and $2\,z\,y$ where $2$ is the extra letter.
The latter eliminates that letter. Conversely every old solution
extends uniquely by these assignments. The group is unchanged.
Each replacement adds six letters, giving
$$
         n=m+6(4\ell)=51\ell-1\quad\text{or}\quad 51\ell+2 .
$$

## Why the coefficients need no record of the matching

Partition the sites once by letter of the site ($J$ list) and
once by letter of the next site ($K$ list). In the old data
these partitions are known by $KR=RJ$. Crucially, **the two
lists may use different names for the same letter**.

Make one collection of new sites per known pair $(z,x)$ and
one per single $y$. If an entry of (3) is $u$ with next entry
$v$, then inspection of the 21 steps gives
$$
             u\in\{2,3,4,5\}\quad\Longleftrightarrow\quad
             v\in\{2,6,7,8\}.                                   \tag{4}
$$
Use the single collection when both sides hold and the pair
collection otherwise. Within each collection a row number and
column specify a site. The colour offset $\chi(x)$ is known
even on the single side, as $\chi(y)-1$. Assign its $J$ class
by $u$ and its $K$ class by $v$, locally within the collection.

At external sites the $J$ classes $0,1$ and $6,7$ belong to
the pair and $3,4$ to the single. For their predecessors use
$$
 \begin{array}{c|c|c}
   \text{predecessors}&\text{new }K\text{ classes in order}
           &\text{collection}\\\hline
    zK,\ zK^2&0,1&\text{pair}\\
    xK,\ xK^2&3,4&\text{pair}\\
    yK,\ yK^2&6,7&\text{single}
 \end{array}
$$
Indeed $(zK)R=xJ$ and likewise for the other five sites. Use
the two assignments independently and keep unaffected classes.
Everything uses just the old fixed data, colours, distinguished
roles and the inserted steps supplied by the insertion table.

Each class on either list meets every colour once. Rotate both
lists to advance colour by one, obtaining $J',K'$. The new row
permutation $R'$ carries $K'$ classes to $J'$ classes and advances
colour by one, hence $K'R'=R'J'$. Read the matching from the step
$0\to4$ of row 1. Its source belongs to the pair and its target
identifies the single. This restores all missing $(x,y,z)$ while
the external steps are unchanged.

## Reduction to one block

Number the two lists independently. Each colour $d$ gives a
bijection $L_d$ from the $K'$ list to the $J'$ list by pairing
classes at their common site of colour $d$. The unknown bijection
$H$ sends a $K'$ class to the $J'$ class of its $R'$ successors.
Now compose rightmost first. The steps of $R'$ on $J'$ names are
$T_d=H L_d^{-1}$ from colour $d$ to $d+1$. Put
$$
       C=L_2 L_1^{-1},\qquad D=L_0 L_2^{-1},\qquad W=T_2.
$$
Then $T_1=WC$, $T_0=WD^{-1}$, and
$T_0 T_2 T_1=1$ gives $W^2 C W=D$. Starting at colour one
with $J'$ name $C^{-1}i$ reads exactly the word of (1).
In particular $W$ reconstructs all three steps.

The $J',R'$ action is transitive, since otherwise its positive
group maps onto at least two independent copies of $C_3$, one
per orbit. Its incidence matrix has determinant $\pm3$ by
abelianization. The [invariant function argument](both-generators-cubic-in-fixed-twists.md#counting-and-translated-ranks)
gives transitivity of $J',K'$. Equivalently the bipartite graph
of the three bijections $L_d$ is connected. Its two-step moves
on the $J'$ list are generated by $C,D$, proving the required
transitivity.

The original input pairs up to naming and all marks have
exponential inventory in $\ell$. For each fixed choice the
coefficient pair is fixed, the numerical $W$ recovers $R'$,
and recovery above gives the old $R$ and hence the Nielsen
input with the original comparison's multiplicity. This proves
the upper estimate in (2).

[Verification of row comparisons, independent construction of
coefficients, the cube identity, its words and the inverse](verify_positive_cube_reduction.py).
For instance the degree 50 check has cycle counts $15,9,8$.
Their sum misses the equality in the first estimate by 20.
