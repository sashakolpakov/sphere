# Positive binary products and two partial permutations suffice

We use the
[involutive square in the flag mother](an-involution-and-short-cycles-in-the-universal-twisted-square.md),
acting on the left, with $D=BZ$ and $BYB=ZBZ^{-1}$.
There is a universal choice in which every cycle of $Z$ lies
on one shore, $B$ pairs opposite shores and all its fixed sites
are on the negative shore. The two resulting orders have only
cycles of length two or three, except for a specified deletion
from some transpositions.

## A counting criterion

On $q$ indices choose permutations $p,\bar r$ of cycle lengths
two and three. In $\bar r$ delete one arrow from each of $f$
different transpositions, obtaining a partial injection $r$.
Let $J$ consist of the $f$ indices where $r$ is undefined.
Use the presentation
$$
 \left\langle x_i\ (1\le i\le q)\ \middle|\
    x_i=x_{p i}x_{r i}\quad(i\notin J),\qquad
    x_i=x_{p i}\quad(i\in J)\right\rangle .                    \tag{1}
$$
All products on the right have positive letters in the displayed
order.

For the permutation test use $n=2q+f$ sites
$L_i,R_i$ and $w_j$ for $j\in J$. Let $B$ swap $L_i,R_i$
and fix the $w_j$. Let $Z$ act by $p$ on the $L$ sites,
and by $\bar r$ on the $R$ sites with $w_j$ inserted after
$R_j$. Thus the selected transpositions become triples.
Set
$$
             D=BZ,\qquad Y=DBD^{-1}.
$$
Require
$$
 \langle Y,Z\rangle\ \text{transitive},\qquad
        c(Y)+c(Z)+c(YZ)=n+2 .                                  \tag{2}
$$
Here $c$ counts cycles including fixed sites.

Let $H_{q,f}$ count the choices up to simultaneous relabelling
of the $q$ indices satisfying (2) and giving the trivial group
in (1). For $n\ge3$ we have
$$
  H_{q,f}\le 288n\,S_{6n},\qquad
  S_N\le K^N \max_{0\le f<60N} H_{216N,f}                       \tag{3}
$$
for an absolute $K$. In the right inequality one can require
**both** $p,\bar r$ to have cycle type $2^{72N}3^{24N}$.
Then $n=432N+f$. One can also restrict the lengths of $D$ to
$$
             12,13,14,15,16,18,24,25,26.
$$

For the first inequality the square equations are exactly
$a_i a_{ZBi}=a_{Zi}$, with inverse letters at the ends of a
$B$ pair and identity at a fixed site. Take $a_{L_i}=x_i$.
The equation at $L_i$ is (1), the other end gives the same
relation, and a fixed site adds nothing. Also $D^2=YDZ$
by construction. Condition (2) allows naming the sites on a
common full clock giving $Y,Z$ as prefixes, by the
[common clock lemma](realizing-selected-permutation-cycles-in-the-six-word-action.md).
The [three-block count](a-twisted-square-in-the-three-block-mother-action.md)
for the sum over prefixes is at most $144n S_{6n}$.

Indeed from $D,Z$ read $B=DZ^{-1}$. Give each $Z$ cycle
one sign, opposite across each nonfixed $B$ pair. There are
at most two choices by transitivity of $\langle B,Z\rangle$,
which contains $Y$. In each choice making every fixed site
negative, number the pairs and take $L$ positive. Reading $Z$
on the two shores recovers $p,\bar r$ and the deleted arrows by
bypassing fixed sites of $B$. This proves the asserted factor two.

## Adding three steps to an arbitrary matched edge

For the converse use $C=B Z B$. Thus $D=CB$ and
$Y=CBC^{-1}$. Start with **any** passing involutive chart
of the cited square, before or after its fixed-site insertions.
Take a nonfixed $B$ pair $s,t$. Introduce six new sites
$a,b,c,d,e,f$ locally, reusing $f$ here only as a site name.
Extend $C$ by $(a\,b)(c\,d)(e\,f)$. Replace the pair of $B$
by
$$
                 (s\,a)(b\,c)(d\,e)(f\,t).
$$
Call the results $\widetilde C,\widetilde B$. This operation
subdivides one edge of the graph on $C$ cycles by three
degree-two vertices. It preserves the group and (2).

For the words put $u_i=a_{Bi}$, so the equation at $Bi$ reads
$u_i u_{CBi}=u_{Ci}$. The four new equations, one per pair, are
$$
 u_s u_b=u_{Cs},\qquad u_b u_d=u_s^{-1},\qquad
 u_d u_f=u_b^{-1},\qquad u_f u_{Ct}=u_d^{-1}.
$$
The middle two give $u_d=u_b^{-1}u_s^{-1}$ and $u_f=u_s$.
The last gives $u_b=u_{Ct}$, leaving exactly
$u_s u_{Ct}=u_{Cs}$, with $u_t=u_s^{-1}$ as before.
This is a reversible elimination in arbitrary groups.

For (2) conjugate the chart by $B$, giving $C$ and the matching
$Y_*=K B K^{-1}$ with $K=BC$. Under the substitution, on old
sites $\widetilde K=h K$, where $h$ replaces $s$ by $f$ and
$t$ by $a$, leaving other sites untouched. All old matching
pairs of $Y_*$ except $(Ks,Kt)$ therefore have their slots
renamed by $h$, and likewise all fixed sites. The four new
pairs of the conjugated matching are
$$
       (h(Ks),c),\quad(s,e),\quad (b,t),\quad(d,h(Kt)).
$$
In this chart the old port $s$ now leads via $(s,e)$ and
the new degree-two list $(e,f)$ to $h(s)$, and the old port
$t$ via $(t,b)$ and $(b,a)$ to $h(t)$. Between $h(Ks)$
and $h(Kt)$ insert the other degree-two list $(c,d)$.
Thus all three additions are ordinary subdivisions in the
conjugated chart, including when two occur along the same
edge or next to an old fixed site. Suppressing a degree-two
list with the connecting pair preserves transitivity and
face count by bypassing the two slots in the face permutation.
The vertex and matching cycle counts each drop by one while
the number of sites drops by two. This proves (2).

In $D=CB$ the successor of $s$ acquires the three intervening
sites $b,d,f$, and the successor of $t$ acquires $e,c,a$.
All other old successors stay unchanged.

## The universal placement

Use the [insertion I construction](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
with $m=12N$ black chambers and $m$ white chambers. It has
$180N$ pairs of $B$ and $f<60N$ fixed sites, all the latter
inserted in degree-two $C$ lists, at most one per list.
The [original paths](pinning-the-visible-components-of-a-universal-twisted-square.md#from-a-four-colour-action-to-two-permutations)
of the four colours have length three. The black connector
has length one, the white connector length two. Apply the
substitution just proved **once on each black connector**,
after all insertions. Its two old darts remain paired because
insertion I adds only fixed sites to $B$. The new lengths
are four for black connectors and two for white connectors.

Give both black nodes the negative sign and both white nodes
the positive sign. Alternate along every path. This is now
consistent, so the signs are constant on $C$ lists and
opposite at every nonfixed $B$ pair. Every inserted fixed
site is at a negative node. Indeed in the order of the
insertion table the five old roles after which they are
inserted in $C$ are $22,10,4,9,27$. The first four are at
distance two from a black end along a colour path. The last
is the internal node of a white connector. The three-step
subdivision does not change these positions. Conjugate the
signs by $B$ to make them constant on $Z$ lists. They remain
opposite across nonfixed $B$ pairs, and fixed sites retain
negative sign.

There are $3m$ additional pairs, hence $q=216N$. Before counting
the inserted fixed sites, each shore has two original trivalent
nodes per chamber of the appropriate colour. All other nodes
are bivalent. Thus on either shore, after bypassing fixed sites,
there are $24N$ triples and $(216N-3\cdot24N)/2=72N$ pairs.
Each fixed site lies in its own negative list of length three
derived from a bivalent one, exactly the deletion convention
of (1).

In the [thirty roles](universality-of-the-pure-twisted-square-in-the-flag-mother.md#a-fixed-list-of-permitted-cycle-lengths)
the black connector occupies $24,25$. These occur in the
$bc,ad$ walks respectively, once per traversal, each with
two traversals for the present rank choice. By the
[Hall choice and the one-witness-per-face bound](an-involution-and-short-cycles-in-the-universal-twisted-square.md#insertion-i-throughout)
both walks have length $18$ through $20$ after fixed-site
insertion. Both gain six by the three-step substitution.
The other two circuits keep their lengths, $12$ through $16$
for $ab$ and $18$ for $cd$.

The inverse costs at most exponentially many choices. Mark
the added connector steps by role, suppress the three steps
there, and use the inverse of the insertion I construction.
Equivalently grouping the marked steps is forced by their
consecutive positions between the endpoints on each path.
This proves the second inequality of (3).

## Fixed charts, signs and a Sylvester equation

Index the oriented $Y$ pairs by the $B$ pairs via $D$, with
positive endpoint $D L_i$ and negative endpoint $D R_i$.
Here positive endpoint means the sign of an incidence column.
For instance $D L_i=R_{p i}$ is on the negative shore. Write
$X,E$ for the two signed incidence matrices with columns
$$
 X_i=\mathbf e_{L_i}-\mathbf e_{R_i},\qquad E_i=D X_i.
$$
Use permutation matrices on columns. When holding the chart
$Y,Z$ fixed one may mark the shores, fixed sites of $B$ and
orientations of $Y$ at exponential cost, and number the unknown
$B$ pairs by the known $Y$ pairs. Thus $E$ is known.

Write $P,R$ for the $q$ by $q$ matrices of $p,r$, taking a zero
column at every deleted arrow. Directly,
$$
 Q=X^{\mathsf T}E=-P-R,\qquad Z X+X Q=E .                       \tag{4}
$$
Indeed $D R_i$ is $L_{r i}$ if $i\notin J$ and $w_i$ otherwise.
This gives the first formula, including a possible entry $-2$.
For the second use $Z X=B E$ and $B=I-XX^{\mathsf T}$.
The transpose of the exponent matrix of (1) is $I+Q$. Hence
$\det(I+Q)=\pm1$ on every pass.

For fixed $Q,E,Z$, equation (4) has a unique complex solution
on a pass. The eigenvalues of $Z$ are among $1,-1,\omega,\bar\omega$
for a primitive cube root $\omega$. The spectrum of $Q$ avoids
the negatives of all of them. Indeed $-1$ is excluded by
unimodularity, $1$ would force even determinant, and either
of $-\omega,-\bar\omega$ would force the integral characteristic
polynomial to have the factor $t^2-t+1$, of value $3$ at $-1$.
Let $\Pi_\xi$ be the spectral projector of $Z$ at $\xi$.
Projecting (4) gives
$$
 X=\sum_\xi\Pi_\xi E(Q+\xi I)^{-1},\qquad
 Q^{\mathsf T}=\sum_\xi E^{\mathsf T}\Pi_\xi E(Q+\xi I)^{-1}.
$$
The same argument works for any $Z$ of prime-power cycle lengths
by the cyclotomic values at one. In particular, recovering $Q$
already recovers $B$.

There is also a direct pair of constraints within the known
chart. Discard the fixed sites of $B$ among the negative
endpoints of $E$, and look at $Z$ steps wholly within the
remaining negative endpoints. They give the partial permutation
$r^{-1}p r$ on the pair indices. Steps within the positive
endpoints give $p^{-1}r p$. Here an inverse of a partial map
is defined only on its image. In the absence of fixed sites
these are the two ordinary conjugate permutations
$\bar r^{-1}p\bar r$ and $p^{-1}\bar r p$.

[Checks of the two charts, positive words, matrix signs and
recovery](verify_positive_shores.py).
