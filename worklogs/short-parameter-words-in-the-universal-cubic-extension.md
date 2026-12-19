# Short parameter words in the universal cubic extension

Use the [universal extension](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) inside the cubic mother $\Lambda=S_3*_{C_2}S_3$. We study the unknown permutation $K$ of a fixed sheet set under
$$
         K^2=YKZ,\qquad
         \langle x_s\mid x_s x_{Ks}=x_{Zs}\rangle=1.                 \tag{1}
$$
All permutation products act rightmost first. Fix $b$ blocks of $d$ sheets and two permutations $Y,Z$ taking blocks to blocks, transitive together. Fix the permutation $\kappa$ induced by $K$ on blocks. On the arrow from block $i$ to $\kappa i$ let the transport of $K$ be a prescribed word $W_i$ in **arbitrary unknown permutations** $\pi_j\in S_d$ and their inverses, with arbitrary fixed coefficients in $S_d$. Each transport may use up to $\ell$ variable letters. The coefficients, words, number of unknowns, number of blocks and block actions may all vary with $d$.

**Theorem.** Put $L=3\ell$. Suppose $d\ge8(L+1)9^L$. Let a nonempty stock of assignments satisfy the permutation equation in (1), and assume that at least one assignment has no nonzero rational character of the group in (1). Require the following local richness. For each block $i$ separately, on the variables appearing in $W_i,W_{\kappa i},W_{\zeta i}$, where $\zeta$ is the block action of $Z$, every prescription of at most $L$ variable arrows in total must extend to a stock member. Prescriptions must be partial bijections for each variable.

Then the number of different $K$ obtained even on evaluating these words on **all assignments** is at most
$$
                           d^{2(L+1)b9^L}.                          \tag{2}
$$
In particular this inventory is $\exp(o(bd))$ when $3\ell\le(1-\epsilon)\log_9 d$ for any fixed $\epsilon>0$ as $d\to\infty$. This holds uniformly in $b$. In fact one only needs to extend the entries queried on one traversal of a numerical equation from one sheet, over arbitrary assignments of its variables. The local condition holds for independent arbitrary choices in $S_d$ or $A_d$, since two unused sheet images suffice for a parity adjustment. It also permits correlations between variables that do not occur in the same equation.

This rules out a direct factorial gain by substituting arbitrary short signed products of free permutation parameters in the block transports of $K$. In particular even a stock of changed parameters which fails the group test almost everywhere has small image if the entire stock solves the numerical equation, has the stated local richness, and has one pass. No restriction on the coefficient group, orbit sizes of the individual parameters, or number of uses of a given variable across blocks is needed. The proof uses no Euler count. The estimate is for a fixed template, so varying the template must be counted separately. Thin stocks with correlated prescriptions on variables in one equation are outside the hypothesis.

## A local cancellation lemma

Write paths in traversal order. Suppose a word of at most $L$ variable letters with arbitrary constants is always the identity on the stock, with the richness condition on its own variables. There is a prescribed pairing of all variable occurrences, independent of the assignment, obtainable by deleting successively adjacent inverse letters after changing some intervening constants to the identity. The total cost of the changed constants, measured by the sum of their support sizes at the moments they are changed, is at most $9^L-1$. Consecutive constants may always be multiplied for free. In particular for **any** assignment, at all but at most $9^L-1$ starting sheets, these paired letters traverse the same variable arrow in opposite directions after the intervening subpaths cancel.

First observe that the word is the identity on **all assignments**. Any single nonclosed traversal would query at most $L$ variable arrows in total, including those read backwards. Extend that prescription to a stock member, yielding the same nonclosure there.

For the proof let $E$ be the cost paid so far and $m$ the current number of variable letters. At most $E$ sheets can be moved by the current word on any assignment, since each coefficient edit affects only the preimage of its support. We maintain $E+1\le9^{L-m}$. Suppose $m>0$. Call a gap between consecutive variable letters critical if they are opposite occurrences of the same variable, with no other variable between. Sort the support sizes of the intervening constants at these gaps as $s_1\le\cdots\le s_h$.

There must be some $j$ with $s_j\le8j(E+1)$. Otherwise construct $E+1$ simultaneous nonclosed paths, as follows.

* For each path choose the incoming and outgoing sheet at every constant, including the initial and final ones. At a constant $c$ the pair has the form $(u,cu)$. Choose the pairs at critical gaps first in the sorted order above, using moved points, then the other pairs, allowing fixed points. Each pair must avoid all sheets used by every earlier pair across the paths.
* At a critical gap of rank $j$, fewer than $j(E+1)$ pairs have been used. Their union and its preimage under $c$ forbid fewer than $4j(E+1)$ choices of $u$. At the other gaps fewer than $4(m+1)(E+1)$ choices are forbidden. Hence the selections exist by the supposed strict inequalities and the hypothesis on $d$.
* Now prescribe the variable moves joining successive pairs along each path. A collision of two domains or two images for the same variable would require a shared sheet across two pairs, or a fixed point inside a critical pair. Both are excluded. Equal sheet names in a noncritical pair can serve as an image and then a domain of the same variable, which is allowed. There are at most $m(E+1)\le L9^L$ prescriptions. Complete these partial bijections arbitrarily. The resulting $E+1$ starting sheets are distinct and each endpoint differs from its start, a contradiction.

Take such a $j$ and select at least $\lceil j/2\rceil$ disjoint adjacent pairs among the first $j$ critical gaps, by alternating on each consecutive run. Erase the intervening constants of the selected pairs and cancel them. At least $j$ variable letters disappear, and
$$
                   E_{\rm new}+1\le(1+8j^2)(E+1)\le9^j(E+1).
$$
This proves the invariant. Continue to zero letters. For any assignment, even outside the stock, discard all starting sheets whose current path encounters a changed value at any deletion step. The sum of the support sizes bounds their number, by bijectivity of each prefix at the step concerned. All remaining paths realize the asserted free cancellations. The last coefficient need not be the identity on the discarded sheets.

## Folding the sheet paths of one passing assignment

Use a single assignment with the stated rational rank condition. For the numerical equation at block $i$ follow $K,K,Y^{-1},K^{-1},Z^{-1}$, in that order. These moves return to block $i$ since the stock is nonempty. The variable words come from $W_i,W_{\kappa i}$ and the inverse of $W_{\zeta i}$. Apply the lemma separately to each of these $b$ words. In each block call the discarded starting sheets bad. The pairing of the occurrences will be used on all sheets.

Form the graph of the block permutations $K,Y,Z$, with a separate directed edge at each block for each generator. Subdivide each $K$ edge into the constant and variable steps of its prescribed word, using private interior vertices and including identity constants at empty gaps. Orient a variable edge according to the positive variable even if the path takes it backwards. Make a graph over this one with $d$ vertices at each original or interior vertex, using the actual permutation transport on each step. Collapse all the constant steps, including all $Y,Z$ arrows, to points. By transitivity of $Y,Z$ all the original sheets now give a single root. The resulting connected graph consists of loops of variable steps, one loop for each $K$ arrow on a sheet, with an empty loop permitted. Each of its rational cycle vectors is a linear combination of these loops.

The $bd$ numerical equation paths also span this rational cycle space. Indeed their vectors are the sums of the $K$ loops with coefficients given by the rows
$$
                        e_s+e_{Ks}-e_{Zs}.
$$
These span $\mathbb Q^{bd}$ since there is no nonzero rational character. Only the one assignment has been used in this argument.

For every good starting sheet of every equation, fold the paired variable steps in order of deletion. The two steps traverse opposite directions of edges of the same variable with the same numerical input on the positive orientation. When they become consecutive they share a vertex. Identify the directed edges, including their other endpoints, if they have not been identified already. Previously folded pairs cause no problem since their connecting subpaths already cancel in the quotient. Each such fold induces a surjection on cycle spaces. A path switching between the newly identified endpoints can be lifted by inserting the path back through one edge and out along the other, which contributes zero to the image vector. Once the good paths have been folded they contribute zero. The remaining graph has cycle rank at most the number of bad paths, at most $b9^L$.

Next impose each formal pair on **all** sheets by identifying the two corresponding positive variable edges on equal input sheets. No pair changes the variable name. For a fixed pair the input on the first occurrence in the equation path ranges over every sheet exactly once as the start varies, also for an inverse occurrence. Thus at most $L b9^L$ individual identifications are still needed, accounting for all pairs in the bad paths. One such identification can now equate two edges that do not meet. It increases cycle rank by at most one because the edge count falls by one and the vertex count falls by at most two. Write $R$ for the final cycle rank. We have proved
$$
                            R\le (L+1)b9^L.                           \tag{3}
$$

## Counting unrestricted evaluations from the folded graph

Make the same formal graph just on the blocks. Collapse constant edges, identify the paired variable edges respecting positive orientation, and call the resulting connected graph $\Delta$. Write $r$ for its root. In fact $\Delta$ is a **tree**. The rational rank condition passes to blocks since a nonzero rational character there would lift to the same character constant on each block. On the blocks all equation paths fold completely, as every constant has been collapsed and hence all the prescribed cancellations are genuine. The same cycle space argument gives rank zero. Its combinatorics are independent of the assignment. The graph from (3) has $d$ edges per edge of $\Delta$. Indeed the identifications equate exactly matching input sheets on copies of the same positive variable, and involve no further fold.

The vertex identifications are also independent of the assignment. At the sources of paired edges they identify equal sheet names. At their targets they again identify equal sheet names since they pair the same variable on **all** input sheets. All other vertex identifications come from constant transports. Over $r$ there is one vertex. Over each $v\ne r$ write the vertex count as $d-e_v$. Thus, by subtracting vertices from edges and adding one,
$$
                              R=\sum_{v\ne r}e_v .                \tag{4}
$$

Here are coordinates that make this rank useful for the count. View the vertex identifications over $v$ as a graph whose nodes are the original block-level vertices over $v$. An identification carries a prescribed bijection between the two sheet sets, either a coefficient or the identity at two equated edge endpoints. Choose a spanning tree of this graph and transport the sheet names along it, using fixed choices independent of the parameters. Every remaining identification is a permutation in these names. Their joint orbits are exactly the $d-e_v$ vertices above $v$. Thus the union of their supports has size at most $2e_v$ because a nonsingleton orbit of size $p$ costs $p-1$ in $e_v$. Any path of these identifications at $v$ also has support within this same union.

For each edge of $\Delta$ choose one original representative. At its ends the chosen names give a sheet permutation for this edge depending on the parameters. To use a different occurrence, move to the chosen representative by endpoint identifications and back at the other end. This is exact since paired edges have identical positive transports. Thus the original $K$ words are recovered as paths on $\Delta$, using these representative edge permutations interspersed with **fixed** local changes of sheet name at vertices. These changes include the original constants and the paths needed to use a representative. At a nonroot vertex all of them are supported on the set of size at most $2e_v$ above. At the root we retain every local change in its original known coordinates, with no support requirement.

For an arbitrary evaluation, make one further change of coordinates per vertex, fixed to be the identity at the root, to make the edge transports on $\Delta$ the identity. This is possible by propagating coordinate changes outwards from $r$. At each nonroot vertex, the local changes are all conjugated by the same coordinate change. Record just its values on the common support set. These determine every conjugated local change on all sheets because the complement of the new support is fixed. The decoded paths from root to root give the original transports with their original endpoint names. Consequently the number of outputs is at most
$$
            d^{2\sum_{v\ne r}e_v}=d^{2R}.
$$
This and (3) prove (2). The estimate has no factor for the number of assignments yielding an output or for the many times one edge or local permutation can be traversed.

There is also a fixed comparison output. In the tree coordinates set all nonroot changes to the identity while keeping the root changes. An evaluation can differ from this comparison on a path only at a start that meets one of the transported supports. Thus a transport $W_i$ with $m_i>0$ variable letters differs on at most $2(m_i-1)R$ sheets. The estimate is local to that word and can be sharpened by summing the support bounds only at its actual interior visits. Even when the estimate is large because one defective vertex is used repeatedly, its data still have to be recorded just once.

[Checks of the cancellations, sheet folds and reconstruction](verify_short_parameter_words.py)

The checker first tests the nonclosure witnesses and cancellation procedure. It then uses the [two passing eight-letter solutions](independent-solutions-of-one-connected-twisted-square.md) and a word that selects one or the other according to the two preimages of $\{0,1\}$ under a free parameter. Each excursion in this word is a conjugate of the transposition $(0\,1)$, so its formal pair is supplied directly. For degree eight the checker verifies every supported pair and reconstructs the output from the leaf coordinates. At degree 256, eight bad starts suffice to leave rank seven after good folds and rank 32 after completing all folds. These examples test the folding and reconstruction with explicit reductions. They do not invoke the much larger sufficient degree in the theorem.

## Sparse stocks and the rank of the remaining relation words

Here the stock can be arbitrary, with **no extension hypothesis**. We require the numerical equation on each assignment being counted. We allow even the rational rank condition to fail, at a measured cost. Fix the parameter words as before, with $n=bd$. This argument also works without transitivity of $Y,Z$.

At one assignment give each arrow of each variable permutation a distinct free generator. Use the same generator wherever the same arrow occurs, with negative sign for a backwards traversal. Constants read the empty word. Let $w_s$ be the resulting word on the actual $K$ path from $s$. One may first supply a list of known arrows, recording them explicitly or by any other code, and let all these arrows also read the empty word. Define
$$
  H=\langle w_s:s\in[n]\rangle,\qquad
  J=\langle w_s w_{Ks}w_{Zs}^{-1}:s\in[n]\rangle\ \le H
$$
as subgroups of the free group. Write $\delta$ for the rational corank of the matrix with rows $e_s+e_{Ks}-e_{Zs}$, and $g$ for the free rank of $J$.

**Bound.** Suppose there are at most $2^C$ possibilities for the supplied data and $g+\delta\le M$ throughout the assignments being counted. Then
$$
               \#\{K\}\ \le\ 2^{C+(2\ell+1)n}\,d^{\ell M}.            \tag{5}
$$
For example $g$ is at most the number of lifted equations whose words do not freely cancel. One can also use a small subgroup rank when many lifted words remain. In the [sparse check](verify_short_parameter_words.py) all eight equations have nonempty reduced words, but the two $K$ words are $ab$ and $ba$, both also appearing among the relators. Thus $g=h=2$ in that example, and one queried path already supplies every letter. For fixed $\ell$ and $C=O(n)$ the bound is exponential whenever $M=O(n/\log(2d))$.

To verify (5), let $h$ be the free rank of $H$. Send the basis vector $e_s$ of $\mathbb Q^n$ to $[w_s]$ in $H_{\rm ab}\otimes\mathbb Q$. This surjects, and the images of the numerical rows lie in the image of $J_{\rm ab}\otimes\mathbb Q$. Therefore
$$
                              h\le g+\delta .
$$
It matters here to abelianize $H$ itself. Its image in the abelianization of the ambient group might be smaller.

In the Schreier graph of $H$ read the freely reduced $w_s$ from the basepoint. Their union $U$ is a connected finite graph of rank $h$. Indeed it contains the generating loops, and its loop group injects by reading edge labels since reduced paths read reduced words. This also proves the free rank interpretation by choosing a spanning tree. The same argument applies to $J$.

Select a reduced $w_s$ whenever its path uses an edge outside the union already selected, starting with just the basepoint. Each selection increases the cycle rank. Otherwise the new edges would be a forest attached at single vertices of the old union, which a reduced based loop cannot enter and leave. Thus at most $h$ selected paths cover all the edges of $U$. In particular every generator appearing in **any** reduced $w_s$ appears on at least one of these paths.

Mark the selected starting names by $n$ bits. In name order give the successive query answers on their original paths, at most $\ell M$ values in $[d]$. Executing those paths in order recovers every queried arrow, even when read backwards. Add these arrows to the known list. All $w_s$ now freely reduce to the identity, since erasure is a homomorphism and all letters of their old reduced words were erased. For each $K$ path mark the start and end of each outermost cancellation interval by two bit masks on its query positions. Skipping that whole interval has no effect on the actual sheet. The first and last traversals use the very same arrow in opposite directions. Every remaining query uses a known arrow, so the decoder can evaluate the output from its original start. This proves (5).

### Consequence for tables

A call in the [table model](latin-square-parameters-in-the-cubic-mother.md) travels from list $i$ of a record to list $j$. Give each record a central name by its port in list 1. For each list the map from port name to central name is a permutation. A call is one such arrow followed by the inverse of another. The free labels above then agree with the port-edge labels of that model. One may keep even the arrows from list 1 as labelled steps. Thus (5) applies with $2\ell$ in place of $\ell$, irrespective of the number of lists. It needs neither the uniqueness of records from pairs of ports nor any extension property.

If two ports determine an allowed record, one can retain $d^{\ell M}$ in (5). Record only the final answer to each selected call, since its input and output determine both port edges. The two masks now have $2\ell$ positions each. In particular, once the table argument has supplied data leaving at most $ed$ nonreducing equations, the same conclusion applies with $\delta=0$ on rational rank alone. This last statement does not assume triviality of the whole group in (1).
