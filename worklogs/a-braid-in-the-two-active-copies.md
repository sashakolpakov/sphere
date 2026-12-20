# A braid in the two active copies

In the [two active copies](two-active-copies-in-the-antipodal-extension.md)
there are $\exp(\Omega(m\log m))$ numerical actions on $12m$ names
along an infinite sequence, even with both permutations of cube
one and the two prefixes fixed in a full order. We give such a
family and an exact source of characters in it. The subfamily
with zero rational character dimension has at most exponential
count.

## The coefficients

Use three layers $a_i,b_i,c_i$ with $i$ in a set of size $m$.
These are the $n=3m$ names before taking the four copies in
the cited note. Write products rightmost first. Let $\sigma$
be a full cycle and take the following permutations:
$$
\begin{array}{c|ccc}
 & a_i & b_i & c_i\\ \hline
 L & c_{\sigma^{-1}i}&a_{\sigma i}&b_{\sigma i}\\
 T & b_{\pi i} & c_{\pi i} & a_{\pi^{-2}i}
\end{array}
$$
Let $v$ pair $a_i,b_i$ and $u$ pair $b_i,c_i$, with remaining
sites fixed. Both are noncrossing in the full $L$ order, as
the two intervening slots are respectively $c_{\sigma^{-1}i}$
and $a_{\sigma i}$. Set $f=L u$, $g=v L^{-1}$ and $\tau=T L^{-1}$.
Here $T^3=1$ and $T v T^{-1}=u$. Hence the numerical equation of
the two active copies is just $\tau^3=1$. Indeed
$$
   \tau(a_i)=c_{\pi\sigma^{-1}i},\quad
   \tau(c_i)=b_{\pi\sigma i},\quad
   \tau(b_i)=a_{\pi^{-2}\sigma^{-1}i}.
$$
It follows that $\tau^3=1$ is equivalent to
$$
         \pi\sigma\pi=\sigma\pi^2\sigma .
$$

Set $y=\sigma\pi$, $x=\pi\sigma=\pi y\pi^{-1}$. The last
identity is $\pi y=y x$, equivalently
$\pi y\pi=y\pi y$. Thus with
$$
               S=\pi y,\qquad R=\pi y\pi=y\pi y,
$$
we have $R^2=S^3$. This common permutation commutes with both
$R,S$, hence with $\pi=S^{-1}R$, $y=R S^{-1}$ and
$\sigma=y\pi^{-1}$. It is a power of the full $\sigma$.
But $R$ interchanges $\pi,y$ by conjugation and so inverts
$\sigma$. Since $\pi$ and $y$ are conjugate, $\sigma$ is even
and $m$ is odd. Thus that power must be the identity. In
particular $R$ is a reflection of $\sigma$ with one fixed point,
and
$$
                 \sigma=R S^{-1} R S.
$$
Conversely any $R^2=S^3=1$ giving this full cycle determines a
solution by $\pi=S^{-1}R$, $y=R S^{-1}$.

## A factorial supply of numerical solutions

In this construction write $m=2n+1$, reusing $n$ locally. Use the names $0,\pm1,\ldots,\pm n$, with $R$ reversing
sign. On $0,1,\ldots,n$ choose $P,Q$ with $P^3=Q^3=1$,
$Q0=0$, and $P^{-1}Q$ full. Take $S=P$ on the nonnegative
names and $S(-i)=-Q i$ on the negative names. The graph of
$R$ and $S^{-1}RS$ is a single path. Indeed suppressing the
negative names gives the steps from $i$ to $P^{-1}Q i$ for
$1\le i\le n$, leaving out only the step from zero. The product
of the two matchings is a full cycle since it walks every other
site of the path in each direction.

Here is a construction of $P,Q$ for $n+1=3r+4$ and odd $r\ge3$.
Start with a bipartite cycle on $2r$ vertices and join its first
$r$ consecutive vertices to the other $r$ by any matching
respecting the bipartition. There are
$\lfloor r/2\rfloor!\lceil r/2\rceil!$ choices. Keep parallel
edges. The first half-path of $r-1$ edges and the matching
form a spanning tree. The unused edges form one even path
of length $r+1$. Replace an edge of the tree by a path of
length three and attach a new leaf to each new internal vertex.
Use the enlarged tree. The graph now has $3r+4$ edges and
every degree is one or three.

Choose rotations giving one circuit under crossing an edge
and taking the next end. Start with the tree, which has one
circuit for any rotations by deleting leaves. Insert the unused
path in consecutive pairs of edges. The first edge of a pair
splits the sole circuit. At the middle vertex of the pair the
two sides of the inserted end lie on the two distinct circuits.
Choose the corner for the far end of the second edge and insert
its other end on the opposite circuit at the middle vertex.
This joins the two circuits again. Take the rotations on the
two classes of vertices as $P^{-1},Q$ on the edge names. The
single circuit means $P^{-1}Q$ is full. Number the edge incident
to the leaf on the $Q$ side by zero.

Up to simultaneous renaming of $P,Q$ this loses at most an
exponential factor. Mark the inserted edges, the original
half-path and the remaining cycle edges, then choose an origin
and direction to read the matching. From $R,S$ it costs only
a choice of signs on the $R$ pairs to recover $P,Q$ up to
renaming. From the three layers one can read $\pi,\sigma$ by
marking the layers and using $u,v$ to identify them. Thus the
same factorial order survives simultaneous renaming. Since
$\sigma$ is full, all these examples can also use a single
prescribed numerical order for $\sigma$, giving fixed $L,u,v$.

## A character for every independent incidence defect

Use the rational test (6) of the two active copies. Its
$u$-invariant variables have the form $(a'_i,b'_i,b'_i)$
on the three layers. The $T$ sums determine
$$
                    a'_i=-b'_{\pi i}-b'_{\pi^2 i}.
$$
Write $h_i=b'_{\pi i}$. From the displayed $\tau$ cycles the
$\tau$ sums are then precisely
$$
                h_i+h_{\pi i}=h_{\sigma^{-1}i}
                                    +h_{\sigma\pi\sigma^{-1}i}.
$$
Here $\pi^{-1} x=y\pi^{-1}$ was used for the last term.
Replacing $i$ by $y i$ gives
$$
                h_{y i}+h_{S i}=h_{\pi i}+h_{R S R i},          \tag{1}
$$
since $\sigma^{-1}y=\pi$ and $y\pi=R S R$.
For the remaining sums $u=u^{-1}$, and $u\tau$ acts on $c$
by $x$. Thus the $c$ rows are the $y$ sums of $h$. Its other
rows follow from these and the $\tau$ sums. Indeed from each
$\tau$ triple $(a_i,c_j,b_{xj})$ the $u\tau$ step skips
the $c$ visit, going from $a_i$ to $b_j$. Following the $b$
steps back to $a$ therefore groups the triples by the $x$
cycles of $j$. Summing the triples in one group and removing
its $c$ sum gives that remaining row.

It suffices to take $h$ invariant under $R$, with zero sums
on the $S$ and $y$ cycles. Equation (1) holds because the
left side becomes $h_{S^{-1}i}+h_{S i}=-h_i$ and the right
side becomes $h_{S^{-1}Ri}+h_{S Ri}=-h_{Ri}$.
This includes fixed points. Thus for every choice of signs
and lengths in the extension,
$$
          b_1\ \ge\ c(R)-c(S)-c(y)+1
                \ =\ m+2-c(R)-c(S)-c(y).
$$
The one dependency is the common total of the two sets of sums,
and $2c(R)=m+1$. The right side is the permutation defect of
the transitive pair $R,S^{-1}$. Consequently zero rational
character dimension forces a plane pair. The
[rooted plane pair count](character-defects-in-three-block-actions-of-the-commuting-mother.md#counting-when-the-defects-are-small)
gives an exponential bound on the numerical choices in this family.

## An integral obstruction

In fact if $d$ divides every $y$ cycle length, the group in
(4) of the two active copies maps **onto** $\mathbb Z/d$ for
every choice of signs and lengths. In particular when $x$ is
full we can take $d=m$. Take $h_i=1$, so $p=(-2,1,1)$ on the
layers. The $T,\tau$ sums vanish on triples, and the $u\tau$
sums vanish by the grouping above. Set $z_i=p_{\tau i}$.
These give (5) in the cited note by direct substitution, using
only the sufficient direction of (6).

For clarity, the lift of (5) here works without dividing by
cycle lengths. In the notation of the
[window calculation](antipodal-powers-and-the-klein-four-action.md#the-general-character-calculation)
write $Y$ for the window vector, with
$Y_{+i}=z_i, Y_{-i}=-z_{\tau^{-1}i}$ and inactive entries zero.
Set $w_j=Y_{\beta j}-Y_{AD j}$ and take $x_j=w_j$ on positive
cycles or $x_{Dj}=-w_j$ on negative ones. As in (5) the cycle
sums of $w$ vanish. Inactive windows are therefore zero.
On active cycles we have
$$
       w_{+i}=0,\qquad
       w_{-i}=-z_{\tau^{-2}i}-z_{\tau^{-1}i}
$$
by (5). For either sign, modulo complete turns the half-window
at $+i$ is the sum of $w$ at $+i,-i,+\tau^{-2}i$.
Indeed the negative sign takes the negative of the complementary
three terms. This gives $z_i$ by the $\tau$ sums. The windows
at $K(+i)$ are their negatives. Thus the windows are exactly
$Y$, and the long relations hold since both sides give $w$.
One window has value one, giving surjectivity.

[Checks of the layer equations, path construction and character bound](verify_braid_active_copies.py)
