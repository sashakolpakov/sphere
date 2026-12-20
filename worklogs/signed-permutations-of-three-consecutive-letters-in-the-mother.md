# Signed permutations of three consecutive letters in the mother

Use the [commuting generators](independent-centralizers-on-two-banks-of-the-mother.md)
$$
 \Gamma=\langle a,A,b,B\mid [a,A]=[b,B]=1\rangle
$$
with returns $a,b,Ba,bA,bBaA$. All permutation products are
rightmost first. The group $G$ is the point stabilizer modulo all
based first returns, with all access paths allowed.

## A test with two signed permutations

Use $2m+1$ sites $0,\ldots,2m$ and number the edges of the path
from 1 through $2m$, with edge $k$ joining $k-1,k$. Take $a$ to swap
the ends of all odd edges and $b$ those of all even edges. Both fix
the one site left over. Choose any parity-preserving permutation
$\pi$ on the **edges** and any signs $\epsilon_k$. On odd edges let
$A$ send the two ends of edge $k$ to the two ends of edge $\pi k$
in the same order for a positive sign and in reverse order otherwise.
Fix the remaining site. Use $B$ on even edges in the same way.
This is exactly the full choice in the two centralizers
$C_2\wr S_m$. Each preserves its own pairs. The entire action is
transitive and need not preserve either partition.

Define
$$
 U=\left\langle x_1,\ldots,x_{2m}\ \middle|\
       x_{\pi k}^{\epsilon_k}=x_{k-1}x_k x_{k+1}
                     \quad (1\le k\le 2m)\right\rangle ,
 \qquad x_0=x_{2m+1}=1.                                         \tag{1}
$$
With $c$ counting cycles, including fixed points, put
$$
           s=c(Ba)+c(bA)+c(bBaA).
$$
Let $L_m$ count choices with $U=1$ and $s\ge 2m+3$. Then
$$
                    L_m\le48\, S_{80m+40}.                        \tag{2}
$$
There are $4^m(m!)^2$ candidates, with **no** site renaming
factor in (2). On a pass $s=2m+3$ necessarily.

Indeed the equations below identify $U$ with a group obtained by
making two families of arrows trivial. The equality $U=1$ forces
the two permutations of those arrows to act transitively together.
Then the lower bound on $s$ forces their plane equality, so $G=U$.
Apply the two-bank transfer with $n=2m+1$. The edge-coloured path
is recovered from $a,b$, starting at the unique fixed point of $b$.
It gives the complete numbering and both signed permutations.

For example, fix every even edge positively. Equation (1) forces
all odd letters to be one, starting from $x_{2m+1}=1$ and going
backwards through the even equations. The odd equations now kill
the even letters going forwards. Thus the full $2^m m!$ choices
on odd edges pass (1). The cycle inequality remains a separate
restriction on these choices.

One can equivalently assign $v_0=1$ and $x_k=v_{k-1}^{-1}v_k$.
On an odd edge $k$ equation (1) says
$
        v_{A(k-1)}^{-1}v_{Ak}=v_{b(k-1)}^{-1}v_{bk}.
$
Indeed $b$ expands that edge to the three successive steps,
with one fewer step at the endpoint. For even edges exchange
$a,A$ with $b,B$. This also gives the transitivity conclusion
directly. Any values constant on the joint orbits of $Ab,Ba$
satisfy the equations since $a,b$ are involutions. These orbits
are the $b$-translates of the joint orbits of $Q,P$.

## The change of presentation on arbitrary sites

Use any action as in the two-bank transfer on $n$ sites, so $a,b$
act transitively together and $A,B$ commute with their respective
partners. Put
$$
        P=b(Ba)b^{-1},\qquad Q=bA,\qquad PQ=bBaA.
$$
Let $r$ count the joint orbits of $P,Q$. The new presentation uses
two letters $g_i,h_i$ per site. Require the reversed ordered
products of $g$ on every $a$-cycle and of $h$ on every $b$-cycle
to be one. The remaining equations are
$$
           h_i g_{Ai}=g_i h_{a^{-1}i},\qquad
           g_i h_{Bi}=h_i g_{b^{-1}i}.                            \tag{3}
$$
Denote this group also by $U$. There is a quotient $G'$ of $G$
such that
$$
 U\simeq G' * F_{r-1},\qquad
 G'=G\quad\text{if}\quad s=n+2r.                                 \tag{4}
$$
For every action $s\le n+2r$. In particular, even zero binary
abelianization of $U$ forces $r=1$. In that case $s\ge n+2$ already
implies the full group isomorphism.

For the proof impose in $G$ all closed paths in the letters $P,Q$
with arbitrary access paths. This defines $G'$. The three old
families on these arrows read the cycles of $P,Q,PQ$, since
conjugation changes only the access paths. The cycle inequality
on each orbit gives $s\le n+2r$. At equality, the
[plane pair elimination](a-single-walk-group-in-the-three-layer-action.md#elimination-on-two-rotation-pairs)
already kills all those closed paths. This applies also to
singleton orbits.

Choose coordinates at the sites to give identity labels to $P,Q$
arrows. After pinning a tree in each orbit this follows from the
added relations. Keep one common coordinate fixed at the base site.
If the remaining $r-1$ orbit coordinates are left unpinned, the
presentation gains exactly $r-1$ free letters. Indeed take an
additional tree between the orbits using original generator arrows.
Their labels can be assigned arbitrarily and used to restore the
original coordinates successively from the root. Pinning these
tree arrows gives precisely $G'$. Thus to prove (4) we only need
to calculate with identity labels for both $P,Q$ without any other
pins.

Write $\ell_i(w)$ for the arrow label of $w$ from $i$, multiplying
in traversal order. Set $h_i=\ell_i(b)^{-1}$ and
$g_i=\ell_{bi}(B)$. Trivial $Q$ makes $\ell_i(A)=h_{Ai}$.
Commutation of $b,B$ gives the second equation of (3). Reading
$P$ from $bi$ and using this commutation gives
$$
                  1=h_i\ell_i(a) h_{ai}^{-1}g_{ai}.
$$
Thus $\ell_i(a)=h_i^{-1}g_{ai}^{-1}h_{ai}$. Substitution in
commutation of $a,A$ gives
$$
     h_{Ai}\ell_{Ai}(a)=\ell_i(a)h_{Aai},
     \qquad \ell_i(a)=g_{aAi}^{-1}.
$$
Agreement of the two expressions at $a^{-1}i$ gives the first
equation of (3). The $a$ returns give the reversed products of $g$
because $aA$ maps whole $a$-cycles to whole $a$-cycles in order.
The $b$ returns likewise give those of $h$. Conversely the labels
$$
 \ell_i(a)=g_{aAi}^{-1},\quad \ell_i(A)=h_{Ai},\quad
 \ell_i(b)=h_i^{-1},\quad \ell_i(B)=g_{b^{-1}i}
$$
satisfy both commutations and all the required products, and give
identity labels on the two specified arrows. This proves (4)
by inverse substitutions.

On the path the $g$ values on an odd pair are inverse, with value
$x_k$ at its left end. The $h$ values behave likewise on even
pairs. At singletons the relevant letter is one. For an odd $k$
the first equation of (3) at the left end becomes
$x_{k-1}^{-1}x_{\pi k}^{\epsilon_k}=x_k x_{k+1}$.
The right-end equation is equivalent by inversion and rearrangement.
Even $k$ uses the second equation, giving the identical rule.
The singleton equations are tautologies. This gives exactly (1).

[Free word substitutions, cycle tests and checks of the two presentations](verify_signed_path_triples.py)
