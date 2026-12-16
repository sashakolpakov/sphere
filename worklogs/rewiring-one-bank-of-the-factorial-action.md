# Rewiring the factorial permutation action on its existing sheets

For any permutation $f$ on $b\ge3$ columns, the construction below realizes a group presentation with one word for each cycle of $f$ on the existing $5b$ sheets. The other input is a permutation $u$ of the $2b$ old indices. Both inputs are recoverable from the resulting named action. A trivial presentation gives an unmarked sphere at $10b$ tetrahedra.

## Arrows and the two necessary equalities

Use indices $I=\{a_i,b_i:0\le i<b\}$, with subscripts modulo $b$. Let $\pi$ read $a_0,b_0,a_1,b_1,\ldots$ and $\tau$ read $a_0,b_{f(0)},a_1,b_{f(1)},\ldots$. There are sites $O_k,E_k$ for $k\in I$ and $T_i$ for each column. On old sites $x,z$ are involutions specified by $x(E_k)=O_{\pi k}$ and $z(E_k)=O_{\tau k}$. Both send $T_i$ to $T_{i+1}$. Set
$$
 y(O_{a_i})=T_i,\qquad y(T_i)=E_{a_i},\qquad
 y(O_{b_i})=E_{b_i},\qquad y(E_k)=O_{u k}.
$$
Only the last arrows differ from the [first repaired factorial action](two-simultaneous-return-substitutions-and-their-relations.md#a-factorial-family-with-an-exactly-prescribed-remaining-free-rank). Group words below are read from left to right along paths. Products of permutations in index formulas denote ordinary function composition. Write $c$ for the number of cycles, including fixed points.

Finite six-word quotient requires
$$
 c(u)+c(u^{-1}\pi)=c(u)+c(u^{-1}\tau)=2b+1. \tag{1}
$$
Indeed, $x$ and the unchanged forward $y$ paths already connect all sites, since $\pi$ is a long cycle. The same holds with $z,\tau$. We have $c(x)=c(z)=2b+1$ and $c(y)=c(u)$. On the $E$ sites the $xy^{-1}$ step sends $k$ to $u^{-1}\pi k$. Elsewhere it gives $b$ unchanged cycles of length three. The same calculation for $zy^{-1}$ uses $\tau$. Each connected three-colour permutation map on rows $1,x,y$ or $1,z,y$ must therefore have cycle sum $5b+2$ to have genus zero. These two requirements give (1).

Here is a rank justification of the necessity for finite quotient. In the four-matching bipartite graph on $2n$ vertices there are $4n$ edges. Let $F$ count two-colour circuits, $v$ count connected three-colour components, and $g$ be the sum of their orientable map genera. Summing Euler characteristics gives $F=2n+v-g$, since across the four triples there are $8n$ vertex occurrences, $12n$ edge occurrences and $2F$ face occurrences. The $v$ oriented component boundaries give at least $v-1$ independent dependencies among the $F$ return vectors over the rationals. Orient the bipartite component maps with signs from the four colour omissions, so each circuit has opposite coefficients in its two components. The graph of components meeting along circuits is connected: the four components through any site meet pairwise, and adjacent sites share components. Thus the dependency vectors have rank $v-1$, the incidence rank of this connected graph. The rational first Betti number of the full group is at least $(2n+1)-(F-v+1)=g$. Finite quotient implies $g=0$.

## The full group

Assume (1). For each $u$-cycle $C$ take a letter $t_C$, and put $t_C=1$ whenever $C$ contains an $a$-site. The presentation of the six-word quotient is
$$
 \left\langle (t_C)_C \ \middle|\ t_C=1\ (C\cap\{a_i\}\ne\varnothing),\
   t_{[b_i]_u}t_{[b_{f^{-1}i}]_u}\cdots t_{[b_{f^{-(d-1)}i}]_u}=1
   \quad\text{for each length-}d\text{ cycle of } f
 \right\rangle . \tag{2}
$$
Thus the cycle words run in $f^{-1}$ order. Conjugating or cyclically starting a relator elsewhere does not affect the presentation.

To prove this, denote by $d_k$ the intact forward path from $O_k$ to $E_k$, passing through $T_i$ for $k=a_i$. For each $u$-block introduce an auxiliary vertex and arrows $s_k$ from $E_k$ to that vertex. Imposing all monochrome $y$ returns is equivalent to expressing the new reverse arrow as
$$
 E_k\longrightarrow O_{uk}:\qquad s_k s_{uk}^{-1}d_{uk}^{-1}.
$$
In fact the intervening $d$'s telescope around each $u$-cycle. Conversely its cyclic $y$ relation defines the spokes successively from one freely chosen path to its auxiliary vertex; contracting one spoke adds no generator. All positive-bank and $xz^{-1}$ relations remain those with $u=1$. On the $E$ bank each original $\pi$ step from $k$ to $\pi k$ is now followed by $s_{\pi k}s_{u^{-1}\pi k}^{-1}$, and the same holds for $\tau$.

For either old circular walk, write $p_k$ for its path from a chosen start to $k$. After absorbing these prefixes into the spokes as $p_k s_k$, its new circuit relations impose its original full word and identify $p_k s_k$ across each $u$-block. This is the [single-family dual-tree elimination](exact-clock-insertions-in-the-six-word-action.md#sufficiency-with-the-old-words-retained) with successor $u^{-1}\pi$ (or $u^{-1}\tau$): there is one block vertex per $u$-cycle, one circuit per successor cycle, and one marked dart per old site. Equality (1) leaves exactly one fewer non-tree variable than circuits, with the dual edges connecting those circuits. Eliminating from the leaves leaves the full word at the root. One representative spoke per block is kept free in this calculation, so the two eliminations can be performed independently. If $q_k$ denotes the second set of prefixes, the two systems together impose equality of $p_k q_k^{-1}$ within each block. One representative spoke per auxiliary vertex then contracts.

Use the old quotient with both original full words restored. In its groupoid the first repair contracts the $b_i$ forward transports and all old $x,z$ transports. Its remaining edges $d_{a_i}$ run from the orbit of $i-1$ under $f$ to that of $i$, with sole relation $\prod_i d_{a_i}=1$ in numerical order. Take $E_{a_0}$ as the common start and denote the path to $a_i$ by $H_i$, with $H_0=1$. Each negative-bank step arriving at index $k$ appends $d_k$. At $a_i$ both prefixes are $H_i$. At $b_i$ the prefixes are $H_i$ and $H_{f^{-1}i}$. The discrepancy is therefore $g_i=H_iH_{f^{-1}i}^{-1}$. Normalize one $H$ in each $f$-orbit as a tree path. Successive substitution then makes the $g_i$ generators with just one telescoping relation per orbit, in inverse cycle order. Equating discrepancies on $u$-blocks gives exactly (2).

## Recovering the inputs

The sole $x$-cycle of length $b$ gives the $T$ sites in their numerical cyclic order. Choose its start in at most $b$ ways. The $y$ predecessor and successor of each $T_i$ give $O_{a_i}$ and $E_{a_i}$. Applying $x$ to these gives $E_{b_{i-1}}$ and $O_{b_i}$. Now $z(E_{a_i})=O_{b_{f(i)}}$ reads $f$, and $y(E_k)=O_{uk}$ reads $u$. Thus $K$ named input pairs of a fixed size satisfying (1) and giving trivial (2) yield at least $K/(48b)$ unmarked spheres with exactly $10b$ tetrahedra. [Mother-group counting dictionary](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)

In particular $u$ may fix every $a_i$. For a noncrossing partition of the $b$ numerical $b$-sites, let $u$ rotate each block in their numerical order. The second equality of (1) asks that after mapping $b_i$ to $b_{f^{-1}i}$ the cycles are still noncrossing with their prescribed rotations. Subject to this one further condition, (2) is the positive cycle presentation with one generator per block and one relator per $f$-cycle. Allowing $a$-sites in blocks permits additional generators to be pinned at the same tetrahedron cost.

## Matching inputs

For an involutive $f$, including fixed points, (2) can be read on the free generators of its transpositions. The two ends of a transposition give a letter and its inverse, fixed $b$-sites give the identity, and other equalities identify signed letters or set them to the identity. A connected set of signed identifications without a pin gives $\mathbb Z$ or $C_2$, according to its sign consistency. Different unpinned components give free factors. Thus a trivial quotient has every component pinned.

There are at most exponentially many named pairs $(f,u)$ in this case even if (2) is allowed to be finite. Record the two noncrossing permutations $u$ and $L^{-1}uL$ in the numerical order, where $L(a_i)=a_i$, $L(b_i)=b_{f(i)}$; then $\tau=L\pi L^{-1}$. Record also the fixed points of $f$. These records take $\exp(O(b))$ possibilities. One known site-image under $L=L^{-1}$ aligns the full cyclic block that contains it, since $L$ intertwines the two recorded permutations. Its reciprocal image is also known. Start this propagation at all $a$-sites and fixed $b$-sites. It follows precisely the signed identifications of (2): movements within a block and across a matching pair. Every pinned component is so decoded. Finite quotient allows at most one unpinned component, since the free product of two nontrivial factors is infinite. One additional site-image pair, at polynomial cost, starts that component as well. This bounds the matching subfamily. Formula (2) for longer cycles includes noncommuting word relations that are absent from this propagation.

A [focused orientation check](verify_one_bank_rewire_words.py) evaluates all six native words in $S_3$ on an input with two three-cycles. Opposite orders of its reduced three-letter relator have different values, and a second assignment detects the loss of a required block equality.
