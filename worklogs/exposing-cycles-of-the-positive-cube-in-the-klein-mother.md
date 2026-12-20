# Exposing cycles of the positive cube in the Klein mother

Use the [positive cube](a-positive-cube-equation-in-the-klein-mother.md)
$D=W^2 C W$ on $n$ sites, with the pair $C,D$ transitive and
$c(C)+c(D)+c(CD)=n+2$. The unknown labels on the arrows of $W$
are tested by requiring bare $C,D$ in this equation. Equivalently
use $z_{W i}$ on the arrow starting at $i$ and impose
$$
                     z_{C^{-1}i} z_{W i} z_{W^2 i}=1.           \tag{1}
$$
Products of permutations act rightmost first, and labels multiply
in traversal order.

Here one may keep the internal actions of $W$ and the unexposed
$C$ cycles fixed, and vary a permutation on just the exposed sites.
The resulting smaller test works for arbitrary $W$, including
cycles of length greater than three.

## Internal data and two sets of ports

Choose a nonempty set $X$ of $s$ sites. Start with $W$ and $C_0$
on all $n$ sites, with $C_0$ fixing $X$ pointwise. Put
$$
   D_0=W^2 C_0 W,\qquad Y=W^{-1}X,\qquad
   \lambda:X\longrightarrow Y,\quad \lambda x=W^{-1}x.
$$
Write $R|_B$ for the first return of a permutation $R$ to $B$,
skipping all other sites. Define
$$
       \delta=\lambda^{-1}(D_0|_Y)\lambda,\qquad
       D_* = D_0\lambda\delta^{-1}\lambda^{-1}.
$$
In a product on the whole set extend each permutation transported
to $Y$ by the identity off $Y$, and similarly for $X$. Thus
$D_*|_Y=1$. Each $D_*$ cycle meeting $Y$ consists of just one
marked site and an interval of unmarked sites, possibly empty.
In general $D_0$ does **not** fix $Y$. Even a cycle with just
one mark can contain unmarked sites.

The unknown is $P\in S_X$. Make the two rotations
$$
       C=C_0 P,\qquad
       D=D_*\lambda(\delta P)\lambda^{-1}
        =D_0\lambda P\lambda^{-1}.                             \tag{2}
$$
These identities give $D=W^2 C W$ directly. Conversely, in any
positive cube take $X$ to be a union of cycles of $C$, set
$P=C|_X$ and $C_0=C P^{-1}$. Then (2) and all the definitions
follow, in particular $D_* =D(D|_Y)^{-1}$.

## Permutation test on $2s$ ports

Use the components of $C_0,D_*$, say $u$ in number. In each the
pair must be plane, and each component must have a mark in
$X$ or $Y$. To see necessity, split the chosen $C$ cycles into
singletons and the marked $D$ cycles into the indicated intervals.
Each split divides a rotation vertex along consecutive sectors
and preserves plane equality on components. In cycle language,
one transposition splits the vertex and changes the face count by
one in either direction. If the graph stays connected, the cycle
inequality forces the face count to decrease. If the graph splits,
the original sectors on the two sides lie in the two resulting
components and joining them back merges two different returns.
An unmarked component could never be joined.

For the face returns use the two copies of the sites immediately
before a $C_0$ step and immediately before a $D_*$ step. Step
alternately from one copy to the other by the indicated permutation.
The cycles of this action correspond to the cycles of $C_0 D_*$.
Mark the first copy at $x\in X$ and the second copy at
$\lambda x\in Y$, indexing both by $x$. This also works when
$X,Y$ overlap. Denote the first return to these $2s$ marks by
$\sigma$. Use $B=P\oplus(\delta P)$ on the two sets of marks.

The complete numerical test after the internal checks is:

* On the $u$ components, join the components of marks in the same
  $B$ cycle. The resulting graph must be connected.
* Require
  $$
         c(P)+c(\delta P)+c(\sigma B)
                     =2s+2-2u+c(\sigma).                       \tag{3}
  $$

Indeed, each change in (2) merges precisely the indicated rotation
cycles. The face permutation now first jumps by $B$ at a mark and
then takes the old steps to the next mark. Thus its count changes
by $c(\sigma B)-c(\sigma)$. The two vertex counts change by
$c(P)-s$ and $c(\delta P)-s$. The original sum was $n+2u$.
This proves both directions.

## Nonabelian test with only $s$ new relations

Form a fixed group $G_0$ with all $n$ letters and rows (1) for
$i\notin X$, using $C_0$. For each port store two words in $G_0$,
$$
                b_i=z_i,\qquad a_i=(z_{W i}z_{W^2 i})^{-1}.
$$
Then the **exact group**, for any chosen $P$, is
$$
               G(P)=G_0/\langle\!\langle
                        b_i a_{P i}^{-1}:i\in X
                                   \rangle\!\rangle.            \tag{4}
$$
These are exactly the missing rows of (1) at the sites $P i$.
In particular one can simplify $G_0$ independently on each orbit
of $C_0,W$, carrying the two lists of words through the
substitutions. The
[nine-site calculation](a-positive-cube-equation-in-the-klein-mother.md#two-independent-labels-in-nine-sites)
has $a_i=b_i$ for both its exposed sites. In the general test
there need be no such equality.

## Counting in either direction

At fixed internal data count the $P$ passing the numerical test
with $|G(P)|=h$, modulo automorphisms of $C_0,W$ preserving
$X$ setwise. Write this count as $N_h$. It is exactly the number
of isomorphism classes of resulting triples $C,D,W$ with the set
$X$ marked. Indeed from such a marked triple one recovers the
internal data and $P$ by (2). Forgetting $X$ costs at most $2^n$.
Transitive plane pairs $C,D$ have at most $K^n$ classes for an
absolute $K$, for instance by the tree contour encoding. Thus
the positive cube estimate gives
$$
    N_h\le (2K)^n\,48(8n)^2(384nh)^{\lfloor\log_2 h\rfloor}
                                  S_{16nh}.                    \tag{5}
$$
If $C_0,W$ are transitive, one image determines a possible
automorphism, so the unquotiented count costs at most a further
factor $n$. With repeated identical components their permutations
must be accounted for in $N_h$.

In the reverse direction one may start with the actual numbered
$C,D$, mark $X,Y$, and solve for the correspondence $\lambda$.
Then $P=C|_X$ and
$$
          \delta=\lambda^{-1}(D|_Y)\lambda P^{-1},
          \qquad D_0=D\lambda P^{-1}\lambda^{-1}.               \tag{6}
$$
To attach prescribed internal components, require their
$C_0,D_0$ actions and port correspondence to agree with these
data. The group check is still (4).

## What the correspondence determines

Let $u_i$ be arbitrary numbers constant on $C_0,D_*$ orbits.
A necessary test for a finite group in (4) is that every solution of
$$
           u_{\lambda\delta P i}-u_{\lambda i}=u_{P i}-u_i,
                               \qquad i\in X                  \tag{7}
$$
be constant on $W$ cycles. Indeed assign the arrow $i\to W i$
the gradient $u_{W i}-u_i$. The label on $W^2 C W$ starting at
$j$ is
$$
                u_{W j}-u_j+u_{D j}-u_{C W j}.
$$
It vanishes automatically off $Y$ and gives (7) on $Y$.
A nonzero assignment over the rationals gives infinite image.

In particular, take the components of $C_0,D_0$ and join the
components containing $i$ and $\lambda i$ for every $i\in X$.
The resulting components are **exactly** the orbits of $C_0,W$.
All links stay in such an orbit. Conversely assign distinct
values to the resulting components. This satisfies (7) since
$D_0$ joins the $D_*$ cycles of $\lambda i,\lambda\delta i$.
Finiteness then forces constancy on $W$ cycles.

Consequently once (6) is known a family of internal components
with at most exponentially many rooted marked types per size
costs at most exponentially many choices for $W$. In each joined
component choose the rooted type at the least site. Propagate its
identification along $C_0,D_0$ and the prescribed port links in
either direction. This determines the entire identification by
the connectivity just proved. In particular this applies to a
fixed finite collection of internal pieces. When $\delta=1$
one image per $P$ cycle determines $\lambda$ by (6). This holds,
for instance, when $W^3$ fixes $X$ pointwise. With arbitrary
$\delta$ one instead needs to handle the marked $D$ returns in
(6).

## One port of each kind per component

Suppose each split component has one port of each kind and they
lie on a common face. Number the components by the first ports
$x$, and let $R x$ be the component containing $\lambda x$.
Here $R$ is a permutation of the $s$ components. The second
rotation on these names is
$$
                            Q=R\delta P R^{-1}.
$$
The numerical test is precisely transitivity and plane equality
for $P,Q$. Indeed $u=s$, $\sigma$ consists of the $s$ port pairs,
and $c(\sigma B)=c(PQ)$. The necessary gradient test is now
$$
                 u_{Q R i}-u_{R i}=u_{P i}-u_i .
$$

For example, suppose $P,Q$ are both full and the internal data
$C_0,W$ are transitive. Plane equality gives $Q=P^{-1}$, so
$(P R^{-1})^2=\delta^{-1}R^{-2}$. Even though a square root can
pair equal cycles arbitrarily, no such pairing survives here.
Put $v_i=u_{P i}-u_i$. The test reads
$v_{P^{-1}R i}=-v_i$. On any even cycle of $P^{-1}R$, alternating
nonzero values with zero elsewhere sum to zero. Hence they are
differences of some $u$ since $P$ is full. This violates the
test by transitivity of $C_0,W$. Thus $P^{-1}R$ has only odd
cycles, as does $P R^{-1}$ by conjugation and inversion. A square
root with only odd cycles is unique if it exists, since it
restricts on each cycle of its square to the inverse power of
two modulo that cycle length. This gives at most one $P$.

[Checks of the cuts, first returns, groups and recoveries](verify_exposed_klein_cycles.py)
