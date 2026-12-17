# Independent half-turns in an ordered list of chunks

A single ordered mirror bouquet can realize a half-turn separately in every consecutive chunk. The full wrap inside each chunk costs one new generator. Both signs of its return can be computed, and **one fixed site in each chunk removes every one of the new generators**. This gives an arbitrary permutation action on the remaining named sites with two actual cap registrations, including permutations that transport sites between chunks.

Let the chunks have odd width \(w=2a+1\). Their sites are \((j,r)\), with \(0\le r<w\), and \(U\) advances \(r\) cyclically in its own chunk. Write \(n\) for the total number of sites and \(b(i)\) for the chunk of site \(i\). Let \(B\) be any permutation of the \(n\) sites, and put \(p=U^aB^{-1}\). On the two copies \(E_i,O_i\), numbered consecutively as \(2i,2i+1\), use the involution
\[
                 \mu(E_i)=O_{p i},\qquad \mu(O_i)=E_{p^{-1}i}.
\]
The [mirror bouquet](single-letter-eliminations-and-four-step-cap-bridges.md) has order \(2n-1-\mu(s)\). The upper rows join \(s\) to \(\mu(s)\) by the disjoint unshifted turns. For the lower rows translate by exactly \(w\) positions in a chunk of \(2w\) before applying \(\mu\). All costs below are \(O(n)\), independent of the number of chunks.

## Actual lanes for the wrap

In a disk the desired lower turns restrict to separate rectangles, one per chunk. To see this, first draw the identity matching between the increasing negative endpoints and the decreasing positive addresses. Between chunks, parallel separating arcs in their gaps cut off strips with the two corresponding endpoint intervals on their boundary. In one such strip, a half-turn exchanges its two half-intervals. Join the first half by parallel arcs on the disk. The two unused intervals are on opposite sides of these arcs. Add a three-dimensional one-handle with feet in those two regions of the disk. The other half uses parallel lanes through its tube. Their tips in the two feet can be placed in the induced opposite orders. This is a single orientable one-handle on the old material manifold for each chunk, and its new free generator is \(H_{b(i)}\). The wrap lanes in that chunk all carry it in the same direction. The disjoint chunk strips and all the curves use only linearly many incidences. Collar prisms around the feet, an annular tube with its parallel lanes and the new cap fans have linear total size. The original marked input lies behind the collar.

The permutation checker separates the lower positive and negative intervals into two disks. At the negative bank the outgoing lane ends run in increasing numerical order. At the positive bank they run in decreasing translated order. Each bank order is inverse to the order of the endpoints where its own turns start or finish. The connectors between them are exactly the parallel lanes just constructed. This also permits a restriction subdividing each bank and the original upper disk into the chunk strips. The same upper and lower curves still close in that restriction.

## Exact signed equations

Write \(x_i=u_{E_i}\), so \(u_{O_i}=x_{p^{-1}i}^{-1}\) after the upper rows. The even lower return advances its site by \(B=p^{-1}U^a\). If an odd site is reindexed by \(i=p^{-1}j\), its return advances by \(U^{a+1}p=B^{-1}\). Set
\[
 \epsilon_i=\boldsymbol1_{r\ge a+1},\qquad
 y_i=x_i H_{b(i)}^{\epsilon_i}\qquad(i=(j,r)).
\]
For each cycle \(D\) of \(B\), in its positive cyclic order, the two equations are
\[
            \prod_{i\in D}y_i=1,\qquad
            \prod_{i\in D}(y_i H_{b(i)}^{-1})=1 .
\]
Indeed the even wrap indicator is \(\epsilon_i\). The odd return has negative letters; reverse it, then rotate to start at \(x_i\). The gate immediately following that letter has site \(pB(i)=U^a i\), in the same chunk, and its odd wrap indicator is \(1-\epsilon_i\). This gives the second row, including its inverse sign. [Signed equations and disjoint turns](verify_half_turn_gates_in_ordered_chunks.py)

Suppose each chunk contains a fixed point of \(B\). Its two singleton rows give \(y_i=1\) and \(H_{b(i)}=1\). The two remaining rows on each orbit now agree up to their allowed inversion and cyclic rotation. Eliminating one site per cycle leaves precisely the original root and a free factor of rank \(n-c(B)\). One can cap all the even returns and only the required fixed odd returns to obtain the same group. The unused odd rows then remain available on the frontier. For an individual long cycle there are also two independent choices of cap side if both copies are used. Choosing which redundant curves to cap can affect the accessible boundary subgroup.

For example, take width three, fix the first site in each of \(h\) ordered chunks, and put two independently chosen \(h\)-cycles on their other two layers. The marked chart recovers both cycles because it recovers \(\mu\) and then \(B\). There are \(((h-1)!)^2\) such based inputs at linear size prior to any further filling. The exact residual rank apart from the original root is \(2h-2\). This family separates the order of the chunks on the input disk from the order of the sites on either long return.
