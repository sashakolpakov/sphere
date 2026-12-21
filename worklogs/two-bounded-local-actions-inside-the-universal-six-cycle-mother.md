# Two bounded local actions inside the universal six-cycle mother

Use the [all-positive six-cycle comparison](only-six-cycles-in-the-positive-square-mother.md).
There write $q=Z$ and put
$$
    J=C^3,\qquad A=C^{-2},\qquad R=qC .
$$
Thus $A$ consists of triples, $J$ is a matching commuting with $A$
and $C=JA$. We require $J$ to pair distinct $A$ triples. With
permutations composed rightmost first the tests become
$$
\begin{gathered}
   \langle R,A,J\rangle\text{ transitive},\\
   c(RA)+c(RJA^{-1})+c(R^2J)=n+2,                                      \tag{1}\\
   \left\langle x_i\ \middle|\ x_{JAi} x_{A^{-1}i}=x_{R i}
               \quad(1\le i\le n)\right\rangle=1.
\end{gathered}
$$
Indeed $qC^{-1}=RA$, $q=RJA^{-1}$, $qCqC^{-2}=R^2J$.
The words are reindexed by $Ci$ in the original equations.

For a pair $U,V$ call an orbit of size $h$ plane when on that orbit
$c(U)+c(V)+c(UV)=h+2$. **The universal comparison still holds with
all the following restrictions simultaneously.**

* Every $(R,A)$ orbit is plane and has size at most 72.
* Every $(R,J)$ orbit has size at most 120. It is plane except
  possibly for orbits of size 16. Every nonplane orbit has cycle sum 16.
  In each exception all but two sites lie in one $(R,A)$ orbit, and those two are fixed by $R$.
* The cycle lengths of $R$ belong to $\{1,2,4,6,8,9,10,12\}$,
  those of $RA$ to $\{1,2,4,5,6,8\}$, and those of $R^2J$ to
  $\{1,2,6,8,10,18\}$.

In particular only the cycle count of $RJA^{-1}$ in (1) needs a
walk outside the two local tables. If $K_n$ is the simultaneous
conjugacy class count with the restrictions, then
$$
 K_n\le 144n S_{6n},\qquad S_N\le B^N
     \max_{\substack{216N\le n\le240N\\6\mid n}} K_n
$$
for an absolute $B$. One can use just finitely many local tables
of each of two types. Permit bijections between their $R$ cycles
of equal length and one phase per cycle, retaining $AJ=JA$ and the
tests above. The total phase cost is linear in bits.

## Local tables before the substitutions

Use the four-colour input and equations (4) of the linked comparison
with $m=12N$ black sites. Use ranks $(3,2,0,1)$ for $(a,b,c,d)$.
Thus $ac,ad,bc$ circuits have two black sites each, and $bd,cd$
have three. The $acd$ components have six black sites, the
$bcd$ components twelve. Indeed omitting rank 2 fixes a face
with six orders on each of its two occurrences. Omitting rank 3
fixes a tetrahedron with its 24 orders. These counts are on
individual flags, including repeated incidences.

Use the original black triple in order $(x,y,z)$ and rotate the
white triple to $(X,Z,Y)$, using capitals for primed letters.
Expand them to
$$
        (x,y,z,f,g,h),\qquad (X,Z,Y,F,G,H)
$$
by the same triple expansion as in the comparison. On each such
cycle numbered from zero, $A=(0\ 4\ 2)(1\ 5\ 3)$ and
$J=(0\ 3)(1\ 4)(2\ 5)$. Before any zero or inverse substitutions
the $R$ arrows are
$$
\begin{array}{c|cccccc}
 &x_i&y_i&z_i&f_i&g_i&h_i\\
 R&X_{a i}&h_i&g_i&f_i&Y_{c i}&Z_{b i}\\ \hline
 &X_j&Z_j&Y_j&F_j&G_j&H_j\\
 R&x_{a^{-1}j}&H_j&G_j&F_j&z_{d^{-1}j}&y_{c^{-1}j}.
\end{array}
$$
Consequently the even slots in $(R,A)$ follow precisely $acd$
components, the odd ones $bc$ circuits. In $(R,J)$ the slots
$x,f,X,F$ follow $a$ pairs and the other eight follow $bcd$
components. The cycle table below gives totals over each type.
$$
\begin{array}{c|r|r|r|r|r}
  \text{type }(R,D)&\text{slots}&\text{orbits}&c(R)&c(D)&c(RD)\\\hline
  A\text{ even}&6m&m/6&4m/3&2m&3m\\
  A\text{ odd}&6m&m/2&5m/2&2m&5m/2\\
  J\text{ on }a&4m&m&3m&2m&m\\
  J\text{ on }bcd&8m&m/12&5m/6&4m&10m/3
\end{array}
$$
For example on the even slots $R$ has the $x,X$ pairs and
length-12 circuits following $cd$ on $g,Y,G,z$.
On the odd slots it fixes $f,F$ and follows $bc$ in eight steps
on $y,h,Z,H$. The $RA$ cycles are the fixed $g,G$, pairs $h,f$
and $H,F$, and four-step circuits on $x,Y$ by $ac$, $z,X$ by
$ad$ and $y,Z$ by $bc$. The $RJ$ cycles use $x,f,X,F$ in fours,
$g,h$ and $G,H$ and $y,Y$ in pairs, and $z,Z$ along $bd$.
Every line attains the orbit inequality, proving local planarity.

## Effect of the substitutions

The two substitutions of (5) in the linked comparison apply to
the $R$ arrows from $x_i,X_{a i}$ at the selected $ac$ sites
and from $h_i$ at the selected $bd$ sites. This follows because
$R=qC$ starts the product one step later. The rotation of the white
triple changes no product, and when the product is the last one
the expansion sends $H X$ in place of $Y X$ as required. Thus
doing the substitutions after expansion has the same effect as
doing them before expansion.

Replace an arrow to $w$ by an arrow to a new site 0 and use a
new six-cycle numbered from 0. Its $R$ targets in order are
$$
\begin{array}{c|c|rrrr}
 &R&\Delta c(R)&\Delta c(A)&\Delta c(RA)&\Delta c(RJ)\\\hline
 \text{zero}&(1,w,4,5,3,2)&1&2&3&2\\
 \text{inverse}&(5,1,4,2,w,3)&1&2&3&0
\end{array}
$$
These lists are obtained by shifting the target rows one step.
For example the $R$ path to $w$ adds two or five sites, and the
$RA$ path adds two or one. Each of $R,RA,RJ$ gives back its
old permutation on first return. The new sites meet the old orbit
in each local table, as seen by following the new $A$ triples and
$J$ pairs from the $R$ path. Since $c(J)$ increases by three, each
substitution preserves both plane equalities except that an inverse
costs two in the $J$ sum.

Each $acd$ component contains three $ac$ circuits, hence six
substitutions and $36+36=72$ sites. A $bc$ circuit has at most
two selected $b$ arrows, giving at most $12+12=24$ sites. An
$a$ pair receives zero or two substitutions, hence has size 4 or
16. Its exceptional case uses one inverse. Both $x,X$ and every added slot of this pair belong to the one
$acd$ orbit. The remaining sites are $f,F$, fixed by $R$. Finally
a $bcd$ component contains four $bd$ circuits, giving at most
$96+24=120$ sites. The $R$ and $RA$ cycle-length lists follow
from the paths in the table. In particular each $ac$ circuit
has exactly one change at $X$, and changes at $x$ or $h$ have
length two on the respective $ad,bc$ circuits.

## The last bounded return

For $R^2J$ follow $+i\mapsto -RJi$, $-i\mapsto+Ri$ and return
to the positive names. Before substitutions the $R^2J$ pairs are
$x,f$ and $X,F$ and $y,G$ and $h,Y$ with the latter two using
$c$ for their indices. Its other cycles use $z,H$ or $g,Z$
along $bd$ and have length six.

Each substitution swaps the exit signs of the two incoming
arrows at the old target. The paths starting at $+0,-0$ have
lengths $5,7$ in the zero case and $5,3$ in the inverse case,
counting the new slots only. In the inverse case two further
two-step cycles remain. This is read directly from the $R$ table.
The two signs of a selected $Z$ lie on the two different signed
circuits of the corresponding $bd$ cycle, of length twelve each.
Thus a $b$ substitution joins them into a signed circuit of length
$12+12+5+7=36$. For an $a$ pair the two original signed circuits
are $(+x,-f,+f,-X)$ and $(+X,-F,+F,-x)$. After both substitutions
one circuit has length $2+5+5=12$ and the other has length
$6+7+7=20$ or $6+7+3=16$. Halving the lengths gives the stated list.

The proof of the group test and the inverse by bounded marks in
the six-cycle comparison now applies unchanged, with the chosen
white start marked. The comparison only used the two-black-site
$ac$ condition, the three-colour equalities and the $bd$ count,
all retained by this rank choice. This proves the inequalities.


## A binary projection for the unrestricted six-cycle test

For any passing action (1), write $u=o(R,J)$ and $p=c(C)=n/6$.
Make a $p$ by $u$ binary matrix with one row per $C$ cycle.
For each of its three $J$ pairs toggle the column of the $(R,J)$
orbit of that pair. **This matrix has rank $u$.** Indeed put
one bit $t$ on each of those orbits. On its induced vector on the
sites the exponent matrix of (1) gives exactly the three-bit sum
on each $C$ cycle. The sites $JAi,A^{-1}i,Ri$ represent the three
pairs because $Ri$ can be replaced by $i$. Triviality of the group
implies nonsingularity of its binary exponent matrix. In particular
$u\le p$.

A further consequence when $u=p$ is that $L^{-1}$ maps the space
of $C$-constant vectors exactly to the $(R,J)$-constant vectors,
where $L$ is the binary exponent matrix on the sites. The same
holds for $L^{-\mathsf t}$, using inverse permutations in the
three-bit sum. This projection alone does not give an incidence
tree. The graph with vertices the two sets of $p,u$ cycles and
orbits and edges the $3p$ pairs is connected and has cycle rank
$2p-u+1\ge p+1$.

[Checks of the local records, substitutions, cycle sums and projection](verify_six_local.py).
