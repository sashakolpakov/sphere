# Counting Schreier actions by the alternating quotients of the finite point stabilizer

Let $F$ be a fixed finitely generated group. Fix $t\ge5$. The number of conjugacy classes of transitive degree-$n$ actions of $F$ with the following property is at most $\exp(C_{F,t}n)$:
$$
 \text{the point stabilizer in the finite permutation image has no
 quotient }A_j\text{ or }S_j\text{ with }j>t.
$$
This includes every finite permutation image with solvable point stabilizer, allowing both the image and all its block degrees to vary with $n$. It applies to the flag mother or its finite-index free colour subgroup. The finite stabilizer in this statement is computed before any native return is killed. Triviality of the filled stabilizer places a different condition on the action.

## What survives at a maximal step

Take a maximal chain from $F$ down to the stabilizer $H$ of a point, and write $X>Y$ for one step. Put $a=[F:X]$, $s=[X:Y]$ and $b=[Y:H]$, so $n=asb$. The primitive permutation image $P$ of $X$ on the $s$ cosets of $Y$ has point stabilizer $P_0$, which is the image of $Y$. Let $J$ be the image of $H$ there. Then
$$
                             [P_0:J]\le b .
$$
In particular $J$ is a quotient of the finite point stabilizer in the original action: an element of the global core of $H$ lies in $X$, and all its $X$-conjugates lie in $H\subseteq Y$, so it acts trivially on $X/Y$.

Suppose $P$ contains the natural $A_s$ and $s-1\ge5$. Then $P_0$ contains the natural $A_{s-1}$. If $b<s-1$, the action of $A_{s-1}$ on the $[P_0:J]$ cosets of $J$ is trivial. Otherwise simplicity gives an embedding $A_{s-1}\hookrightarrow S_{[P_0:J]}$, impossible by order since $(s-1)!/2>(s-2)!$. Thus $A_{s-1}\subseteq J\subseteq S_{s-1}$. Such a step forces an actual alternating or symmetric quotient of degree $s-1$ of the final point stabilizer. Under the theorem's assumption, a natural alternating step with $s-1>t$ therefore has $b\ge s-1$.

## Summing the costs along the chain

Use the [primitive-step count for the mother](a-two-colour-return-on-the-blocks-of-the-universal-mother.md). If $F$ has $r$ generators, $X$ has at most $1+(r-1)a$ by Schreier's argument. There are at most $s|P|^{1+(r-1)a}$ based extensions with prescribed primitive permutation group $P$ up to conjugacy, by choosing images of these generators and a basepoint. The primitive image types number $s^{O(\log s)}$. When $P$ does not contain $A_s$, its order is at most $4^s$. These give $\exp(O_r(as))$ choices in total at an unrestricted nonalternating step, and $\exp(O_{r,t}(as))$ when $s\le t+1$. The needed primitive-group estimates are the known ones used in the earlier count. [Pyber–Shalev](https://www.sciencedirect.com/science/article/pii/S0021869396968180) · [Maróti](https://www.renyi.hu/~maroti/primitive.pdf)

The absolute child indices $as$ grow by factors of at least two, so their sum is at most $2n$. At a remaining step use the crude bound $\exp(O_r(as\log s))$. Its log cost divided by $n$ is $O_r(\log s/b)$, bounded by $O_r(\log(1+b)/b)$ because $b\ge s-1$. The successive $b$'s grow by factors of at least two when read backwards. Since $x\mapsto\log(1+x)/x$ is decreasing, summing these contributions gives at most a constant times $\sum_{j\ge0}2^{-j}\log(1+2^j)$. The multiplicative index profiles cost at most $2^n$, since the list of absolute indices is strictly increasing within $[1,n]$. Counting all chains overcounts the based actions, which in turn cover all unbased actions. This proves the claim.

Equivalently, if a collection of degree-$n$ Schreier actions has unbounded normalized logarithm, it includes arbitrarily large $A_{s-1}$ or $S_{s-1}$ quotients of its finite point stabilizers coming from natural alternating steps with $b<s-1$. An approach that forces solvability of the **filled** group can still use such steps if the actual return relations destroy those quotients. The [conjugation test](primitive-conjugacy-actions-and-a-factorial-family-of-centralizer-relations.md) gives one way for this to happen in a group presentation.
