# Two-block actions of one involution and one shift

Here is a two-block target for the
[independent alternating factors theorem](independent-alternating-factors-in-the-four-return-mother.md).
We can also eliminate one generator and then impose an involution
relation **without changing the filled stabilizer**. This leaves
one endomorphism of one mother group.

Put
$$
   M=\langle s,v\mid v^2=1\rangle=\mathbb Z*C_2,\qquad
   a=v s^{-1},\qquad y=a^2 v a^{-2},\qquad
   \phi(s)=s,\quad \phi(v)=y.
$$
The three words for first returns are $s,v,ys^{-1}$. For the
involution, a fixed name contributes its one-step loop. As usual
all access paths are included up to conjugacy in the stabilizer.
An action passes if these returns normally generate its point
stabilizer in $M$.

## The equivalent count

On $q\ge10$ names take $Y,Z$ with $Y$ an even involution and
$Z$ odd. Require
$\langle Y,Z\rangle=S_q$ and $c(Y)+c(Z)+c(Y^{-1}Z)=q+2$.
Allow every cycle type of $Z$ subject to these conditions.
Prescribe the action $\lambda$ on two blocks $0,1$ by
$$
  s(0,i)=(1,i),\qquad s(1,i)=(0,Z^{-1}i),\qquad
  \lambda(v)=(1,Y^{-1}).
$$
Here $(1,Y^{-1})$ acts as the identity on block 0 and as
$Y^{-1}$ on block 1. In particular $s$ denotes the same numerical
permutation in $\lambda$ and in every extension.

Count homomorphisms $\pi:M\to S_{2q}$ with
$$
             \pi\phi=\lambda,\qquad
             \pi(v)\text{ fixes block 0 pointwise},              \tag{1}
$$
requiring the pass above. Write $P_q$ for the maximum over these
fixed coefficient actions. Then
$$
     P_q\le J(2,q),\qquad
     P_q\le 48 S_{6q},\qquad
     S_N\le C^N\max_{360N+4\le q\le420N+5}P_q .                  \tag{2}
$$
All solutions for one $\lambda$ are inequivalent as $M$-actions,
and all map onto **one and the same group**
$$
 G=\text{preimage of }\langle\bar s\rangle
          \text{ under } S_q\wr S_2\to C_2^2\rtimes S_2,
 \qquad |G|=4(q!/2)^2 .
$$
Here $\bar s$ swaps the blocks with signs even and odd, so has
order four. Equivalently prescribe $\lambda:M\twoheadrightarrow G$
and count passing homomorphisms $\pi:M\to G$ satisfying the single
equation $\pi\phi=\lambda$. Indeed $\pi(a)^2$ preserves both
blocks in the wreath product. Since it conjugates $\pi(v)$ to
$\lambda(v)$, the support condition follows. Surjectivity is
automatic as well. For $m$ different solutions the joint image of $M$
is the full fibre product of $m$ copies of $G$ over $C_4$.
In particular it contains $2m$ independent alternating factors
in the kernel of the common signed action.

## Lifting the twisted square over two blocks

First take the free mother $F=\langle y,s,a\rangle$ of the
four-return theorem. Denote the numerical image of $y$ by
$Y_*=(1,Y^{-1})$. Require
$$
                 z=a^{-2}y^{-1}a^2s^{-1}a^{-1}=1
                      \quad\text{on the names}.
$$
The coefficient action is transitive since $s^2$ acts by $Z^{-1}$
on each block. The four cycle counts of $s,z,y^{-1},yz^{-1}s^{-1}$
are $c(Z),2q,q+c(Y),c(Y^{-1}Z)$, respectively, summing to $4q+2$.
Take the fixed block action in which $a$ exchanges blocks.
If its transports out of $0,1$ are $K,W$, the equation
$a^2=Y_*a^3s$ on block 0 says $WK=WKW$, forcing $W=1$.
On block 1 it now says
$$
                         K^2=YKZ.                                \tag{3}
$$
Conversely every such $K$ gives the required action.
On the names $v=as$ fixes block 0 and is $B=KZ^{-1}$ on block 1.
Since $K B K^{-1}=Y$, it is an involution. With $a^2$ acting by
$K$ on both blocks, (1) follows. Conversely (1) gives $a=vs^{-1}$
with transports $BZ,1$ and recovers (3) by the same conjugacy.
There is just one choice on names for each root.

The four-return presentation gives one letter $X_{b,i}$ for
each $a$ arrow. The rows at sites $x$ are
$$
             X_x X_{a x} X_{a^2 x}=X_{s^{-1} x}X_{a s^{-1}x}.
$$
At $(1,i)$ this reads
$X_{1,i}X_{0,i}X_{1,Ki}=X_{0,i}X_{1,Ki}$.
It kills $X_{1,i}$. The other block gives precisely
$$
                X_{0,i}X_{0,Ki}=X_{0,Zi}.                        \tag{4}
$$
These are the group relations of the universal twisted square.

To descend to $M$, all conjugates of $z$ are already first
returns, so we can impose $z=1$ in the mother. This eliminates
$y=a^2s^{-1}a^{-3}$. Change free basis to $s,v=as$. Then
$y=a^2v^{-1}a^{-2}$. The $y^{-1}$ returns are exactly the
$v$ returns up to access paths. As $v$ is numerically an
involution, every conjugate of $v^2$ is a first return or the
square of one. Hence we may also impose $v^2=1$ in the mother.
In both steps the imposed normal subgroup lies in the action
kernel and in the subgroup killed in the point stabilizer.
The other first returns project to the first returns of the
images because their periods on names are unchanged.
This gives exactly $M$ with the three words above and preserves
the entire quotient group.

The [universal symmetric extension](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
uses a subset of our coefficient pairs, with additional cycle
conditions on $Z$. Its exact tests are (3) and (4), giving the
upper bound on $S_N$ in (2). For the other inequality the
[successive cycle merges](seven-block-lifts-of-the-twisted-square.md)
give a common full cycle above $Y,Z$ in transposition length
from just transitivity and the cycle equality. Fix this numbering.
The [three-block comparison](a-twisted-square-in-the-three-block-mother-action.md)
on (3) and (4) now applies at $6q$. Each of the $48$ colour and
shore readings recovers the three permutations up to simultaneous
renaming by the [inverse](reading-the-twisted-square-error-around-its-cycles.md#forgetting-the-names).
A renaming preserving $Y,Z$ centralizes $S_q$, hence is trivial.
This proves $P_q\le48 S_{6q}$ for the entire inventory.

## The joint quotient

The coefficient subgroup $\langle s,Y_*\rangle$ already equals
$G$. It acts as $S_q$ on block 1 by its block stabilizer.
Conjugates of the nonidentity even $Y_*$ by this stabilizer
generate $A_q$ supported on block 1, and conjugation by $s$
gives the other factor. The signs are generated by $\bar s$.
The unknown $v$ has even sign on both blocks by (3), so this
proves the individual image assertion. The centralizer of the
coefficient action is trivial. In fact an element commuting
with either supported alternating factor preserves its support,
and its restriction there must be the identity. Thus different
solutions cannot become isomorphic.

Apply the [coordinate kernel argument](independent-alternating-factors-in-the-four-return-mother.md#independent-alternating-actions)
to the two-block actions pulled back to $F$. The commutator
of the block kernel already surjects onto $A_q^2$ for each
solution by the supported factors in the coefficient group.
The stabilizer of a block in the coefficient subgroup acts as
$S_q$, hence nonregularly. The argument gives $A_q^{2m}$
jointly and proves $P_q\le J(2,q)$. The quotient signs are
common in all coordinates. This proves the full fibre product
claim, also for $M$ since the actions factor through it.

There is an exact limitation on a finite-image test here.
In that joint image take the stabilizer of one name **in one
coordinate**. It is normally generated there by the image of
the coefficient stabilizer, for every $m$. Indeed the latter is
the diagonal copy of the individual point stabilizer in $G$.
It projects onto the selected stabilizer. In any other coordinate
its commutators with each isolated alternating factor generate
that factor under normal closure, since the point stabilizer acts
nontrivially on each block and each factor is simple. These other
factors constitute the kernel of the selected projection. The
coefficient stabilizer itself belongs to the normal closure
of the based first returns by (4) of the four-return theorem,
projected through $F\to M$. Thus the **actual return classes**
normally generate in this joint finite stabilizer for every
numerical solution. The abstract first-return test in the mother
still requires (4).

## Two distinct passing roots on the same 24 names

On names $0,\ldots,11$ take
$$
\begin{aligned}
 Z&=(0\,1\,2\,3\,4\,5\,6)(7\,8)(9\,10\,11),\\
 Y&=(0\,8)(7\,10),\\
 B_1&=(6\,11)(8\,9),\qquad B_2=(5\,9)(6\,7).
\end{aligned}
$$
Both $K_j=B_jZ$ solve (3). For both of them the words in (4)
eliminate all letters by single occurrences. These give two
distinct preimages in (1) for exactly the same $\lambda$.
Their joint image has order $4(12!/2)^4$.

[Exact order, permutation identities and free eliminations](verify_two_block_return_endomorphism.py)
