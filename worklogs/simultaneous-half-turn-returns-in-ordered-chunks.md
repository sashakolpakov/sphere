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

## Four actual cap disks for two independent clocks

Specialize to width three, where the first address is fixed at every name \(x\) and the other two act by full cycles \(A,P\) on the names. Use the chunk-strip restriction inside the original disks. The two relative height systems \(v_{x,1},v_{x,2}\) can be normalized by \(v_{0,1}=v_{0,2}=1\), with all other letters independent. Set \(v_{x,0}=1\) and write \(y_i=v_{B^{-1}i}^{-1}v_i\). This is a free basis change by taking successive prefixes along each cycle. Put \(g_x=v_{x,1}v_{x,2}^{-1}\).

Call the even and odd lower orbital caps at address \(r\) respectively \(E_r,O_r\). In \(E_r\) the name visits advance by its own clock. In \(O_r\) the names advance by the inverse of the clock on address \(r-1\) modulo three. Start each at name zero. Each visit has two turns, the first after traversing the original letter strip and the second after traversing its connector. Their numbers are \(2\operatorname{pos}(x)\) and \(2\operatorname{pos}(x)+1\). The front and back sides are numbered 0 and 1 as in the sewing routine.

| Path | Starting cap, side, turn parity | Ending cap, side, turn parity | Length | Word in cap gauges |
|---|---|---|---:|---|
| Positive copy | \(O_2,1,0\) | \(E_2,0,1\) | 3 | \(g_x\) |
| Negative copy | \(O_0,0,0\) | \(E_1,1,1\) | 3 | \(g_x^{-1}\) |
| First-clock rung | \(O_2,1,1\) | \(E_1,1,0\) | 4 | \(1\) |
| Second-clock rung | \(O_0,0,1\) | \(E_2,0,0\) | 4 | \(1\) |

All endpoints in a row use the same name. Each pair of counterpart disks is registered on the gaps between its signed ports. The rung sends \(j\) to \(1-j\bmod 2h\) in these turn coordinates. The two signed paths, if both oriented from the first-clock end toward the second-clock end, have the same word.

For the signed paths use one connector lane between the two cap spokes. At an odd numerical site \(2i+1\) its negative endpoint lies between even endpoints \(2i\) and \(2i+2\) within the chunk where the path uses that neighbour. The left choice gives the two running prefixes with terminal potentials \(v_{U^{-1}i},v_i\); the right gives \(v_{U^{-1}i},v_{Ui}\). Take the left choice at address two and the right choice at address zero. For a rung take the unused turn parity on both disks and go through two original mirror rungs between the cap spokes. The opposite shifted turns lead to the original bank at the same name. Its unshifted upper sector goes to the other cap in reverse cyclic order. The endpoint prefixes have the same terminal potential. At every cap choose its starting potential as gauge.

The checker builds the full signed ribbon in both height systems and applies a joint no-reuse and noninterleaving test to all internal turns. The interiors of the four caps remain available for subsequent routes. [Actual disjoint paths and both orientations](verify_four_cap_disks_for_two_independent_clocks.py)

## One common cap for the returns of the small clock

There is a different use of the four-turn returns when \(A\) consists of \(k\) disjoint transpositions on the consecutive name pairs \((2j,2j+1)\). Take any cyclic order of the \(k\) pair names. Let \(P\) visit all the even representatives in that order and then all their odd partners in the same order. Thus \(P^k=A\). There are \((k-1)!\) such full clocks before allowing any further phase choices. Keep the numerical order of chunks on a single input disk.

Attach the upper and even lower returns, the dummy pins, and the large odd \(P\)-return. Leave the \(k\) odd \(A\)-returns \(L_j\) open. Their signed words are consequences of the even rows and pins. Each \(L_j\) has four traversals, two old letters and two connectors. One may replace the separate caps by **one simple null-word circuit of length \(8k\)**. Its new cap visits the \(k\) returns in the order of the full clock \(P\), with their physical voltages transported to one common base.

To construct it, use the positive signed path from each even representative to the big even \(P\)-cap as in the four-disk table. Omit its spoke in the as-yet unsewn \(L_j\)-cap. At that end the remaining two-step branch lands immediately beside the appropriate turn of \(L_j\), on its side 1. Use the copy of the even numbered connector neighbouring that turn. It is distinct from the odd numbered connector along \(L_j\) itself. The other branch endpoint is the indicated even \(P\)-cap. Draw the root of a star in that cap. The \(k\) branches have disjoint interiors and approach their own returns on the prescribed side. Their order around the star is the first half of the \(P\)-cycle, up to reversing the contour orientation.

Use two parallel lanes of each branch. Follow the boundary of its star thickening on the side which makes one tour of every \(L_j\). This is the outer boundary of a connected planar neighbourhood of the star with the \(k\) terminal annuli. Equivalently, in cyclic order at the root, follow the first copy of each two-step branch outward, make its four-step circuit, and take the other copy back. There are \(8k\) traversals, and the word is a product of conjugates of the redundant rows. The checker duplicates the two strips of each branch, tests every disk turn of this single circuit and verifies its full nonabelian word and cap prefix transport. The star root takes up one contiguous half of the original \(P\)-cap, so all the unselected partners remain in one complementary sector there.

This operation does not separately cap the \(k\) return circles. For example, with seven transpositions the native free rank apart from the original root is 20. In one checked order the boundary image after the common cap has binary ranks 13 and 7 on two components, and rank zero on the rest. After identifying the two heights within each pair and killing the small-clock heights, the image of the six remaining independent pair heights lies on a single component. Determining a simultaneous inexpensive filling for these last heights is separate from the common-cap construction. [One oriented outer perimeter in the actual signed ribbon](verify_one_root_ordered_cap_for_small_clock_returns.py)

## Two upper bands per numerical step of the small clock

The first clock can be killed separately on the upper disk whenever its cycles are consecutive numerical intervals. This works for **every** second permutation \(P\). More generally, for each \(x>0\) with \(A(x-1)=x\), there is a simultaneous two-band cap reading \(v_{x-1,1}^{-1}v_{x,1}\). The cap uses the unsplit numerical chart. One may keep or omit any redundant odd lower caps after the fixed-point pins.

Write \(z=6x\). The two bands are the last copy of \((U,z,+,e)\) and the first copy of \((U,z+2,+,e)\), with copies ordered as in the cut along the upper rows. The first has empty word because its site is fixed at address zero. The second is the increment of \(3x+1\). To verify closure directly, the upper pairing satisfies \(\mu(z)=z+3\) and \(\mu(z+2)=z-1\). The first equality uses its fixed predecessor at address zero. The second uses \(A^{-1}x=x-1\) at address one. In the mirror rotation the positive indices are in reverse \(\mu\)-order and the negative indices are in numerical order. Cut the two upper pairs and insert their cap spokes. The two disks carrying the turns have the following cyclic lists. The entries are offsets from \(z\), a sign and a band role, and a star is the spoke inserted at an upper cut.

| First octagon | Second octagon |
|---|---|
| \((0,+,e),(0,+,r),(-1,+,e),*,(2,-,e),(2,-,r),(3,-,e),*\) | \((3,+,e),(3,+,r),(2,+,e),*,(-1,-,e),(-1,-,r),(0,-,e),*\) |

The negative end of each chosen band and the positive end of the other occur in one octagon. These two turns close the curve. Their address windows are disjoint for distinct \(x\), so all curves close in distinct pairs of disks. They use no lower bank. Any further curve avoiding the displayed octagons can be included in the same batch. For \(k\) consecutive cycles of width \(L\), the \(k(L-1)\) rows set all normalized first-clock potentials to the identity at total cost \(O(kL)\). The upper rows alone do not impose relations on the \(k\) block heights of the second clock. [Exact signed rows and private octagons](verify_adjacent_steps_of_the_small_clock.py)
