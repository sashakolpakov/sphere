# A perfect matching on the full cycle with every $Z$ cycle a triple

Use the notation of
[one perfect matching on the full cubic clock](one-perfect-matching-on-the-full-cubic-clock.md),
writing $X$ for its matching and $Q$ for its clock. Products of
permutations act rightmost first. Initially $X$ may have fixed points
and $Q$ need not be full. Put
$$
            Z=XQ,\qquad Y=QXQ^{-1},\qquad F=YZ^{-1}.
$$
Assume $Y,Z$ act transitively together and
$cY+cZ+cF=n+2$, with $c$ denoting cycle count on $n$ names.
Give names inverse values on each pair of $X$ and identity at each
fixed point. The signed group has one equation per pair $i,j=Xi$,
in either of the forms
$$
                  a_{Qj}=a_{Qi}a_i
           \quad\Longleftrightarrow\quad a_i a_{Zj}=a_{Zi}.      \tag{1}
$$
Here $a_{Zi}=a_{Qi}^{-1}$. Inverting each generator converts
the first form to the convention of the full clock theorem.
Also $c(YZ^{-1})=c(YZ)$ by inversion and cyclic permutation.

**Claim.** Any such input with $Z$ cycles of lengths one, two or
three admits a linear-size recoding with the same group, $X,Y$
perfect, $Q$ full and $Z$ entirely triples. It preserves coefficient
transitivity and cycle equality. A bounded alphabet of marks on the
output recovers the input up to simultaneous naming.

Let $T_m$ count passing perfect matchings at a prescribed numerical
full clock $Q$ of length $m$ with $Z$ entirely triples. Put $T_m=0$
unless $m\equiv6\pmod{12}$, as forced by the sign of $Q=XZ$.
Then for some absolute $C$,
$$
           T_m\le48m S_{6m}\quad(m\ge 2),\qquad
           S_N\le C^N\max_{2\le m\le7740N-150} T_m .                       \tag{2}
$$
One can instead take the maximum number of extensions at a fixed
connected plane coefficient pair $Y,Z$ with $Y$ perfect and all
$Z$ cycles triples, counting perfect $X$ such that $Q=XZ$ is full.
Indeed connected plane coefficients have exponential inventory
up to naming. At prescribed $Y,Z$ there are at most $m$ namings
of a simultaneous class since they are transitive, and likewise at
prescribed $Q$ since it is full. The reading bound in the matching
theorem also applies directly at fixed coefficients.

## The subgroup count

Equivalently work in the modular mother
$$
        M=\langle b,z\mid b^2=z^3=1\rangle,\qquad
        t=bz,\quad w=t^3z .
$$
For $m=6r$ use the action $b=X,z=Z$ on cosets of an index-$m$
subgroup $H$. The exact restrictions are

* $H$ torsion-free, $t$ one full cycle, $c(w)=r+2$,
* $H$ normally generated in itself by the first returns of $w$
  with all access paths.

In fact $YZ$ is the image of $bzbz^{-1}bz$, a cyclic shift
of $w$. The [single return theorem](one-return-in-the-modular-mother.md)
at $r+2$ cycles gives exactly the coefficient and group tests.
In detail, after imposing the pure $b,z$ returns one has free
rank $r+1$. On each $Y,Z$ orbit the sum of the $YZ$ returns
vanishes in binary abelianization since it uses each coefficient
step once there. Hence $r+2$ such returns giving full rank force
one orbit. Cycle equality follows and the coefficient elimination
in that theorem gives (1), in both directions.
The conjugacy classes of these subgroups are the numerical matchings
modulo the $m$ rotations of $Q$, since these are its only
commuting permutations. Thus the class count is between $T_m/m$
and $T_m$. This is the restriction to one $t$ cycle in the earlier
$V_r$ count.

## The five operations

When verifying cycle equality we give all changes to $cY,cZ,cF$.
Transitivity also follows from triviality whenever $Q$ is full,
but the changes below preserve it directly. New names in each
operation are private. In each display targets like $Qi$
without a prime denote old targets. Counts and steps in the
proof refer only to the indicated finite permutations.

### 1. Stretching a pair to obtain two private bivalent positions

For a pair $i,j$ take names $i_0,i_1,i_2,i_3$ and
$j_3,j_2,j_1,j_0$ with $i_0=i,j_3=j$ and six fresh names.
Use the four pairs $i_r,j_r$ in $X'$ and the two paths
$$
    i_0\to i_1\to i_2\to i_3\to Qi,\qquad
    j_3\to j_2\to j_1\to j_0\to Qj
$$
in $Q'$. Write $A=Qi$, $B=Qj$, $u_r=a_{i_r}$. The inner rows say
$$
       u_{r+1}=u_{r-1}^{-1}u_r^{-1}\quad(r=1,2),
$$
so $u_3=u_0$. The first row determines $u_1$ from $a_B=u_1u_0$,
and the last is $u_2^{-1}=a_Au_3$. Thus the old endpoint values
are inverse and the remaining equation is $a_B=a_Au_0$.
This elimination is reversible even if a target is an old endpoint.

Let $\pi$ replace old $i,j$ by $i_3,j_0$ respectively, fixing
other old names. Then $Z'$ has the old cycles with this substitution,
plus the three pairs $(i_r,j_{r+1})$, $0\le r\le 2$. In $Y'$
replace $(A,B)$ by
$$
              (i_1,B),(i_2,j_0),(i_3,j_1),(A,j_2).
$$
The old $Z$ incidences of $i,j$ are connected to the sites $i,j$
respectively along $i_3,j_1,i$ and $j_0,i_2,j$, and the old
$Y$ edge $A,B$ is replaced by the path $A,j_2,i_1,B$.

For $F'$ the old arrows are subdivided. In following one old arrow
from $p$ via $q=Z^{-1}p$ to $Yq$, first visit $\pi(p)$ if different
from $p$ by taking one $F'$ step. Now $(Z')^{-1}\pi(p)=\pi(q)$.
For $q=i$ insert $j_1$ before continuing from the intermediate
$i$ in the $Y'$ step, since $Y'i_3=j_1$ and $(Z')^{-1}j_1=i$.
For $q=j$ insert $i_2$ likewise. Finally if $q=A$ insert $j_2$
before $B$, and if $q=B$ insert $i_1$ before $A$. All six
added sites are used once, also when consecutive instructions
apply to one arrow. The changes are $3,3,0$. In particular
$i_1,j_1$ are now a pair with endpoints on two separate,
private $Z'$ two-cycles.

### 2. Joining two $Q$ cycles with one new position at each end

For an ordered $X$ pair $i,j$ introduce eleven fresh names
$x,y,U,h,V,k,m,l,r,s,t$. Replace the pair by
$$
               (i,U),(j,V),(x,y),(m,l),(r,s)
$$
under $X'$, fixing $h,k,t$. Insert $x$ immediately after $i$
in $Z$, insert $y$ immediately after $j$, and add the cycles
$$
                     (U,h,m),(V,k,s),(l,t,r).
$$
Write $\rho$ for the replacement $i\mapsto V,j\mapsto U$,
fixing other old names. The $Q'$ arrows are
$$
\begin{array}{ll}
 i\to y\to\rho(Qj), & j\to x\to\rho(Qi),\\
 U\to h\to l\to t\to s\to j,& V\to k\to r\to m\to i,
\end{array}
$$
and $p\to\rho(Qp)$ at every other old source. Thus first return
to the old sites exchanges the successors of $i,j$, with no
cycle contained in the new sites. In particular distinct cycles
are joined.

In the second form of (1) the rows at $i,j$ give $a_i=a_x$,
$a_j=a_y$. Since $a_x,a_y$ are inverse this recovers the old
pair condition. The row at $m$ gives $a_m=a_U$ and the one
at $r$ gives $a_r a_V=a_l$, determining both private letters.
The row at $x$ is exactly the old row and all other old pair
equations persist. These eliminations use no commutativity.

The new $Y'$ has the old matching on the renamed set $\rho$
and the pairs
$$
                    (y,h),(x,k),(i,t),(j,m),
$$
fixing $l,r,s$. In $F'$ insert $k$ immediately after $Zi$
and $h$ immediately after $Zj$, then replace the destinations
$i,j$ of old arrows by paths
$$
                V,s,x,t,l,r,i\qquad\text{and}\qquad U,j
$$
respectively. There is one extra pair $(m,y)$.
For example $F'(Zi)=k$, $F'(k)=\rho(Yi)$ and
$F'(V)=s$, $F'(s)=x$, $F'(x)=t$, $F'(t)=l$,
$F'(l)=r$, $F'(r)=i$. This proves the increments $7,3,1$.
For connectivity, in the $Z'$ cycle of $i$ the inserted site
$x$ connects by $Y'$ to $k$ in the cycle of $V$, and $y,h$
connect the cycles of $j,U$. The remaining new triple connects
via $t,i$. This proves the old coefficient connections survive.

Choose a spanning tree of the $Q$ cycles with edges $X$ pairs.
It exists since $\langle X,Q\rangle$ contains $Y,Z$.
Stretch all chosen pairs by operation 1, preserving the $Q$ cycles.
Then apply operation 2 to the middle pairs $i_1,j_1$ of these
stretches. The joins give one full clock because at each step
the tree edge joins different components of the preceding forest.
All $Z$ cycles still have length at most three by the private
positions above. In both operations simultaneous execution is
valid. The $Q$ paths in the stretch have disjoint interiors.
In the join the $Z$ insertions are at distinct old sources,
even if an old target is another source.

### 3. Padding any $Z$ two-cycle

At a site $p$ in this cycle insert $a,b,d,e$ in this order
immediately after $p$ in $Q$. Pair $a,e$ and fix $b,d$.
The row at $a$ gives $a_a=a_{Qp}$ in the first form of (1),
so the group is unchanged. In $Z$ insert $e$ after $p$ and
add the triple $(a,b,d)$. In $Y$ replace the site $A=Qp$
by $a$, add $(b,A)$ and fix $d,e$. This preserves connectivity
by the path through the added triple.

In $F$ insert $b,d$ in that order after $ZA$ and then $a$
immediately before $A$. Indeed before the $Z$ insertion of $e$,
$ZA$ goes to $b$, which goes to $d$, which goes to the former
$YA$ except when that target is $A$, now replaced by $a$.
The new singleton $e$ of $Y$ then inserted after $p$ in $Z$
subdivides one more product arrow. The increments are $3,1,0$.
Repeat once per two-cycle. This works at an $X$ singleton too.
The clock stays full and all $Z$ cycles have length one or three.

### 4. Replacing an $X$ fixed point by fourteen sites

Replace any fixed point of $X$ in $Q$ by the fourteen consecutive
positions $0,1,\ldots,13$, retaining the old point as 0.
Use the pairs
$$
             (0,13),(1,2),(3,12),(4,7),(5,9),(6,10),(8,11)
$$
in $X'$. Write $a,b,c,d,e,f,g$ for the seven values at the
listed first ends and $v$ for the value at the old successor
$A=Q0$. The first form of (1) gives
$$
   ba=v,\quad c=1,\quad dc=a^{-1},\quad ed=g,\quad
   fe=f^{-1},\quad d^{-1}f=g^{-1},\quad e^{-1}g=c^{-1}.
$$
Thus $g=e$, $d=a=1$, $f=e^{-1}$, then $f=e=g=1$ and $b=v$.
This is reversible, so the old site still has value one
and no condition on the old successor is introduced.

In $Z$ replace the old position 0 by 13 and add
$$
                   (0,2,12),(1),(3,7,11),(4,9,6),(5,10,8).
$$
In $Y$ keep the old pairs, replacing the singleton $A$ and
using the new sites in
$$
            (1,A),(2,3),(4,13),(5,8),(6,10),(7,11),(9,12).
$$
The first part of $F'$ is obtained from $F$ by these insertions
in order.

* Immediately after 0 insert $9,13$.
* Immediately before $Y0$ insert $4,10,8,6,12,3,7,2$.
* Immediately before $A$ insert 1.

This follows by the displayed cycles, e.g. $F'(0)=9$,
$F'(9)=13$, and $F'(4)=10$. The remaining sites 5 and 11
are singleton cycles of $F'$. The increments are $6,5,2$.
The old $Z$ position now represented by 13 connects to 0 via
$13,4,9,12,0$. All other new sites are connected to the old
sites by the displayed cycles. Apply to all fixed points,
including any consecutive ones. The resulting $X$ is perfect,
$Q$ full, and $Z^3=1$.

### 5. Removing every singleton of $Z$

A $Z$ singleton is a position $i$ with $Qi=Xi=j$.
In $Q$ replace this ordered pair of consecutive positions
by ten consecutive positions $0,\ldots,9$, retaining the two
old positions as $0,9$ respectively. Use the new pairs
$$
                   (0,9),(1,4),(2,6),(3,7),(5,8).
$$
With the values $a,b,c,d,e$ at their first ends, the last four
rows in (1) are
$$
             cb=e,\qquad dc=d^{-1},\qquad
             b^{-1}d=e^{-1},\qquad c^{-1}e=a^{-1}.
$$
They give $b=a^{-1}$, $d=b e^{-1}=c^{-1}$, hence $d=c=1$
and $e=b$. The outer row now gives $a_{Qj}=ba=1$, just the
old row. These substitutions are reversible.

In $Z$ replace the singleton 0 by
$$
                 (0,4,8),(1,6,3),(2,7,5).
$$
In $Y$ replace $(9,A)$, with $A=Qj$, by
$$
                 (1,A),(2,5),(3,7),(4,8),(6,9).
$$
Thus the former pair is replaced by the path $A,1,6,9$ and
the extra triples connect to old sites. The old $F$ cycles
gain the positions 4 after 0, 6 before $A$ and $1,7,5,3$
before 9, in that order. There are two extra singleton cycles
of $F'$ at 2 and 8. Indeed $F'(0)=4$, $F'(4)=Y'0$, while
$F'(Z9)=6$ and $F'(6)=A$. This is also valid when $A=0$.
The increments are $4,2,2$.

For more than two sites the pairs needing this operation are
disjoint, since $Q$ is full and cannot have a two-cycle.
Apply the operation to all of them. In size two apply the operation
first at one of the two sites, then at the remaining singleton.
The second round then uses a ten-site cycle. This gives the
claimed conclusion on every input.

## Readback and bounds

Supply the types of added names and chosen old endpoints by
a constant alphabet, undoing the five rounds in reverse.
In operations 5, 4 and 3 take first returns of $Q,X$ to the old
set and recompute $Y,Z$. In operation 2 first-return $Z$ and
restore $j=(Z')^{-1}X'Z'i$ on marked endpoints, retaining the
other old pairs. In operation 1 first-return $Q$ and restore
$j=X'(Q')^3 i$ on marked endpoints, retaining the other pairs.
Thus the cost of the inverse is at most exponential, including
when the spanning tree choice varies. One bit per site suffices to distinguish the
two rounds in the exceptional case.

From the [direct universal matching construction](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
we have $360N+f$ old names, $f$ fixed points of $X$,
$cQ=22N$ and $108N-f$ two-cycles in $Z$. The last count is
from nine bivalent nodes per set of thirty darts before the
$f$ insertions, each prolonging a different bivalent node.
Also $f=15N+2v-1$ for $v$ rank-zero residues by the
[order-four count](order-four-coefficients-on-the-full-clock-of-the-cubic-mother.md#disjoint-positions-on-the-initial-z-cycles). The number of joins is $s=22N-1$ and
the number of paddings is $d=108N-f+s$, since each stretch
adds three two-cycles and its join uses two. There are then
$f+3s+2d$ fixed points of $X$ and no singletons of $Z$.
Operation 4 creates one $Z$ singleton at each replacement.
Thus before and after operation 5 the numbers of sites are
$$
\begin{aligned}
  360N+f+17s+4d+13(f+3s+2d)&=5492N-16f-86,\\
  360N+f+17s+4d+21(f+3s+2d)&=8100N-24f-126=7740N-48v-102 .
\end{aligned}
$$
The inverse above and the single full clock comparison prove (2).

[Direct tests](verify_ternary_clock.py).
