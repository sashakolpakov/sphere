# A gap in the block counts for $C_3*C_3*C_2$

Use the [one-bijection comparison](one-bijection-in-the-cubic-involution-mother.md)
on $3n+1$ cosets. Write $X,R,L$ for the actions of $y,x,t$,
$S$ for the selected sites $s_e$, and $I=LS$. Consider **any**
system of blocks of a pass. We get a smaller pass and can identify
the two shores of its unknown matching even before choosing partners.

The following slightly larger family is closed under this operation.
It has $X,R$ of type $3^n 1$, $L$ of type $2^n 1^{n+1}$, with
$X,R$ and $X,LRL$ both transitive pairs and
$$
                 c(RX^{-1})=c(LRL X^{-1})=n+1.
$$
Use one group letter per $L$ orbit. The positive products on all
$X,R$ cycles must force every letter to be one. This is the same
normal generation of the stabilizer by the five first returns.
Finally require a set $S$ meeting each triple of $X,R$ once,
avoiding their singletons and containing exactly one site per
$L$ transposition and no $L$ singleton. Such $S$ is **unique**
when it exists. The binary difference of its indicator with any
second choice is constant on $L$ orbits and sums to zero around
every $X,R$ cycle. The group test kills this difference.

## Projecting the action

For a nontrivial proper block system the number of blocks and
their common size are respectively
$$
                  k=3p+1,\qquad d=3a+1,\qquad n=pd+a .
$$
Indeed a fixed block of $X$ contains either its unique fixed
point or only triples. The block containing the fixed point
forces $d=1\bmod 3$ and rules out any other fixed block.
The same argument applies to $R$. Thus the two permutations
on blocks have type $3^p1$.

Put bars on permutations induced on blocks. Both transitive
pairs remain transitive and the positive product test still holds.
For the latter, pull letters back from $\bar L$ orbits. Above
a triple of blocks, a triple of sites reads exactly the corresponding
word. Above a singleton the original fixed point gives the
singleton word. Hence every solution downstairs gives a solution
upstairs, in an arbitrary group.

If $\bar L$ exchanges $b$ pairs, then $bd\le n$ gives $b\le p$.
There are $3p+1-b$ letters. The two lists of $p+1$ binary rows
have the same total, so full column rank gives $3p+1-b\le2p+1$.
Consequently $b=p$, leaving **exactly $a$ transpositions** within
fixed blocks. This also excludes a quotient on which $L$ disappears.

For either product $D=RX^{-1},LRLX^{-1}$ we have
$$
   pd+a+1=c(D)\le d\,c(\bar D),\qquad c(\bar D)\le p+1 .
$$
The last bound is the cycle inequality for the transitive pair.
Thus $c(\bar D)=p+1$. The sum of transposition lengths of the
fibre returns around the cycles of $\bar D$ is exactly
$d(p+1)-c(D)=2a$ for each product.

## The gap

At a block $B$ put $s_B=|B\cap S|$. Then
$$
               s_B\le a \quad\text{or}\quad s_B\ge 2a+1.        \tag{1}
$$
There are exactly $p$ blocks in the second range. They form the
unique selected set $\bar S$ of the smaller pass, with
$\bar I=\bar L\bar S$.

First, around every triple of blocks of $\bar X$ or $\bar R$ the
three counts sum to $d$, by counting the $d$ original triples.
At either generator's fixed block the count is $a$. At a fixed
block of $\bar L$ it is also at most $a$, since the sum there
over all fixed blocks is $a$. On an exchanged pair $B,C$ we
have $s_B+s_C=d$.

Suppose $h$ pairs tie at $d/2$. Each of the other $p-h$ pairs
puts one strict majority on a different triple of $\bar X$. No
tie fits on any such triple. The $2h$ tied blocks therefore fill
two positions apiece on the remaining $h$ triples. The same
holds for $\bar R$. Their indicator would give a binary solution
constant on $\bar L$ orbits. Thus $h=0$. Each triple now has
exactly one majority block.

For each $\bar L$ orbit $J$ let $m_J$ be the count at its
nonmajority block. On either kind of triple write $H$ for its
majority block and $B,C$ for the other two. Then
$$
                         m_{[H]}=m_{[B]}+m_{[C]},               \tag{2}
$$
where brackets now denote $\bar L$ orbits.
If the maximum $M$ of the $m_J$ exceeded $a$, all maximizers
would be exchanged pairs. Each supplies one majority position
and one nonmajority position, both on triples of $\bar X$.
By (2) a nonmajority position at $M$ forces a majority position
at $M$ on the same triple, with the third value zero. Counting
positions shows that every majority position at $M$ occurs this
way. The same holds for $\bar R$. Thus the maximizer indicator
is a nonzero binary solution, impossible. This proves (1).

The argument applies repeatedly even if the smaller action has
not been given in tree coordinates. On a chain of block systems
taking majorities in stages gives the same selected set as taking
them directly, by uniqueness at the final quotient.

## Which relative indices and how many matchings

For a fixed quotient compute one rational vector $\lambda$ on
its $\bar L$ orbits. Use (2) with $\lambda$ in place of $m$,
and prescribe $\lambda=1$ at the orbit containing each of the
two cubic singletons. There is exactly one solution. The $2p+2$
rows sum to the same row on each side, since the sign at a
block depends only on its majority status. The right sides have
the same total too. Modulo two the coefficient matrix has full
column rank, so deleting any one row gives odd determinant.
Consequently the solution exists over the rationals and its
least common denominator $b_0$ is odd.

A proper lift in this family requires
$$
       0\le\lambda_J\le1,\qquad m_J=a\lambda_J,\qquad
       d\equiv1\pmod{3b_0}.                                     \tag{3}
$$
These tests are fixed by the quotient, including which blocks
have no minority positions. Summing (2) with one singleton
equation shows that the $\lambda$ values on the fixed blocks
of $\bar L$ sum to one.

For counting at fixed numerical $X,R,S,I$ take a system for
the fixed subgroup $\Delta=\langle x,y\rangle$ and write
$i_B=|I\cap B|$. A block is moved exactly when $s_B+i_B=d$,
since even all internal transpositions together move at most
$2a<d$ sites. In fixed blocks we must have $s_B=i_B$.
For $0\le j\le a$, let $p_j$ count majority blocks with
$s_B=d-j$. There must be just as many moved nonmajority blocks
with $s_B=j$. Provided these conditions, (1), and the counts
of orbits above hold, the number of candidates before the
remaining tests is exactly
$$
 \left(\prod_{j=0}^a p_j!\,[j!(d-j)!]^{p_j}\right)
 \prod_{B\text{ fixed by }\bar L} s_B! .                          \tag{4}
$$
Indeed pair the two lists for each $j$, and within each pair
match the selected sites to the opposite targets in both
directions. At fixed blocks use an arbitrary internal bijection.
This is also an upper bound without computing (3). At prescribed
$\bar L$ omit the factors $p_j!$.

All systems for $\Delta$ together cost at most
$(3n+1)^{1+\lfloor\log_2(3n+1)\rfloor}$ choices. For a fixed
point stabilizer in the transitive image, a block through the
point corresponds to an intermediate subgroup. Build it by
adjoining one element outside the current subgroup at a time,
at least doubling its order. One image of the point specifies
an element modulo the original stabilizer, which is sufficient
at each step. The other blocks are translates.

For example, along any sequence with $d$ bounded the extension
cost at fixed quotient is exponential. In general the factors
$j!(d-j)!$ can still have unbounded logarithm per site. Formula
(4) counts candidates, without assuming they pass either the
word test or the second cycle equality.

## Two arithmetic checks

For a genuine quotient with $b_0=3$, take the rooted tree on
$r,z,B,C,E$ with oriented edges $rz,zB,BC,BE$ in that order.
Give edge $i$ the sites $s_i=i,a_i=i+4,b_i=i+8$ for $0\le i<4$,
and take $o=12$. The nonsingleton lists are
$(12,4),(8,5),(9,10,7)$. Use targets $(12,11,4,6)$.
The cycle count in the tree test is five. With $r=1$ the words
give $z=1$, $E=C=B^{-1}$ and $C B E=1$, so all letters die.
In the signed equations both ends of a list have the same
value, by the same leaf cancellation as for the positive words
(the negative position is identical in both copies). The root
value is one. We obtain
$$
      \lambda_z=0,\quad \lambda_E=\lambda_B,\quad
      \lambda_B+\lambda_C=1,\quad \lambda_B+\lambda_E=\lambda_C .
$$
Thus $\lambda_B=1/3$ and a lift with a selected set must have
relative degree $1\bmod 9$. This is a necessary condition only.

The check also constructs a passing action of degree sixteen
with four blocks of size four. Its block counts on $S$ are
$(3,1,0,1)$, attaining both endpoints of (1). In its own signed
system a coordinate is negative, excluding any further proper
lift with this transversal condition.

[Checks of the projection identities and an odd denominator](verify_cubic_block_masses.py).
