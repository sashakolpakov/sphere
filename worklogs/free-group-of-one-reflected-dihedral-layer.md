# The free group of one reflected dihedral layer

Fix one odd bit triple in the
[dihedral construction](dihedral-tables-with-six-hamilton-families.md).
Use just its $K,M$ triangles and the
[three reflected turns](three-reflected-turns-in-a-dihedral-face.md),
including all cyclic supplementary components on $AB$. For the
matched phases specified below, the pinned group is free of rank
$$
                            g=(n-1)(n-2)/2 .
$$
In particular the extra walks have binary rank $g$ modulo the old
relations of the layer, for every allowed variable offset. The four
layers of the full problem share the $L$ equations. One must still
impose these equations to test the whole group.

## Setting and phases

Use the $n^2$ addresses $\Omega=H^2$ of the $K$ triangles. In each
$M$ triangle write $t,Rt,St$ for the addresses of the $AB,AC,BC$
edges, respectively. Thus if $f$ in (1) of the dihedral construction
gives the $AB$ address, then $R=f_{\rm flip\ B}f^{-1}$ and
$S=f_{\rm flip\ A}f^{-1}$. Set $D=SR^{-1}$. The three permutations
are full cycles on the lines at the respective vertices. Write $E$
for the reflection $(x,y)\mapsto(y,x)$ at bit-zero $C$, and
$(x,y)\mapsto(-y,-x)$ at bit-one $C$. Then
$$
                       ERE=S,\qquad EDE=D^{-1}.                  \tag{1}
$$
For clarity, in the order $00,01,10,11$ of the bits at $A,B$ the pairs
$(R,S)$ are
$$
        (r,c),\quad(r^{-1},c'),\quad(r',c^{-1}),\quad
        ((r')^{-1},(c')^{-1}).
$$
In the first and last pair the negative swap exchanges the two
movements, by $h(-y,-x)=h(x,y)$ and
$h(y-h,x+h)=h(x,y)$. For the middle pairs the ordinary swap carries
the move $(x,y-h)\to(x,y)$ to
$(y-h,x)\to(y,x)$, a $c'$ move by $h(-y,-x)=h(x,y)$
together with the sign replacements in (2) of the dihedral
construction. Equivalently the required offsets for those two
moves are $h(x,y)$ and $h(y-h,x+h)$.

Choose an arbitrary reflection $X$ on every $R$ line. This allows
a different phase on every line, since any reflection of a cyclic
order differs from another by a rotation. Put
$$
       Y=EXE,\qquad F=R^{-1}X,\qquad G=S^{-1}Y=EFE .
$$
All four maps are involutions. The main turns go from $AB$ to $AC$
by $X$, from $AC$ to $BC$ by $E$, and from $BC$ to $AB$ by $Y$.
Their product is $E$. Hence the main walks consist of $n$ triangles
and $(n^2-n)/2$ hexagons. The two supplementary families on $AB$
use $X,Y$ and $F,G$, respectively. This is the local reflection
construction, since moving from $AB$ through the old $M$ turn to
$AC$ increments its local index by one. Its inverse gives the
index correction in $F$, and similarly for $G$.

## From triangle labels to involution labels

Use ordinary group labels multiplied in traversal order. The three
edges of each $K$ triangle are differences of three potentials.
For a turn at a vertex of class $A$ from address $i$ to address $j$
let $a(i,j)$ denote the corresponding product of the potential
at $i$ and the inverse at $j$. Use $b,c$ for the other classes.
Such products are only used on single vertex lines. Conversely
one can prescribe their values on any tree per line, with inverse
values on reversed edges. Right multiplication of the potentials
at the vertex is a change of original coordinates. Left multiplication
at an address acts as a change of coordinates there. These latter
changes are the only gauges left on the turn products.

Write
$$
       u_i=a(i,Ri),\quad v_i=b(i,Si),\quad w_i=c(i,Di).
$$
The $M$ equations say $w_{Ri}=u_i^{-1}v_i$. Each family of products
has identity monodromy on its lines. Conversely these conditions
give exactly the old triangles. Their binary nullity is
$n^2-3n+2=2g$: the original graph has $3n^2$ edges and $3n$
vertices and the $2n^2$ triangles have just one binary dependence.
Indeed an edge occurs in two triangles and their incidence graph
is connected since $R,S$ move along entire rows and columns.

An arrow label for an involution is always inverse at its two ends
and one at a fixed point. The nonfixed $X,F$ pairs give a tree on
each $R$ line, since $XF=R$ and each reflection has $(n-1)/2$
pairs. Similarly use $Y,G$ for $S$. Put
$$
 \chi_i=a(i,Xi),\quad f_i=a(i,Fi),\qquad
 \eta_i=b(i,Yi),\quad g_i=b(i,Gi).
$$
Then $u_i=f_i\chi_{Fi}$ and $v_i=g_i\eta_{Gi}$. For $C$ take the
$E$ labels $\epsilon_i=c(i,Ei)$. The other required $C$ condition
is exactly that
$$
                   e_i=u_i\epsilon_{Ri}v_{Ei}^{-1}                \tag{2}
$$
also be involution labels for $E$.

Here is the two-way verification of (2). On the $C$ lines use
the two reflections $E,DE$, which again give trees. The desired
second set of labels is $j_{Et}=\epsilon_t^{-1}w_t$, so that the
two steps from $t$ via $Et$ to $Dt$ give $w_t$. At $t=Ri$ this is
$$
                         j_{ERi}=\epsilon_{Ri}^{-1}u_i^{-1}v_i.
$$
The opposite end is $Si=ER(Ei)$ by (1). Thus the test
$j_{ERi}j_{ER(Ei)}=1$ is exactly $e_i e_{Ei}=1$ up to cyclic
shift and inversion. The fixed case $Ei=i$ gives $j_{ERi}=1$
exactly when $e_i=1$. This proves both necessity and sufficiency.

## Two separate calculations after the main walks

The three main turns from $i$ to $Ei$ have product
$$
                 \gamma_i=\chi_i\epsilon_{Xi}\eta_{EXi}.
$$
Their walk relations say precisely that $\gamma$ is a third set
of involution labels for $E$. Substitution in (2) gives
$$
                         e_i=f_i\gamma_{Fi}g_{EFi}.
$$
Use the coordinate changes at addresses to set $\gamma_i=1$ on
all $E$ pairs. The remaining changes are common on each $E$ orbit.

In this gauge there are two copies of the following calculation.
Use $(P,Q,a,b,d)=(X,Y,\chi,\eta,\epsilon)$ for the first and
$(F,G,f,g,e)$ for the second. In both cases $Q=EPE$ and
$$
       b_{Ei}=d_i^{-1}a_i,\qquad
       d_{Pi}=a_i^{-1}d_i^{-1}a_i,\qquad
       d_{Ei}=d_i^{-1}.                                         \tag{3}
$$
The letters $a,b,d$ label $P,Q,E$ respectively, so $d_i=1$ if
$Pi=i$ or $Ei=i$. To see (3) for the first case, use the main
equation at $Xi$ and then at $i$. For the second use the displayed
formula for $e_i$ and its counterpart at $Fi$. Conversely (3)
and the fixed-point conditions are exactly the two formulas, with
the inverse conditions on $a,b,d$. The remaining supplementary
relations are the alternating $P,Q$ cycles in each copy.

Form the graph on the $E$ orbits with an edge for every nonfixed
$P$ pair. Before identifying $E$ pairs, the components for $P,E$
are paths and alternating cycles, allowing parallel edges. On paths
the fixed-point rule at an endpoint and (3) give $d_i=1$ throughout.
Then every $b$ edge reads the same as the corresponding $a$ edge
after identification. Any supplementary closed word on this path
is trivial by cancellation on a tree.

Consider a cycle with $k$ edges of each kind. Denote it by
$$
         p_i \ \xrightarrow{P}\ q_i \
               \xrightarrow{E}\ p_{i+1},\qquad i\bmod k.
$$
Write $x_i=a_{p_i}$, $z=x_0\cdots x_{k-1}$ and $d=d_{p_0}$.
Equations (3) express every $d_{p_i}$ by transporting $d$ along
the $x$ edges. The sole consistency condition is $zd=dz$. Each
two-step $P,Q$ path from $p_i$ goes to $p_{i+2}$, with label
$$
                  x_i\, d_{p_{i+1}}^{-1}x_{i+1}.
$$
These are cyclic components of the supplementary graph since
there are no fixed points here. For even $k$ the two cycles both
give $z=d^{k/2}$ after transport to $p_0$. For odd $k$ the single
cycle gives $z^2=d^k$. The reverse readings give inverse equations.
This calculation includes $k=2$, which produces two digons.

Trade the last $x$ on the cycle for $z$. For even $k$ only the
free letter $d$ remains in place of $z$. For odd $k$ the commuting
pair with $z^2=d^k$ likewise gives a single free letter $w$:
$z=w^k,\ d=w^2$, with inverse $w=z d^{-(k-1)/2}$. These changes
preserve the coordinate rule at $p_0$ because $z,d$ are both
loops there. In particular all these operations work with the
other copy present, without making a separate gauge choice on any
cycle.

## Final count of free generators

On the $E$ orbits keep the edges of both copies. Replace one edge
on each single-copy cycle by the new loop at its chosen starting
point. The resulting graph is connected since $X,F$ move along
rows and $E$ interchanges row and column directions. The cycle
replacements preserve connectivity. There are $n(n-1)$ edges
and $(n^2+n)/2$ vertices. The remaining coordinate freedom pins
a spanning tree, giving free rank
$$
                    n(n-1)-(n^2+n)/2+1=g .
$$
All product transformations were reversible. In particular the
rank gain $2g-g$ is an equality over the integers and over every
prime field. Independence across different odd bit triples after
imposing the $L$ equations is a further requirement.

The [checker](verify_free_reflected_layer.py) builds the original
binary rows for individual layers, including independently shifted
row reflections, and checks the cycle substitutions using labels
in the symmetric group on seven letters.
