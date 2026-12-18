# Eliminating both fibre permutations in the three-block action

Use the [four-permutation return](four-fibre-permutations-and-a-quadratic-return-on-a-three-sheet-path.md) of the flag mother $\Gamma=A_4*_{C_3}S_3$. Take $m=2s+1\ge3$, $A(i)=-i$ and $B(i)=1-i$ on the numerical fibre $\mathbb Z/m$. Allow **all** $P,Q\in S_m$. Read paths left to right, and use ordinary function notation for their action. The extra return word is
$$
                A\,P B P^{-1}\,Q^{-1} A Q\,B .
$$
Put
$$
   X(i)=P^{-1}(B(P(i))),\qquad Y(i)=Q(A(Q^{-1}(i))).
$$
The permutation of the return is $R(i)=B(Y(X(A(i))))$.

Here is an exact weighted count using only matchings $X,Y$, each with one fixed point. In a union of two matchings omit fixed loops and retain parallel edges. For each component $C$ of $B,X$ put $d_C=\lfloor |C|/2\rfloor$ and set
$$
              w(B,X)=\prod_C {\rm Cat}_{d_C}.
$$
Use the same definition for $w(A,Y)$. Give each $X$ edge and each $Y$ edge its own free letter with opposite orientations inverse. The two fixed steps read 1, and all $A,B$ steps read 1. Impose the following words.

* Read once around each alternating cycle of $B,X$ and each alternating cycle of $A,Y$. Paths give no words.
* Starting once per cycle of $R$, read the $A,X,Y,B$ walk until its first return under $R$.

Write $G(X,Y)$ for this presentation.

The number of numerical pairs $P,Q$ passing the entire Schreier test is
$$
            H_m=\sum_{X,Y:\ G(X,Y)=1} w(B,X)w(A,Y).
                                                               \tag{1}
$$
In particular $S_{72m}\ge H_m/1728$. Both weights together are at most $4^{m-1}$. The group in (1) has exactly $m-1$ generators and total word length at most $3(m-1)$, before free reduction. This removes the restrictions on the orders of the original two fibre permutations.

## The forced forests

Contract the path of $A,B$ after filling their individual returns. Write $g_u$ for the label on the $P$ step ending at $u$. Its cycle relations are the cyclic products of the $g_u$ in forward $P$ order. The walk defining $X$ from $i$ contributes
$$
                       g_{P(i)}g_{B(P(i))}^{-1}.                \tag{2}
$$
Consider the graph with vertices the $P$ cycles and one edge per transposition of $B$ between its incident cycles. Keep its single fixed site as a marked half-edge.

If the graph contains a cycle, the filled stabilizer has a nonzero binary character. Give $g_u$ equal additive values over $\mathbb F_2$ at the two ends of every $B$ pair. Then (2) vanishes identically, and the other bank can be set to zero. In a connected component on $a$ vertices with $e$ edges and $b\in\{0,1\}$ marked half-edges, there are $e+b$ unknowns and $a$ equations. This immediately excludes $e+b>a$. For $b=0,e=a$ a nonbipartite cycle could give full rank over the rationals. Over $\mathbb F_2$ the sum of the equations vanishes in this case, so a nonzero binary character always exists.

Thus passing forces a forest. Its ordinary edges connect distinct cycles and no two of them are parallel. The same argument for $Q^{-1},A$ forces a second forest. It applies to inverse steps by reversing the cycle words and inverting their labels.

## Elimination in an arbitrary group

On each $P$ cycle integrate the labels in an arbitrary group:
$$
                    g_{P(i)}=t_i^{-1}t_{P(i)}.
$$
This is possible by the cycle word, with one free left multiplier per cycle. In each tree fix these multipliers successively so $t_{Bu}=t_u$ on every ordinary edge. There remains one simultaneous left multiplier per tree. Now (2) is $t_i^{-1}t_{X(i)}$.

The components of the graph of $B,X$ are exactly the trees viewed on their incident sites. To prove this, each $B$ step across a tree edge has a corresponding $X$ step across that same edge, between the two predecessor sites. An alternating circuit projects to a closed walk on the tree. Each projected edge used must occur twice, once in each matching. Consequently the set of sites of the circuit contains both $u$ and $P^{-1}(u)$ whenever it uses the tree edge at $u$, and membership of these two sites is equivalent for every ordinary incidence. With one marked half-edge at most one of these comparisons is missing, leaving the entire $P$ cycle connected by the others. Membership therefore propagates throughout the tree. Each tree without a marked half-edge is a union of circuits, hence just one circuit. The tree with the mark contains the fixed points of both $B,X$ and must consist of the unique path, possibly a singleton.

Conversely, integrate the $X$ labels on this path or circuit, with neutral $B$ steps. Exactly the stated alternating cycle words are needed for consistency, and the result is unique up to one left multiplier per tree. The formula for $g_{P(i)}$ then recovers the original labels uniquely. These mutually inverse word substitutions respect all $R$ words. Applying both banks proves the group identification without abelianizing the test.

## Exact multiplicity

Work on one prescribed component of $B,X$. On a path, distinguish its unique $B$-fixed site. On a circuit, distinguish the least numerical site. A tree of $P$ cycles with this distinguished site determines a rooted ordered tree of $d_C$ edges. Root it at the cycle of the distinguished site. In the marked case start its child order after the fixed half-edge. In the circuit case use the distinguished ordinary incidence as the first child edge. At all other vertices read the children after the parent incidence. Use forward cyclic order at every vertex.

Conversely any rooted ordered tree with that many edges determines the abstract sites at incidences and the cyclic permutations $P$ just specified, adding the marked half-edge in the path case. Pair opposite incidences by $B$. The preceding component proof gives the prescribed type of path or circuit for $B,X$. There is exactly one identification with the given numerical component taking the distinguished site to its prescribed location. The two alternating steps propagate this identification, starting with the unique possible edge in a path or with the $B$ edge in a circuit. This includes the one-vertex path and the two-site circuit. Thus the count per component is $\mathrm{Cat}_{d_C}$ independently. The same argument applies to $Q^{-1}$. The numerical $A,B$ have trivial joint centralizer and the original transfer loses at most 1728 readings. This proves (1).

## The two limiting ranges and the exact identity return

Write $u,v$ for the numbers of alternating circuits of $B,X$ and $A,Y$. There is one path in each bank, so the two forests give
$$
          k=|P|+|Q|=m-1-u-v,\qquad |P|=m-c(P).
$$
The sum of the $R$ rows vanishes in abelianization. Thus passing forces $c(R)\ge k+1$. Put $t=m-1-k$. At fixed $t$ there are at most
$$
        \min\big((k+1)m^{2k},\ 4^{m-1}m^{3t+1}\big)
$$
passing pairs. For the first bound use minimum transposition words. For the second, $R$ has at most $m^{2t}$ possibilities. In rightmost-first notation $R=BYXA$, so $XY$ is determined and differs from the full cycle $AB$ by at most $t$ transpositions. It has at most $t+1$ cycles. The involution $X$ inverts $XY$, and one image per cycle determines it. This also determines $Y$. Apply (1). The resulting exponential bounds whenever $\min(k,t)=O(m/\log m)$ cover unrestricted orders of the two fibre permutations.

For $R=1$ the answer in (1) is especially simple. Every possible pair has
$$
                 X(i)=a-i,\qquad Y(i)=a+1-i
$$
for some $a\bmod m$, since $XY=AB$ and $X$ reverses that translation. **All these pairs have trivial $G(X,Y)$.** Thus the identity-return total is exactly
$$
              \sum_{a\bmod m} w(B,X_a)w(A,Y_a).
$$

Indeed, omit even the alternating circuit words. The remaining presentation is the stabilizer of zero in
$$
 \Lambda=\langle A,B,X,Y\mid A^2=B^2=X^2=Y^2=1,\ XY=AB\rangle
$$
modulo based fixed-site returns of the four involutions. To see this, contract the $A,B$ path in the Schreier graph. The involution squares identify the two steps on each edge as inverses and the one-step returns kill all fixed loops. The relation $XY=AB$ gives exactly the one-lap $R$ rows.

Put $T=AB$, $W=AX$. Both $A$ and $X$ invert $T$, so $W$ commutes with $T$ and $A$ inverts both translations. With $B=AT$, $X=AW$, $Y=AWT$, the group is $\mathbb Z^2\rtimes C_2$ by substitution in both directions. The stabilizer is $L\rtimes\langle A\rangle$ for an index-$m$ sublattice $L$ of the translation group. Killing $A$ leaves at most $L/2L$. Since $m$ is odd, inclusion identifies this space with the full translation lattice modulo two. Each of $B,X$ fixes a site, so a translation conjugate of each fixes zero and is killed. Translation conjugation changes the translation coordinates of a reflection by even vectors. Their images after killing $A$ therefore give the two basis directions $T,W$ of $L/2L$, proving triviality.

In particular the largest possible $k=m-1$ forces $R=1$ and both paths connected. This is equivalent in the above formula to $a-1,a+1$ both units modulo $m$, by the two products $BX,AY$. The exact number at this $k$ is
$$
                     \mathrm{Cat}_s^2\ m
                  \prod_{\ell\ {\rm prime},\ \ell\mid m}(1-2/\ell).
$$

## A sharper bound away from the extremes

Put $r=m-c(R)$ and let $q$ count the alternating circuits of $X,Y$. At fixed $k,r,q$ an upper bound for (1) is
$$
             C^m m^{\min(k,r-q)},\qquad 2q\le r\le m-1-k .      \tag{3}
$$
For the first exponent, collapse each $B$ transposition to a separate name and keep one extra name for the fixed site. The $B,X$ circuits give cyclic orders of their collapsed names. Close the path through the extra name to a cycle. This gives a permutation of $s+1$ names with $u+1$ cycles, together with at most one bit per $B$ pair to specify the direction in which its two sites are encountered. These data recover all links of $X$, including its fixed end. The permutation has length $s-u$. Insert names in order of increasing value into cycle notation, either as a new singleton or after one of the previous names. There are exactly $s-u$ nonsingleton insertions, giving at most $2^{s+1}(s+1)^{s-u}$ records. Apply the same calculation to $A,Y$ and absorb the weights into $C^m$.

For the second exponent put $S=XY$, $T=AB$, $U=S^{-1}T$ in rightmost-first notation. Then $U$ is conjugate to $R$, and $S$ has $2q+1$ cycles since $X,Y$ have a single alternating path and every alternating circuit gives two cycles. Make one edge per site from its $S$ cycle to its $U$ cycle, ordering each star by its cycle. This graph is connected by $SU=T$. Its cycle rank is $r-2q$.

Encode an ordered spanning tree, numbers of extra ends in its corners, and the bijection of those ends across the two sides. The tree and the composition of at most $2m$ ends into at most $2m$ corners cost $C^m$ possibilities, and the bijection costs at most $m^{r-2q}$. One distinguished edge recovers all numerical names by $SU=T$. To recover $X,Y$ from $S$, select the one cycle belonging to their path, and pair the other cycles with equal lengths. This costs at most $(2q+1)m^q$ choices. The involution $X$ reverses the path cycle and exchanges each pair of cycles, reversing the order. One image per pair and one on the path suffice. Their number of choices is bounded by the product of the lengths of the cycles of $S$, at most $2^m$. Then $Y=XS$ is forced. This proves (3).

In particular the entire family has at most $C^m m^{(m-1)/2}$ successful inputs and the ranges $k=O(m/\log m)$ or $r=O(m/\log m)$ are exponential.

[Free-word substitutions, Catalan multiplicities and direct permutation checks](verify_schreier_fibre_forests.py)
