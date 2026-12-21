# Three equivalent square presentations in the flag mother

The [Klein square mother](imprimitive-registrations-in-the-klein-square-mother.md)
is
$$
       \Xi=\langle r,b,p\mid r^2=b^2=(rb)^2=1\rangle
                 =(C_2\times C_2)*\mathbb Z .
$$
Use upper case for images, composing permutations rightmost first.
For $4q$ names require every $\langle R,B\rangle$ orbit to have
size four. Use the following balanced conditions:
$$
    c(P)=c(PR)=c(PB)=q+1,\qquad
    \langle P,R\rangle,\ \langle P,B\rangle\text{ transitive}.
$$
For any rotation $U$ and ordered commuting matchings $D,E$,
write $G(U;D,E)$ for the group with one generator $h_s$
per $U$-cycle, one fixed to 1 at a specified base slot, with
the square relations
$$
              h_s^{-1} h_{Ds}=h_{Es}^{-1} h_{DEs}.              \tag{1}
$$
It suffices to use one slot per square. Interchanging $D,E$
gives an isomorphic group by inverting all generators. A change
of origin is common left multiplication. Thus this is the
[usual group test on the square orbits](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md).

We give a direct substitution from the flag action with exactly
$6N$ squares on one-vertex inputs. The two commuting involutions
can be fixed up to naming, leaving only $P$ to count. There are
three interchangeable choices of the rotation in the **full
group presentation**. Even partial switches preserve triviality
in one direction.

## From the flag action with one origin splice

Use the [one-free-involution calculation](one-free-involution-in-the-flag-mother.md)
for $\Gamma=A_4*_{C_3} S_3$. Its one-vertex inputs have a
pairwise compatible triple $A,D,C$ on $2q=12N$ sites with
$C$ a perfect matching and $c(A)+c(D)=q+2$. Here compatibility
means joint transitivity and
$c(U)+c(V)+c(UV^{-1})=2q+2$. The test uses
$$
              a_i d_i=a_{Ci}d_{Ci},\qquad a_j=d_j=1
$$
at the cycles of $A,D$ and a reference site $j$.

Take two copies of the sites. Let $R$ act by $C$ on both and
let $B$ swap the copies at every site. Put
$$
 P_0=A\sqcup D^{-1},\qquad
 P=P_0\,((0,j)\ (1,Dj)).
$$
The transposition joins two cycles both in $P_0$ and in
$P_0R$, in the latter after conjugation by $R$. Thus $c(P)=q+1$
and $c(PR)=c(AC)+c(D^{-1}C)-1=q+1$. Here $c(D^{-1}C)=c(DC)$
since $C^2=1$. The two original $R$ components become connected.
The cycles of $P_0 B$ correspond to those of $AD^{-1}$
by squaring on the first copy. Writing $\tau$ for the splice,
$PB=P_0B(B\tau B)$. The two ends of $B\tau B$ are consecutive
under $P_0B$, since $(0,Dj)$ goes to $(1,j)$. Thus
$c(PB)=c(AD^{-1})+1=q+1$. The $P_0,B$ action was transitive
and merging vertex cycles preserves transitivity.

The common origin is the merged cycle. Put
$h_{0,i}=a_i$ and $h_{1,i}=d_i^{-1}$. Equation (1) at $(0,i)$
reads $a_i^{-1}a_{Ci}=d_i d_{Ci}^{-1}$, exactly the old relation.
Conversely the two marked splice sites undo the transposition,
and the copy bits and $B$ recover the original sites.

Write $D_q^*$ for the number of balanced actions passing (1)
up to simultaneous relabelling. For the one-vertex count $g_N$
and the unrestricted count $S_N$ we obtain
$$
                     g_N\le \exp(O(N))D_{6N}^*,\qquad
                     D_q^*\le 48 S_{8q}.                        \tag{2}
$$
Indeed the splice data cost linear space. Any return to
fixed names for $A,D$ costs at most $2q$ choices by joint
transitivity. The original flag comparison supplies the
other exponential factor. The second bound follows from the
[unrestricted square transfer](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md#from-the-permutation-to-squares)
or from the three rotations below. This and the
[one-vertex comparison](../sphere-reduction.md#starting-from-generalized-face-pairings)
give equivalence for both growth bounds.

## Changing the chosen rotation

Assume that (1) on $(P;R,B)$ has full rank in binary
abelianization, including when the group is trivial. Then
$$
                    U=P,\qquad V=PR,\qquad W=PB
$$
are pairwise compatible on the $4q$ names. Only transitivity
of $V,W$ needs proof. The
[full switch calculation](parallel-classes-and-partial-duals-of-the-four-crossing-equations.md#partial-duality-with-full-rank)
gives full rank on $(PR;R,RB)$. Since a potential constant
on the orbits of $PR,RB$ solves those rows, there is one
orbit. Also $V^{-1}W=RB$ is a perfect matching.

**Theorem.** The [three-row presentation](native-sphere-tables-from-three-set-partitions.md)
for $U,V,W$ is isomorphic to each of the six square presentations
obtained by choosing an ordered triple from these rotations.
More precisely, for any ordering $(U,V,W)$ put
$D=U^{-1}V$, $E=U^{-1}W$. The presentation with letters
$a,b,c$ constant on the respective cycles has rows
$$
                          a_s b_s c_s=1
$$
and all three base letters 1. It is isomorphic to
$G(V;D,DE)$. Permuting the three rows uses cyclic changes,
or reversal and inversion, so this gives all six cases.

To prove it, eliminate $a_s$. The remaining condition is
$b_s c_s=b_{Us} c_{Us}=b_{Ds}c_{Es}$. Thus
$$
              x_s=b_s^{-1} b_{Ds}=c_s c_{Es}^{-1}.
$$
The first expression inverts on $D$, the second inverts on
$E$, and they agree. Hence $x_{DEs}=x_s$, giving (1)
on the $V$ cycles.

Conversely use (1) there to define $x_s=b_s^{-1}b_{Ds}$.
We have $x_{Es}=x_s^{-1}$ and the product of the $x_s$
around every $U$ cycle is 1 since $b_{Ds}=b_{Us}$.
Integrate $x_s$ on the graph of $W$ cycles with an edge
$s\to Es$ per $E$ pair. This gives a unique normalized
potential $c_s^{-1}$ with $x_s=c_s c_{Es}^{-1}$.
Here is the exact integration check. The next edge after
$s$ along a $U$ cycle starts at $Us=WEs$, at the correct
vertex. Opposite uses of an edge have inverse labels.
Choose a spanning tree of the $W$ vertices. The remaining
edges connect the $U$ cycles. Otherwise a cut between the
$U$ cycles would give a nonempty binary sum of their walks
supported on the tree, impossible. The graph on $U$ cycles
before removal is connected by transitivity of $U,E$.
There are $2q-(c(W)-1)=c(U)-1$ remaining edges, so they
form a tree there. After integrating on the first tree,
strip leaves of this second tree. Each product equation
forces the one remaining edge difference. This works for
loops and parallel edges as well. It recovers $c$ and then
$a$, by words, proving the isomorphisms.

In particular the second bound in (2) follows as well by
giving the ordered rotations to the three-row transfer.
The rotations recover $P,R,B$ without any further choice.

## Arbitrary partial switches preserve triviality

For any union $F$ of squares, let $R_F$ act as $R$ there
and fix the other slots. Set $P'=P R_F$, $B'=R_F B$.
If $G(P;R,B)=1$, then
$$
                            G(P';R,B')=1 .                     \tag{3}
$$
There is no tightness assumption for this implication.

Take an arbitrary group solution $h$ of the new equations,
and put $x_s=h_s^{-1}h_{Rs}$ on $F$, with $x_s=1$ outside.
In all cases $x_s=h_s^{-1}h_{Ps}$ since $h$ is constant on
$P'$ cycles. Thus products around $P$ cycles are 1.
Also $x_{Rs}=x_s^{-1}$ and $x_{RBs}=x_s$, the latter by
the new equations on $F$. Integrate on $PR$ cycles using
$R$ edges as above. We obtain a normalized solution for
$G(PR;R,RB)$, which is trivial by the theorem. Therefore
$x_s=1$ on every slot. Now $h$ is constant on the old
$P$ cycles. It satisfies the original equations off $F$
and both differences on each square in $F$ are 1. Hence
it is constant. Applying this argument in the presented
group itself gives (3).

The [parallel class estimate](parallel-classes-and-partial-duals-of-the-four-crossing-equations.md#counting-after-switching)
can therefore be used in any of the six choices and after
any partial switch with $d(F)=0$ keeping the hidden bank
plane. More explicitly, let $e$ count its distinct unordered
nonloop vertex pairs, and minimize $e-q$ over these choices.
The corresponding count with minimum at most $t$ is
$\exp(O(q))t!$. The proof of (3) does not guarantee a choice
with $t=O(q/\log(2+q))$. The plane test needed for that
estimate is separate from preservation of the group test.

[Splice, inverse, noncommuting values and switch checks](verify_klein_square_presentations.py)
