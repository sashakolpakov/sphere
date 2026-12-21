# Four permutations of packet names for a relative flag matching

Use rightmost-first composition on points, with functions acted on
on the right, $f g=f\circ g$. Use the transposed flag action at fixed
$\sigma=uv$ and $\kappa=av$. Thus $v^2=u^2=\kappa^2=1$ and $a^3=1$.
The action of $a,u$ on each old packet is regular of degree twelve.
Choose a frame on each packet, giving its twelve flags the twelve
even roles $(i,j,k,l)$ on $\{0,1,2,3\}$ so that
$$
 a(i,j,k,l)=(j,k,i,l),\qquad u(i,j,k,l)=(j,i,l,k).
$$
Let $r$ denote the role. Record $r$ and $r v$ on the supplied flags
of the fixed turn graph. This uses $O(N)$ bits. All assertions below
compare two actions agreeing on these data. The converse statements
use the existence of frames with the recorded roles, so that no
particular canonical frame choice is needed.

## The change of packet names

Let $v'$ be the other matching and $\mu=v'v$. Both $v$ and $v'$
invert $\sigma$, so $\mu$ commutes with $\sigma$. Both $v$ and
$u=\sigma v$ invert $\mu$. Also $r\mu=r$, by the second mark.
Write a flag as $(t,i,j,k,l)$ with old packet name $t$. There is
one role per ordered pair $(i,j)$ of distinct indices, so put
$$
               \mu(t,i,j,k,l)=(M_{ij}t,i,j,k,l).
$$
Then $M_{ji}=M_{ij}^{-1}$ by inversion by $u$. Since
$a'=\kappa v'=a\mu^{-1}$, the equation $(a')^3=1$ reads
$M_{ki}^{-1}M_{jk}^{-1}M_{ij}^{-1}=1$. Taking inverses gives
$$
                         M_{ij}M_{jk}M_{ki}=1 .
$$
This holds for every ordering of three different indices, using
the reverse orientation if necessary. Consequently for a unique
tuple of permutations with $P_0=1$,
$$
               M_{ij}=P_i^{-1}P_j,\qquad P_i=M_{0i}\ (i\ne0).   \tag{1}
$$
These permutations give actual packet names for the new action.
The map
$$
             (t,i,j,k,l)\longmapsto (P_i t,i,j,k,l)
$$
conjugates $a'$ and $u'=\sigma v'=u\mu^{-1}$ to the displayed
local actions. Indeed either generator changes the first role
index to $j$ and the packet to $M_{ij}^{-1}t$, and
$P_j M_{ij}^{-1}=P_i$.

## Exact transport across each type of old row

At a given face $l$ of an old packet, $v$ has the form
$$
        (t,i,j,k,l)\longmapsto
             (D t,\phi j,\phi i,\phi k,\phi l).
$$
Here $\phi$ is odd and is uniquely determined by the roles.
The same $\phi$ works for all three cyclic orders since
$vav=a^{-1}$. For each $(l,\phi)$, $D=D_{l,\phi}$ is the
partial bijection of old packets with this type of outgoing row,
with inverse $D_{\phi l,\phi^{-1}}$.

The equation $v\mu=\mu^{-1}v$ is equivalent to
$$
           D M_{ij}= M_{\phi i,\phi j} D
                 \quad (i,j\ne l,\ i\ne j),                  \tag{2}
$$
including equality of domains. Indeed the output role of $v\mu$
must equal that of $v$, so the domain of $D$ is preserved, and
inverting the target role's $M_{\phi j,\phi i}$ gives the
displayed equation. The other three ordered pairs follow by
inversion of the corresponding $M$. Equivalently, the three
partial permutations
$$
                       P_{\phi i}D P_i^{-1},\qquad i\ne l,
$$
are equal. In the new packet names these are the new face
transports. To see this last assertion, first apply $v$ and then
$\mu$ to the old flag. Its output role starts at $\phi j$, so
the new target packet is $P_{\phi j} M_{\phi j,\phi i}Dt
=P_{\phi i}Dt$.

Conversely, any (1) satisfying (2) defines $v'=\mu v$ with
$(v')^2=1$ and $\mu$ commuting with $uv$ by the two inversions.
The conjugacy above gives the required free packet action and
$\kappa v'=a'$. Require also $v'$ fixed-point-free. Then
$\langle a',v'\rangle$ acts freely on each six-element orbit
because $v'$ inverts $a'$, has no fixed point and cannot preserve
an odd triple. Transitivity and the return rank or group test are
still separate requirements.

## Amplification of functions

Let $H$ be the algebra of functions of packet names invariant under
all $M_{ij}$, equivalently all $P_i$. A packet function $f$ can be
put into $H$ by recording its pullback on all flags in both frames,
meaning that each candidate action must carry an assignment to its
own packet names giving the recorded table. Indeed the new pullback
has entries $f'(P_i t)$, hence $f'=f$ by $P_0=1$ and $fP_i=f$.
This costs $O(N)$ bits for a fixed finite alphabet.

The scalar function $f$ lies in $H$ if $f M_{ij}=f$ on the three
edges of any spanning tree of the four indices. This follows by
multiplying (1) along paths. A local version holds if a choice of
spanning tree is itself an $H$-valued mark, one tree per packet.
On each invariant part apply the same argument with its chosen tree.
Just preserving individual selected slots at individual sources need
not give that invariant partition.

Let $H_l$ consist of functions invariant under the $M_{ij}$ with
$i,j\ne l$. If $f$ lies in $H$, then the function at a packet
obtained by reading $f$ across face $l$ belongs to $H_l$ by (2).
One may read a different $H$ function on each outgoing row type,
using also the type as data. This works with arbitrary local frames.

**Real direct sum.** Over the reals the four spaces $H_l/H$ form
a direct sum inside the space of all functions modulo $H$. Namely,
if $g_l\in H_l$ and $F=\sum_l g_l\in H$, then every $g_l\in H$.

In fact $h=g_0 P_i^{-1}$ is independent of $i=1,2,3$ since
$g_0 P_i^{-1}P_j=g_0$ for these indices. Put $\delta=g_0-h$.
For each $i=1,2,3$ all terms in $F$ other than $g_i$ and $g_0$
are unchanged by $P_i^{-1}$. Thus $g_i P_i^{-1}=g_i+\delta$.
Taking squared norms gives
$$
       2\langle g_i,\delta\rangle=-\|\delta\|^2\ (i>0),
       \qquad 2\langle g_0,\delta\rangle=\|\delta\|^2 .
$$
But $\langle F,\delta\rangle=0$ since $F$ is invariant, forcing
$\delta=0$. This argument is independent of the field for the
return rank hypothesis, since we use real-valued functions of
finite permutation sets.

In particular, a packet function and its sum on the four
neighboring packets, when both in $H$, force its four ordered
neighbor readings individually into $H$. More generally if a
relation $\sum_l g_l\in H$ can be arranged for the four readings
of different functions, it suffices. These statements do not
assume consistent face colors.

[Checks with arbitrary local frames](verify_packet_changes.py).
[Using the return condition in the orbit graph](normal-generation-on-orbit-graphs-of-competing-flag-actions.md).
