# Projecting cubic packet returns to the two order-three generators

Let $M=\langle P,Q\mid P^3=Q^3=1\rangle$ act transitively on $h$ cosets, with $T=(PQ)^{-1}$ a full cycle. Associate the connected bipartite incidence graph $\Gamma$ with a black vertex per $P$-cycle, a white vertex per $Q$-cycle, and an edge per coset. Its graph group has rank
\[
                     \beta=h-c(P)-c(Q)+1 .
\]
When both generators are fixed-point-free on the cosets, this is $h/3+1$.

## The path map for a finite list of roles

Suppose a free mother group on a fixed list of generators acts on pairs $(j,i)$ of a role and a macrocoset. For each generator and role specify a destination role and a word of $M$ carrying $i$ to its new macrocoset. Use inverse words on inverse arrows. Suppose the role graph is connected and the words of closed paths at one role generate $M$. Following the words then maps the full based sheet stabilizer onto the macrocoset stabilizer $H$ in $M$. Indeed every element of $H$ has a closed role path reading it, and that path returns to its starting macrocoset.

For each mother peripheral word traverse a complete cycle of its permutation on **roles alone**. Record the product $w$ of the macro words. A first return on actual sheets reads $w^l$, where $l$ is the length of its orbit on the macrocosets, conjugated by a transport to the chosen basepoint. Consequently the mother stabilizer after filling surjects onto $H$ modulo the transported macro first returns of this finite word list. This also follows by connecting the starting role of each return to the base role and absorbing its fixed transport into $w$. Changes of labels on individual roles may be arbitrary permutations depending on the input: conjugating every arrow by its endpoint relabellings gives an isomorphic action. In a path-valued version, inserting vertex-dependent path changes and their inverses on the two ends of each arrow only conjugates the resulting closed words.

Killing the elliptic stabilizers in $H$ gives the free group of $\Gamma$. One elementary description replaces each orbit of the $P$- and $Q$-edges of the Schreier graph by a star with a new central vertex. A three-cycle bounds its defining triangle and collapses to this star up to homotopy. At a fixed sheet the order-three generator is discarded; the corresponding star has one arm. Suppressing the bivalent sheet sites gives precisely $\Gamma$.

In $\Gamma$ the first returns of $P$ and $Q$ have zero graph words, and the unique first return of $PQ$ has zero abelian class. Indeed it reads the boundary of the one-face rotation defined by $P,Q$, traversing each oriented graph edge once in each direction. Powers and conjugates of these words, including first returns of powers, add no graph homology relation. If a further word has only one orbit on all sheets, allow it to remove at most one rank even if its projected word is arbitrary.

## The three rails and eighteen roles

Here is the calculation for a periodic packet program, followed below by an estimate allowing changes at the numerical seams. Use rails $A,B,D$, signs $+,-$ and phases $t\in\mathbb Z/3$. The macro coordinate is $i$, moved by $P,Q,T$ as above. Initially treat the two signs as separate when advancing the numerical clock by a full turn. Write $L_+=P,L_-=Q$. A step of $b$ moves $A\to B\to D\to A$; the last step advances the phase by one and moves the macro coordinate by $T$ if the old phase was 2. All other $b$-steps have trivial macro word. The four $r$-steps are as follows.

| Source | Destination | Macro word |
|---|---|---|
| $A_{\epsilon,t}$ | $B_{\epsilon,t+2}$ | $L_\epsilon$ |
| $B_{\epsilon,t}$ | $A_{\epsilon,t-1}$ | $L_\epsilon^{-1}$ |
| $D_{+,t}$ | $D_{-,t+2}$ | $T^{[t\ge1]}$ |
| $D_{-,t}$ | $D_{+,t-1}$ | $T^{-[t=0]}$ |

Use rightmost-first function composition. At $A_{+,0}$, the words $b^9$ and $b^3 C$ with $C=b^{-1}r$ return to the same role and read $T$ and $TP$. Since $P,Q$ generate the macro action these two role loops suffice for the path map. The role graph is connected, as $b$ connects each sign's nine roles and $r$ exchanges the signs on $D$.

For the [nonlinear clock program](the-flow-quotient-of-permutation-square-root-registrations.md) the other peripheral word is $E=b^{-3}r^2$. It fixes every role. On $A,B$ it reads $T^{-1}$ at phase 2 and the identity elsewhere; all its $D$ words are trivial. The $C$ returns on $A_{\epsilon,t}$ take three steps and read $L_\epsilon^3=1$. On the other rails its role cycles are
\[
   B_{+,t},\ D_{+,t+1},\ B_{-,t},\ D_{-,t+1}.
\]
At phases $0,1,2$ their words from the first listed role are respectively
\[
       Q^{-1}TP^{-1}=QP,\qquad
       T^{-1}Q^{-1}P^{-1}=1,\qquad T^{-1}Q^{-1}P^{-1}=1 .
\]
These follow by multiplication of the four rows of the table with the inverse $b$-steps. The first word is conjugate to $PQ$. The $C,E$ returns therefore leave a quotient of the abelianized stabilizer of rank at least $\beta$.

This rank estimate remains valid to within a linear cost in genuinely changed arrows. Suppose the numerical closure or a new registration changes the images of $s$ individual generator arrows in the above $b,r$ table, on the same $18h$ sites. For any word of length $l$, at most $ls$ of its starting sites in the **new** table encounter a changed forward arrow or the inverse of a changed arrow. Each occurrence position has at most $s$ such starts, by bijectivity. Every new return cycle avoiding them reads exactly its old signed edge chain. Thus at most $ls$ new independent rows can be added to the span of all its old return rows, with edges labelled by generator and forward source. Summing for $C,E$ gives at most $7s$ new independent abelian rows. Before and after the changes, a connected Schreier graph on these sites has the same graph-group rank. Once $a=b^{-1}r^{-1}b^3$ is full, its one return adds at most one more row. Therefore the filled stabilizer of any connected repaired action still has rational rank at least
\[
                          h-c(P)-c(Q)-7s .
\]
In particular changes on $o(h)$ arrow images leave linear rank on the free order-three stock. The updates can depend on the entire matching and their sites need not be specified in advance.

## One further independently chosen rotation

Allow one additional set of projected faces in which the local order independently uses either cyclic orientation at **each** trivalent vertex of $\Gamma$. Its choice may depend on the complete registration. If the genus of this rotation is $g$, its $f$ face vectors span at most $f-1$ abelian relations, since their total is zero. The graph rank is $\beta$, giving remaining rank at least
\[
                           \beta-f+1=2g .
\]
Here the prior hypothesis is that the other projected relations are elliptic or from the single original $PQ$ face. Thus the new set could kill everything only on a planar underlying graph. There are exponentially many such $\Gamma$ with a marked original one-face order: a rooted plane graph of bounded degree and $h$ edges has an exponential tree, corner-position and noncrossing cotree code. On each trivalent vertex there are at most two original rotations to specify, and one origin recovers the numerical full-cycle labels.

This statement also covers any number of fixed global sign choices $P^{\pm1}Q^{\pm1}$ and their powers. Up to reversal and conjugacy they supply only the original $PQ$ system and the single other $PQ^{-1}$ system. To escape this projection with a nonuniform rule, its rows must give independent graph classes beyond these face vectors. Changing the word representatives by conjugation, or changing only a bounded number of native transitions, has the rank effect quantified above.
