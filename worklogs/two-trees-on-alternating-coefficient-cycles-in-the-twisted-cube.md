# Two trees on alternating coefficient cycles in the twisted cube

Use the [twisted cube in the flag mother](three-letter-square-root.md).
Fix transitive coefficients $Y,Z$ on $m=bf$ names with
$cY+cZ+c(Y^{-1}Z)=m+2$. Count $h$ with
$$
       h^3=YhZ,\qquad
       |\det(I+P_h+P_h^2-P_Z)|=2,\qquad (P_g x)_i=x_{gi}.
$$
The determinant condition is necessary for $G_h=C_2$.
Suppose $Y,Z,h$ preserve a system of $b$ blocks of size $f$.
Write $y,z,t$ for their permutations on blocks. Assume
$$
                  c(y^{-1}z)=1,\qquad t\text{ has a fixed site}.
$$
There is no upper bound on the lengths of the other cycles of
$t$, or on the orders of the transports inside the blocks.

We show that the coefficient cycles of $y,z$ split into two
alternating classes of $(b+1)/2$ cycles each. For each cycle
let $k_i=f-c(\pi_i)$ be the transposition length of the fibre
permutation given by its first return. Choose the class $\mathcal C$
with the smaller sum $k$ of these lengths, so $k\le f-1$. For
fixed system and $t$, the number of solutions is at most
$$
               f\prod_{i\in\mathcal C}\binom f{k_i}f^{k_i}
               \le f\binom{(b+1)f/2}{k} f^k .                    \tag{1}
$$
For $k=0$ the count sharpens to at most one.

Thus $k\log(2f)=O(m)$ gives an exponential bound, in particular
when $\log(2f)=O(b)$. Summing over block systems costs at most
$2^m$, since the translates of one block determine the system.
Summing over $t$ costs at most $C^b$ by the
[first orbit count at one return](two-orbit-counts-for-the-unrestricted-twisted-cube.md#first-count)
on the blocks. The result applies in particular when $t^4=1$,
by the [coefficient tree calculation](a-tree-of-coefficient-returns-for-imprimitive-twisted-cubes.md).
It extends the [alternating charge for involutions](alternating-coefficient-returns-in-the-twisted-cube.md)
and sharpens the [frame bound for four-cycles](one-frame-per-vertex-in-the-imprimitive-twisted-cube.md)
by paying only for the smaller class.

## Alternation on the block action

Use rightmost-first composition on block names. The determinant
on functions constant on blocks is $\pm2$. Indeed the
block-constant integer lattice is primitive and invariant, so
the determinant on it divides two and is even by row sums.
In particular the block matrix has binary nullity one. Also
$m,b,f$ are odd by [determinant parity](three-letter-square-root.md#checks-and-an-oddness-restriction).

We have $cy+cz=b+1$. The permutation inequality gives the
upper bound on the sum. If it were smaller, parity would give
$cy+cz+c(y^{-1}z)\le b$. Each cycle downstairs lifts to at
most $f$ cycles, contradicting the equality upstairs. In
particular
$$
       \sum_{\text{both classes}} k_i
           = f(b+1)-cY-cZ=f-2+c(Y^{-1}Z)\le 2(f-1).             \tag{2}
$$

Put $p=t^{-1}yt=t^2z^{-1}$. Use the joint orbits of $z,t^2$
as vertices, and join the two $t^2$ cycles of each even cycle
of $t$ by an edge between their vertices. The graph is connected
since $t,z$ generate a transitive action. If there are $e$ even
and $a$ odd cycles of $t$, and $q$ vertices, we have
$$
       b+1+2e+a=cp+cz+c(t^2)\le b+2q,\qquad q\le e+1 .
$$
Thus $a=1$ and the graph is a tree. Its unique odd cycle of
$t$ is the assumed fixed site, called the pin. Colour the
vertices alternately $\mathsf L,\mathsf R$, giving each site
the colour of its vertex. Both $z$ and $t^2$ preserve colour.
The permutation $t$ reverses colour away from the pin.

## Two matchings on the same cycles

For either choice of initial colour put
$$
   u i=\begin{cases}
        z i& i\in\mathsf L,\\
        zt^{-2}i& i\in\mathsf R .
       \end{cases}
$$
A left cycle is a $z$ cycle. Each right cycle maps under $t$
to a $y$ cycle with reversed order, since $y(tu i)=ti$ there.
These coefficient cycles form one alternating class. The opposite
colouring gives the complementary class.

On the cycles of $u$ build two graphs. Both use a matching of
all sites except the pin. An edge joins the cycles containing
its two sites. The matchings are
$$
 \begin{array}{lll}
     \text{forward}&i\longleftrightarrow t^3 i
         & (i\in\mathsf L,\ i\ne\text{pin}),\\
     \text{reverse}&i\longleftrightarrow t^{-1}i
         & (i\in\mathsf L,\ i\ne\text{pin}).
 \end{array}                                                     \tag{3}
$$
Each has $(b-1)/2$ edges. They coincide for $t^4=1$.

Both graphs are connected. For the proof write the binary
block rows with variables $x_i$. Index the left rows as usual,
but move the row at $j\in\mathsf R$ to slot $k=t^2 j$.
They read
$$
 \begin{array}{lll}
      x_i+x_{ui}=x_{ti}+x_{t^2 i} & (i\in\mathsf L),\\
      x_k+x_{uk}=x_j+x_{tj} & (k\in\mathsf R,\ j=t^{-2}k).
 \end{array}                                                     \tag{4}
$$
The right sides agree on the two ends of each forward edge,
and the one at the pin vanishes. Thus summing the rows on a
forward component gives zero. The left nullity forces connectivity.
For the reverse graph, let $x$ be constant on each component.
The left sides vanish since $x$ is constant on $u$ cycles.
For every right $j$ we have $x_j=x_{tj}$ by the reverse
matching, also true at the pin. Hence the right sides vanish
as well. The right nullity forces connectivity.

We obtain $cu\le (b+1)/2$ in either colouring. The two cycle
counts sum to $cy+cz=b+1$, so both are equalities. Thus both
graphs are trees, in both colourings. Use the colouring giving
the chosen class in (1). Root both trees at the cycle of the pin.

## Coefficient coordinates

Use traversal order on fibre permutations, $vAB=(vA)B$.
Write $X_i$ for the unknown transport of $h$ at $i$, $L_i$
for the transport of $Z$ there and $R_i$ for the transport of
$Y$ at $tzi$. The equations are
$$
                  L_i X_{zi}R_i=X_i X_{ti} X_{t^2i}.             \tag{5}
$$
Let $X$ denote the transport at the pin.

In each $u$ cycle distinguish the slot on the edge to its
parent in the **forward** tree, using the pin at the root.
Omit one arrow from each coefficient cycle. For the chosen class
omit the following arrows.

* At a left cycle with distinguished slot $i$, omit the arrow
  with transport $L_i$.
* At a right cycle with distinguished slot $k$, put $j=t^{-2}k$
  and omit the arrow with transport $R_j$. It goes from $tu k$
  to $tk$.

For the other class omit any one arrow per cycle. These choices
are known before seeing any fibre solution. The remaining arrows
are connected since removing one arrow per cycle preserves
connectivity. They number $2b-(b+1)=b-1$, so form a tree.
Choose fibre coordinates by transport on this tree, making
every retained coefficient identity. The omitted arrows carry
conjugates of the corresponding first returns.

## Computing paired products on the forward tree

Introduce one unknown per slot, with the pin carrying $X^2$.
On the two colours write
$$
 \begin{array}{lll}
    S_i=X_{ti}X_{t^2i},&
    X_i S_i=L_i X_{ui} R_i & (i\in\mathsf L),\\
    P_j=X_j X_{tj},&
    P_j X_k=L_j X_{uk} R_j & (k\in\mathsf R,\ j=t^{-2}k).
 \end{array}                                                     \tag{6}
$$
These are exactly (5). On a forward edge the two unknowns are
the same product, $S_i=P_{ti}$ at slots $i,t^3i$ respectively.

Process the forward tree from its leaves. At a cycle all
products are known except at the distinguished slot.

* At a left cycle with distinguished $i$, the other rows give
  $X_s=X_{us}R_s S_s^{-1}$ for $s\ne i$ in the cycle.
  Thus $X_{ui}=X_i B$ for a known $B$. Specify the conjugate
  $X_i^{-1} L_i X_i$ to obtain
  $$
                  S_i=(X_i^{-1} L_i X_i) B R_i .
  $$
* At a right cycle with distinguished $k$, the other rows give
  $X_s=P_r^{-1}L_r X_{us}$ with $r=t^{-2}s$, $s\ne k$.
  Thus $X_{uk}=A X_k$ for a known $A$. At $j=t^{-2}k$
  specify $X_k R_j X_k^{-1}$ to obtain
  $$
                  P_j=L_j A (X_k R_j X_k^{-1}).
  $$

Hence all products including $Q=X^2$ are known. Each specified
permutation of length $k_i$ costs at most $\binom f{k_i} f^{k_i}$
choices by inserting points into cycles in increasing order.
Exactly $k_i$ insertions specify a predecessor, while the others
start new cycles.

## Separating the factors on the reverse tree

Put $W=X$ for a left pin and $W=X^{-1}$ for a right pin.
There are known permutations $C_i$ such that
$$
       X_i=W C_i\quad (i\in\mathsf L),\qquad
       X_i=C_i W^{-1}\quad(i\in\mathsf R).                       \tag{7}
$$
To prove this start at the pin with $C=1$. Within each cycle,
the nondistinguished rows used above give (7) at all its slots
from any one of them. Indeed they connect the whole cycle
by a path, acting by right multiplication in a left cycle and
left multiplication in a right cycle.

Across a reverse edge joining $i\in\mathsf L$ to $j=t^{-1}i$
we know
$$
                    P_j=X_j X_i=C_j C_i.
$$
Thus either end gives the other. This propagates (7) along
the whole reverse tree. The distinguished slot for a cycle may
differ from the slot by which this tree reaches it.

Let $\mathcal A$ be the list of omitted coefficients in the
chosen class. The code gives $W^{-1} A W$ for each $A\in\mathcal A$.
For a left slot $i$ the sent conjugate was
$C_i^{-1}(W^{-1} L_i W)C_i$. For a right slot $k$ it was
$C_k(W^{-1}R_j W)C_k^{-1}$. We also know $W^2$ from $Q$.

## Determining the last permutation

We claim $\langle W,\mathcal A\rangle$ is transitive. Attach
one binary label per source to a fibre permutation, adding labels
along successive images under multiplication. Call a permutation
bare when its labels vanish. Take any binary function $p$
invariant under $W$ and all of $\mathcal A$. Give $W$ labels
$p$, leaving the $C_i$ and all coefficients bare. The square
of the resulting labelled $W$ is bare by invariance under $W$.
All conjugates $W^{-1} A W$ for $A\in\mathcal A$ are bare by
invariance under $\mathcal A$.

Define the labelled $X_i$ by (7). Each product in (6) stays
bare by cancellation across the two colours, and at the pin
by the square condition. For a left row cancel the initial $W$
in $X_i S_i=L_i X_{ui}R_i$ to obtain
$$
                   C_i S_i=(W^{-1}L_i W) C_{ui}R_i .
$$
In a right row cancel the final $W^{-1}$ to obtain
$$
                   P_j C_k=L_j C_{uk}(W^{-1}R_j W).
$$
These are bare numerical identities, as $L_i$ in a left row
and $R_j$ in a right row are each identity or in $\mathcal A$.
Thus the labelled equations hold. The labels of the $X_i$
give a vector in the original binary kernel, since the labels
in (5) equate the one at the $Z$ image with the sum of three
successive $h$ labels. At the pin they recover $p$, also when
$X=W^{-1}$ by $W$ invariance. The binary nullity is one,
forcing $p$ constant. This proves transitivity. In particular
$cX\le k+1$, since $k$ transpositions join at most $k$ orbits.

As in [Schreier decoding for the involution case](alternating-coefficient-returns-in-the-twisted-cube.md#the-conjugates-determine-a-transitive-subgroup),
the known subgroup
$$
        J=\langle W^2,\mathcal A, W^{-1}\mathcal A W\rangle
$$
is normal of index at most two in $\langle W,\mathcal A\rangle$.
Its orbits have equal size and number at most two. Odd $f$
forces transitivity. Conjugation by $W$ is known on each generator,
including the second conjugates by use of $W^2$. Hence one
image under $W$ determines all others by following Schreier
edges. This proves (1).

If $k=0$, $W$ and its square are full odd cycles. Thus the
only possible root is $W=(W^2)^{(f+1)/2}$. In this case the
noncommutative group test can also be read off before imposing
the determinant. Indeed work in arbitrary group labels with
multiplication in traversal order. Use the forward elimination
with the coefficients bare. Since all charged coefficients
are identity, every successive product in (6) must be bare,
including $X^2$. The reverse propagation forces (7) with the
$C_i$ bare. Conversely (7) solves all the labelled equations
whenever $W^2$ is bare. Thus the presentation reduces to a
label $a(v)$ per fibre site with $a(v)a(vW)=1$. It is the
free product of one $C_2$ per odd cycle of $W$ and one infinite
cyclic group per even cycle. This gives $C_2$ exactly for a
single odd cycle.

[Checks of both trees, both charges, reconstruction and labels](verify_two_cube_trees.py)
