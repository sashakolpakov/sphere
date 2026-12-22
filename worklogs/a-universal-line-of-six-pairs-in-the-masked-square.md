# A universal line of six pairs in the masked square

Compose permutations rightmost first and read group labels in traversal
order. Write $c$ for cycle count, including fixed points. We give a
universal special case of the
[deleted-target prefix test](restoring-deleted-targets-by-a-prefix-in-the-mother.md).
The coefficient $Z$ is an involution, the deletions use only its fixed
points, and every prescribed prefix arrow is an actual step on the
coefficient cycle. All the variable transports on twelve copies of a
set are functions of one permutation fixing specified representatives.

## The one-permutation count

On $d=18n$ sites fix $A,F$ of type $2^{3n}3^{4n}$ with
$$
  \langle A,F\rangle\text{ transitive},\qquad
  cA+cF+c(AF^{-1})=d+2.                                      \tag{1}
$$
Fix a set $I$ meeting each $A$-cycle once. Count permutations $\pi$
fixing $I$ pointwise. Put $B=\pi A^{-1}\pi^{-1}$ and require
$$
                 BAB^{-1}=F.                                \tag{2}
$$
Use one letter per $A$-cycle and one positive relator per $B$-cycle,
reading the letters at its sites in order. Require this group to be trivial.

Let $M_n$ be the **maximum named count** for fixed $A,F,I$. One
arbitrarily labelled representative of each simultaneous class of
coefficient pairs suffices, varying $I$ on the selected representative.
Let $H_n$ count all successful data $(A,F,I,\pi)$ modulo simultaneous
renaming. For the [Nielsen flag count](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md)
$r_n$ and the masked count $N$ of the prefix test, we have
$$
 \begin{aligned}
 r_n &\le H_n, &
 M_n &\le 18n H_n, & H_n &\le C^n M_n,\\
 H_n &\le \min\{N_{216n,7n},\ 144(230n) S_{1380n}\}.
 \end{aligned}                                                \tag{3}
$$
Here and below $C$ can be taken absolute. Together with
$S_N\le K^N\max_{360N\le n<420N}r_n$, these give equivalence of
unbounded logarithmic rate for $M_n$ and for the sphere count.

The data can equally be specified by $A,B,I$. The set $I$ meets each
$B$-cycle once, and the two cycles at each mark have equal length.
Conversely these matching conditions give the unique $\pi$ by
$$
                  \pi(A^{-j}i)=B^j i\qquad(i\in I).
$$
Thus fixing the representatives leaves no hidden choice of phases.

For a direct comparison at a smaller output size one can bypass the
twelve roles. The [positive commutator criterion](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
applies to the connected pair $A,B$ since $A,F$ are transitive,
$F=BAB^{-1}$, and
$c(B^{-1}ABA^{-1})=c(AF^{-1})=d+2-2c(A)$.
For the same $H_n$ it gives
\[
                  H_n\le48\cdot2^{3n}3^{4n} S_{540n}.
\]
Indeed after recovering $A,B$ one can mark a single name on
each $A$ cycle in at most $2^{3n}3^{4n}$ ways. These data recover
$F$ and $\pi$ as above.

## The six pairs and their coefficients

For the construction alone any cycle lengths and any $d$ work. Use
roles $+j,-j$ for $0\le j\le5$, each with a copy of the $d$ sites.
The roles $+0,-0$ are distinct. Let $Z$ exchange $-j$ with $+(j+1)$
for $j<5$, preserving the site, and fix $+0,-5$ pointwise. Let $t$
go from $+j$ to $-j$ by $a_j$ and back by $b_j$. Set
$$
 \begin{gathered}
 C_1=A^{-1},\qquad C_2=C_3=C_4=C_5=1,\qquad
 a_0=\pi,\quad b_0=1,\\
 a_{j+1}=a_j b_j\quad(0\le j<5),\qquad
 b_j=C_j a_{j-1}^{-1}\quad(1\le j\le5).
 \end{gathered}                                                \tag{4}
$$
In particular $a_1=\pi$, $a_2=B$, $a_3=B\pi^{-1}$,
$a_4=B\pi^{-1}B^{-1}$ and $a_5=B\pi^{-1}B^{-1}\pi B^{-1}=F$.

Put $D=tZt^{-2}$ and $Y=D^{-1}$, so $t^2=YtZ$. The arrows of $D$ are
$$
 +0\to-0\to-1\to\cdots\to-5\to+5\to+4\to\cdots\to+0 .
$$
All transports are identity except $-5\to+5$ by $F^{-1}$ and
$+1\to+0$ by $A$. Indeed on $+j$ for $j>0$ the transport is
$b_{j-1}(b_j a_j)^{-1}=C_j^{-1}$, and on $-j$ for $j<5$ it is
$a_{j+1}(a_j b_j)^{-1}=1$. The end transports are $b_0^{-1}$ and
$a_5^{-1}$. Hence the entire coefficient pair depends only on $A,F$.
The identity arrows of $D,Z$ connect all copies of any one site, so
(1) gives transitivity. For $W=ZD$, the pairs of roles and their
two-step returns are
$$
   (+0,+1):A,\qquad (-4,-5):F^{-1},\qquad
   (-j,+(j+2)):1\quad (0\le j\le3).
$$
In particular
$$
 cD=c(AF^{-1}),\qquad cZ=7d,\qquad cW=4d+cA+cF,
 \qquad cY+cZ+cW=12d+2.
$$

Delete the targets at $P=\{(+0,i):i\in I\}$. Since $Z(P)=P$, the
arrows of $Zt$ retained for the prefix test are precisely
$(+0,i)\to(+1,i)$ for $i\in I$. These are $W$-steps, one in each
cycle meeting $+0$. Closing the arrows gives disjoint transpositions
$J$ with $c(J^{-1}W)=cW+|I|$, the required prefix equality.

## The exact group

Give every arrow of $t$ a label $x$ in an arbitrary group. Products
of labelled permutations act in the same order as their underlying
permutations, multiplying labels in travel order. A bare permutation
has identity labels. Use hats for the lifted $a_j,b_j$. The rows
$x_i x_{ti}=x_{Zi}$ are exactly the label equations of
$D\widehat t^2=\widehat t Z$. At a deletion the right label is replaced
by the identity.

Write $u_i,v_i$ for the labels on $a_0,b_0$. At $+0$ we have
$v_{\pi i}=1$ off $I$, and $u_i v_{\pi i}=1$ on $I$.
At $-j$ for $j<5$ the equations read
$\widehat a_{j+1}=\widehat a_j\widehat b_j$. At $+j$ for $j>0$ they
give $\widehat b_j\widehat a_j=C_j\widehat b_{j-1}$, equivalently
$\widehat b_j=C_j\widehat a_{j-1}^{-1}$. At $-5$ the equation gives
$\widehat a_5=F$ bare. Thus (4) works unchanged on the lifts except
that the first two lifts need to be solved for and the last transport
must be bare.

Put $\widehat B=\widehat a_2=\widehat a_1 A^{-1}\widehat a_0^{-1}$.
Expanding the last three steps of (4) gives
$$
 \widehat a_5=\widehat B G\widehat B^{-1},\qquad
 G=\widehat a_1^{-1}\widehat B^{-1}\widehat a_1
   =\widehat b_0^{-1}A .
$$
As $G$ is conjugate to a bare permutation, the product of labels
around each of its cycles is identity. Its underlying permutation is
$A$. Its labels can differ from identity only at arrows ending in
$\pi I=I$, so each such label is identity individually. This proves
$v_i=1$ for all $i$ and $u_i=1$ on $I$.

Now $\widehat B=\widehat a_0 A^{-1}\widehat a_0^{-1}$. If its labels
are $w$, then
$$
               w_{\pi i}=u_i^{-1}u_{A^{-1}i}.
$$
The products of $w$ around $B$ are identity by telescoping. Conversely
any such $w$ gives unique $u$ by starting from identity at each mark.
Finally $\widehat B A=F\widehat B$ imposes exactly $w_{Ai}=w_i$.
These are the positive presentation above. All substitutions reverse
by group words, so the two presented groups are isomorphic.

## Inverse cost

On an arbitrarily labelled masked output, choose any member of the
nonempty set $P$. It has role $+0$. Both $D$ and $Z$ have prescribed
permutations of the twelve roles, so transitivity propagates this
one role uniquely to all names. Use the $+0$ names as the site set.
For each such name the successive identity steps of $D$ through
$-0,\ldots,-5$, and the $Z$ steps from $-0,\ldots,-4$ to
$+1,\ldots,+5$, identify all its copies. Read $A,F^{-1}$ off the
two exceptional $D$ steps, $\pi$ off $t$ at $+0$, and $I$ off $P$.
Thus each output gives at most one simultaneous class regardless
of how the output was named. This gives $H_n\le N_{216n,7n}$.

The [two-name restoration](two-new-names-per-deleted-target.md) with
$s=12d+2|I|=230n$ is also intrinsically reversible here. For each
$j\in P$ it adds a transposition $(a\ b)$ to $t$ and changes the
$Z$-singleton $j$ to $(j\ a)$, fixing $b$. In the restored data
$t',Z'$ the fresh $b$'s are exactly the sites $i$ satisfying
$$
         Z'i=i,\qquad (t')^2 i=i,\qquad
              (t')^2 Z't'i=Z't'i.                           \tag{5}
$$
Indeed each $b$ passes since $Z't'b=j$ and $\pi$ fixes the mark.
For an old $Z'$-fixed point at $+0$, the second test forces its
site $i$ to satisfy $\pi i=i$, and the third would require
$b_1 a_1 i=A^{-1}i=i$. For an old fixed point at $-5$ with site
$i$, put $k=b_5 i=a_4^{-1}i$. The second test says $F k=i$.
The third concerns $-4$ at $k$ and says $a_4 b_4 k=k$.
But $a_4 b_4=a_5=F$, so this also requires a fixed point, impossible.
These are all old possibilities. Thus (5) identifies the added
transpositions and their corresponding marks. First returns recover
the masked data. In the restoration comparison the factor
$\binom{s}{12d}$ for supplying the old subset is therefore unnecessary
on this image. Choose any common full prefix extension of the two
restored coefficients as in the prefix test and name its sites in
that order. The resulting named triple determines the simultaneous
class by the preceding decoder for every such choice of labelling.
The [ordinary square bound](a-twisted-square-in-the-three-block-mother-action.md)
$144s S_{6s}$ therefore gives (3).

To return to a particular named pair $A,F$, transport the recovered
pair to that representative. There are at most $d$ such bijections,
since the image of one site determines the images of all its translates
by $A,F$. Retain only bijections giving the specified $I$. This proves
the bound for $M_n$, also if the chosen names for the coefficient
representative were unrelated to the original ones.

There are at most exponentially many simultaneous classes in (1).
For example take the connected incidence graph with rotations $A,F^{-1}$
on the two sides and its $d$ edges indexed by the sites. Record a rooted
ordered spanning tree and the positions of the remaining edge ends
between tree ends. These data cost $O(d)$ bits by the tree contour
and an ordered list of counts. Splicing the rotations along the tree
leaves a single cyclic list with the same face count $c(AF^{-1})$.
By (1) this is one more face than the number of remaining edges.
Thus the remaining pairing is noncrossing. Indeed every transposition
must split a cycle in any order, which fails on applying two crossing
pairs first. Record that pairing by parentheses. The tree with its
gaps and pairing recovers both rotations up to simultaneous renaming.
Choosing an arbitrary representative of each class and allowing at
most $2^d$ masks proves $H_n\le C^n M_n$. Conjugating $I,\pi$ with
a change of representative gives a bijection of the corresponding
named counts.

## Equal lengths at every mark

We prove the remaining inequality in (3) by extending the
[nine-site positive recoding](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md#every-flag-table-embeds-in-this-positive-problem-with-lengths-two-and-three).
For an input $\rho$ counted by $r_n$, write $u_i,w_i$ for the original
names. Call the old letter order $A_0$ and row order $B_0$. Per index
$i$ their cycles are
$$
 \begin{array}{c|l}
 A_0 &(b_i\ d_i\ X_{w_i}),\quad(a_i\ X_{u_i}),\quad
                    (g_k\ Z_{\rho k})\quad(k=u_i,w_i)\\
 B_0 &(a_i\ b_i\ g_{u_i}),\quad(d_i\ g_{w_i}),\quad
                    (X_k\ Z_k)\quad(k=u_i,w_i).
 \end{array}
$$
The cited recoding proves transitivity, triviality of the positive
group, $c(B_0^{-1} A_0 B_0 A_0^{-1})=n+2$ and recovery of $\rho$.

Introduce nine new sites $e,\ell,f,g,h,s,\tau,r,v$ per index, with
the index suppressed. Here $g$ is fresh, distinct from every $g_k$.
Modify just the following old cycles
$$
 (a_i\ X_{u_i})\longrightarrow(a_i\ \ell\ X_{u_i})\quad\text{in }A,
 \qquad
 (d_i\ g_{w_i})\longrightarrow(d_i\ g_{w_i}\ e)\quad\text{in }B .
$$
Add the cycles
$$
 \begin{array}{c|ccc}
 A &(g\ s\ r)&(h\ v)&(e\ \tau\ f)\\
 B &(\ell\ f\ g)&(h\ s)&(\tau\ r\ v).
 \end{array}
$$
Mark $a_i,d_i,Z_{u_i},Z_{w_i},g,h,\tau$. Every cycle has one mark
and both cycles at each mark have the same length, giving the required
types. Write $a^*,b^*,c^*$ for the three new letters in displayed
order. The three new relators are
$u_i c^* a^*, b^* a^*, c^* a^* b^*$. They uniquely give
$c^*=1, a^*=u_i^{-1}, b^*=u_i$, so the inserted $e$ in an old row
has no effect. The incidence graph remains connected since every
new cycle attaches through the displayed incidences to the old ones.

For $Q=B^{-1} A B A^{-1}$, the only changed old arrows of the
commutator are subdivided as follows
$$
 Z_{\rho u_i}\to g\to s\to Z_{u_i},\qquad
 Z_{\rho w_i}\to v\to \tau\to Z_{w_i}.
$$
Direct application of the four permutations gives the extra cycles
$(e\ h\ \ell),(f),(r)$ per index. Hence $cQ=4n+2$.
Now $B Q B^{-1}=AF^{-1}$ for $F=B A B^{-1}$, proving the cycle
identity in (1). To verify transitivity, take a rational-valued function $z$
on sites constant on $A,F$ orbits. Then $z_{Bi}-z_i$ is constant on
$A$-cycles and has zero sum around each $B$-cycle. Triviality of
the positive group forces every difference to vanish. Hence $z$ is
constant by transitivity of $A,B$, proving (1).

Even the old subset is intrinsic. Among the marks on triples, $g$
is characterized by all three sites of its $B$-cycle lying on
$A$-triples. Likewise $\tau$ is characterized by all three sites
of its $A$-cycle lying on $B$-triples. This follows by checking the
other marked triples at $a_i,d_i$ in the lists. The union of the
$A$- and $B$-cycles through $g$ and $\tau$ recovers eight fresh
sites per index, and $B A g=h$ gives the ninth. Thus deleting all
fresh sites by first return recovers $A_0,B_0$ and hence $\rho$ up
to the required renaming. This proves (3).

[Direct checks of the cycles, lift equations and inverse labelling](verify_universal_six_pair_line.py).
