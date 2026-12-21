# Simultaneous refinements by short errors in the cubic mother

Fix $Y,Z$ on $n$ names and a nonempty family $\mathcal F$ of numerical roots $Q^2=YQZ$.
Compose rightmost first and write $fT$ for the array $i\mapsto f(Ti)$.
The [one-sided entropy estimate](one-sided-entropy-of-relative-cubic-trades.md)
bounds the number of possible new arrays using common old labels.
Here the labels, including the scales of their values, can be chosen
privately by each reference root. A single recorded colouring can
justify many rounds and control all three positions of a triangle.
There is no assumption on cycle lengths or on the group test.

## Three positions

Compare $Q$ to another root $K$. As in the
[relative square identity](relative-cycles-and-common-voltage-lifts-in-the-cubic-mother.md),
put
$$
 \pi=Q^{-1}K,\qquad \beta=Q^{-1}\pi Q,\qquad
 \gamma=Z^{-1}\pi Z,\qquad \beta\pi=\gamma .
$$
Call an array available if it is fixed by $\pi$ for every competitor
still under consideration. This notion refers to $Q$. It allows
all functions of already available arrays.

Take three available Euclidean-valued arrays $u,v,w$, and put
$$
                 f=u,\qquad g=vQ,\qquad h=wZ,\qquad r=f+g+h.
$$
Then $f\pi=f$, $g\beta=g$, $h\gamma=h$. The following differences
are each perpendicular to the other two summands of $r$, using
the sum inner product over the sites.
$$
\begin{array}{c|c|c}
   &\text{difference}&\text{equal expression}\\ \hline
 f & f-f\gamma^{-1} & f-f\beta^{-1}\\
 g & g-g\pi & g-g\gamma\\
 h & h-h\pi^{-1} & h-h\beta
\end{array}                                                     \tag{1}
$$
The equal expressions follow by substitution, and each proves one
of the two orthogonalities by invariance of the inner product.
Thus for every displayed difference $b$,
$$
                         \|b\|^2=2\langle b,r\rangle .          \tag{2}
$$

In particular if $r=0$, all three summands are fixed by
$\pi,\beta,\gamma$. All nine arrays
$$
                p,\quad pQ^{-1},\quad p Z^{-1}
                   \qquad(p=f,g,h)                             \tag{3}
$$
become available. This follows by conjugation, and also holds for
constant $r$.

There is a quantitative version. Let $D$ be a colouring fixed by
$\pi$ and $\gamma$. In each colour class choose a centre in the
same Euclidean space. Suppose every $r_i$ is at distance less than
$\delta/2$ from its class centre, and each of $f,g,h$ has distinct
values separated by at least $\delta>0$ within that class.
Then (3) still follows. Indeed subtract the array of centres from
$r$ in (2), which leaves the inner product unchanged. At each
nonzero entry of $b$ the new summand on the right is strictly less
than $\delta\|b_i\|\le\|b_i\|^2$. Thus every difference vanishes.
For $g,h$ alone only $D\pi=D$ is needed, and for $f$ alone only
$D\gamma=D$ is needed. One may use a different centre and separation
bound on every class, as the argument is pointwise.

## A count without describing the refinements

For each $Q$ choose a partition $D=D_Q$ independently, with a
canonical numerical labelling by first occurrence. Record just
$$
                  D,\qquad DQ^{-1},\qquad D Z^{-1} Q^{-1}.     \tag{4}
$$
If $K$ has the same record, its partition has the same labelling
and $D\pi=D\gamma=D$. Start with $D$ available. Apply (1)–(3)
repeatedly, choosing the arrays afresh for this $Q$, with no
requirement that the competitor make the same choices. Let $C_Q$
be the joint partition of the resulting available labels.
For the empirical entropy $H$ in bits,
$$
 \log_2 |\mathcal F|\ \le\ O(n)+
 \max_{Q\in\mathcal F}\left(
         3nH(D_Q)+\sum_{A\in C_Q}\log_2(|A|!)\right).          \tag{5}
$$
Indeed a composition of $n$ gives all the sizes of the colour
classes in at most $n$ bits. Each of the three arrays with these
counts has a multinomial index costing at most $nH(D)+1$ bits.
In each record class choose a single reference with its own
refinements. All competitors there have the form $Q\pi$ with
$\pi$ preserving every part of $C_Q$. This proves (5), for instance
by appending a fixed-width index within the record class. If
only the $g,h$ rules are used, the last array of (4) may be omitted
and the factor three replaced by two.

For an application let each round $t$ have integral scalar error
$r^t$, and use their joint partition for $D$. At each step the inputs
$u,v,w$ must be functions of $D$ and the labels justified by
earlier steps. This can be checked on $Q$ alone. The actual integers
and even their joint list of patterns need never be given. All
error centres are then exact. Put $R_t=\sum_i (r^t_i)^2$. One
sufficient condition for a linear first term in (5) is
$$
              \sum_{t:R_t>0} R_t\log_2(2+n/R_t)=O(n).          \tag{6}
$$
In fact $H(D)\le\sum_t H(r^t)$. At a uniform site the expected
absolute error in round $t$ is at most $a=R_t/n$. For $a>0$
the entropy of its absolute value is at most
$\log_2(1+a)+a\log_2(1+1/a)$ by comparison with the geometric
distribution of mean $a$. This comparison follows by summing the
negative log probabilities of that geometric distribution against
the actual law and using nonnegativity of relative entropy.
Signs cost at most $\min(1,a)$ more bits. This proves (6).
Using the joint entropy directly allows errors repeated across
many rounds. The argument also permits rounding real labels
separately for each reference by the quantitative version above.

For comparison, if $u,v,w$ are common labels in a branch and $v$
is integer valued, the arrays $u+vK+wZ$ have the same squared
norm $R$ by the three pair marginals. If all three labels are
integral, the number of distinct $vK$ is at most
$2^{\min(n,R)}\binom{n+R}{R}$. The sum of the absolute values is
at most $R$, giving the binomial factor by a slack coordinate.
This last bound alone is a consequence of one-sided scoring.
The simultaneous bound (5) lets the label dictionary and the
list of refinements vary without transmitting either.

## A finite exact closure and its rank test

Use scalar arrays and zero error. Let $V$ be the vector space of
real functions of the current available partition $C$. Form
$V_0=V,V_1=VQ,V_2=VZ$. For every kernel element of the sum map
$$
             V_0\oplus V_1\oplus V_2\longrightarrow\mathbb R^n
$$
apply (3) to the three entries and refine $C$. A rational kernel
basis suffices, since these arrays depend linearly on the entries
and the matrices of class indicators are integral. Repeat until
stable. At most $n-1$ steps can strictly refine the partition.

At stability all relations come from the triple intersection
$T=V_0\cap V_1\cap V_2$. Indeed (3) puts each summand in $T$.
Conversely, if every relation has all summands in $T$, the nine
arrays of (3) already belong to $V$. In particular for $c=|C|$
and $t=\dim T$, stability is equivalent to
$$
                \dim(V_0+V_1+V_2)=3c-2t .                     \tag{7}
$$
The relations inside $T$ have dimension exactly $2t$.
One can check the equality separately in each connected component
of the incidence system with three copies of the classes and
one triple $(C_i,C_{Qi},C_{Zi})$ per site. The dimension $t$ is
its number of components, since a common function is constant
there. In a component with $b$ class vertices and $m$ triples,
stability requires incidence rank $b-2$, in particular $m\ge b-2$.

For example use the passing reference in
[the eight-site pair](verify_mixing_two_cubic_extensions.py), numbering
from zero,
$$
 Q=(1,5,7,0,2,6,4,3),\quad Z=(2,1,0,3,5,4,6,7)
$$
in image notation. Start with $C=(0,1,1,0,1,2,2,2)$.
All three incidence graphs from two positions alone are connected,
so every two-space intersection contains only constants.
But with $u=\mathbf1_{C=0}$ and $v=w=\mathbf1_{C=2}$ one has
$u+vQ+wZ=1$. The nine arrays in (3), together with $C$, give
seven classes, and the exact closure is discrete. Thus a three-term
relation can strictly improve the rule using only equalities of
two shifted functions.

The estimate requires finding a cheap initial partition with
small remaining classes. No uniform choice for all passing roots
has been proved here.

[Checks of the orthogonality, error tests, record collisions and rank](verify_short_cubic_errors.py)
