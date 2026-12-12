# How many additional tetrahedra name the surviving knot contacts?

Use the dense fixed-knot comb with \(j\ge1\) matching contacts, \(m=4j+4\) modules and a fixed triangulated base knot pair of \(q\) tetrahedra. The forward-edge cuts give a sphere of size

\[
                       N_0=q(104j+108).
\]

This is exactly \(qj\) tetrahedra above the positive-genus starting cover. Every old matching edge survives, the full target order is readable, and the target of source 1 is identified by the tripod. Each actual contact has 224 independently readable states at its two ends, chosen before the cuts. [Construction of the comb and its slot inverse](keeping-every-matched-edge-in-the-fixed-knot-sphere-cover.md)

**No further tetrahedra are required to identify all the actual partners for \(j\le611\).** Given the target of source 1, rank the remaining permutation among \((j-1)!\) possibilities. Write that rank in \(j\) base-224 digits in target order. Before cutting, set the two end slots on the pair incident to each target to its digit. The encoder knows the input and hence knows the two ends of each pair. After cutting, the tripod and the slots recover the entire permutation and associate each original source with its surviving edge. The check is \(610!\le224^{611}\) and \(611!>224^{612}\). The ratio \( (j-1)!/224^j\) is increasing after \(j=224\), and the smaller sizes fit too. At 612 only this particular native register with no further information first falls short.

For arbitrary \(j\), the same calculation names source 1 and any \(k\) specified other sources if \((j-1)_k\le224^j\), by ranking the ordered distinct targets after removing the first. For example this gives 889 specified source partners at \(j=1024\), while all 1,024 edges survive. For large \(j\) the maximum such \(k\) is \((\log224+o(1))j/\log j\). Indeed at that scale \(k=o(j)\) and \(\log (j-1)_k=k\log j+O(k^2/j+k/j)\). The numerical decoder reads the joint slot string, so each named source does not need its own distinct local tag.

A choice of the flag's **location** can carry another \(104j+108\) states if the output is to be read with one flag. One agreed flag of the base tetrahedron table has one lift for each sheet. A fixed base path identifies those lifts with the meridional fibre. The native action canonically identifies the central tripod sheet outside the eighteen-cycles, and the ordered generators act transitively. A breadth-first traversal starting at that sheet with a fixed generator order gives an intrinsic numbering of every sheet. Put the flag on the lift with the required number. Its base image is still the same agreed flag, so the reader first recovers the projection and then the sheet number. This improves the cutoff from 611 to **622 with the chosen flag**, since \(621!\le(104\cdot622+108)224^{622}\) and the opposite inequality holds at 623. The flag-location digit is lost if the flag is forgotten. The 611 statement uses the contact-end digits alone and can use one agreed lift convention for every input.

## A finite-size price allowing any prescribed ambiguity

Write \(S_n\) for the number of unlabelled \(n\)-tetrahedron generalized triangulations of \(S^3\). Define

\[
 B(n)=\sum_{a=1}^{n}S_a,\qquad I(M)=\min\{n:B(n)\ge M\}\quad(M\ge1).
\]

Fix an integer \(1\le L\le j!\). A record is a closed sphere with one tetrahedron flag. It retains the physical comb, directly or as a recoverable flagged donor. Its decoder returns a list containing the original source assignment, of size at most \(L\) per flagged output. All alphabets and codebooks may depend on \(j,L\) but are agreed in advance. Apart from the flag, every input-specific piece of information has to be in the output. Let \(T(j,L)\) denote the least worst-case size of such a record for all \(j!\) inputs. Put

\[
     J=\left\lceil\frac{j!}{L}\right\rceil,\qquad
     D=\left\lceil\frac{(j-1)!}{L\,224^j}\right\rceil .
\]

There is an actual construction costing at most \(N_0\) for \(D=1\), and otherwise at most \(N_0+4+I(D)\). Given the first target, rank the rest of the permutation as an integer \(z\) starting at zero. Use \(\lfloor z/L\rfloor\) as the list index. Store its remainder modulo \(224^j\) on the comb. Its quotient is below \(D\). For the quotient choose one donor from the \(D\) first distinct sphere types of size at most \(I(D)\), fixing a flag on each. A two-letter flagged sphere word with the comb first and this donor second costs exactly four more tetrahedra than their size sum. Choose the comb flag above one agreed flag in the base knot pair: once that tetrahedron map is known, the original projection propagates across the connected table. The outer flag recovers both donors and their flags. The decoder obtains the quotient from the donor's isomorphism type and restores precisely the compatible interval of ranks, of length at most \(L\). The fixed dictionary can use canonical face tables and exhaustive finite sphere recognition. It is a numerical archive, not a local tag on every tooth. [Exact two-letter joining and flagged inverse](two-tetrahedra-per-letter-in-a-folded-sphere-fan.md)

Conversely a sphere of size \(a\) has at most \(24a\) tetrahedron flags. Every such code therefore satisfies \(J\le24T(j,L)B(T(j,L))\). In fact there is the uniform estimate

\[
                         T(j,L)=I(J)+O_q(j).                            \tag{1}
\]

Here is why the flag costs only a logarithmic increase in the inverse census. For every \(n\ge1\) there is a \(d=O(\log(2+n))\) with \(B(d)\ge(1000n)^3\), by the exponential sphere lower bound. Form the ordered two-letter words from one arbitrary type of size at most \(n\) followed by one arbitrary type of size at most \(d\), using one agreed flag on each type. There are at least \(B(n)B(d)\) different flagged outputs and at most \(24(n+d+4)\) flags on each bare table. Taking the least such \(d\), or any logarithmic choice for all sufficiently large \(n\), gives \(B(n+d+4)\ge24nB(n)\) for large \(n\). Increase the additive absolute constant for bounded \(n\). Thus \(I(J)\le T(j,L)+O(\log(2+T(j,L)))\). The explicit construction has \(T(j,L)\le N_0+4+I(J)=O_q(j\log(2+j))\). These bounds imply (1) and the more precise lower estimate \(T(j,L)\ge I(J)-O_q(\log(2+j))\). The known upper construction is measured from the capped comb. Its added cost from the original positive-genus cover includes the initial \(qj\) tetrahedra as well.

## What the inverse counts imply for the iterated logarithm

If \(\gamma=\lim_n n^{-1}\log S_n\) is finite, it is positive and \(\log B(n)/n\to\gamma\) too. Hence \(I(M)\sim(\log M)/\gamma\). For full matching recovery,

\[
                 \lim_{j\to\infty}\frac{T(j,1)}{\log(j!)}=1/\gamma .
\]

The same formula holds with value zero for \(\gamma=+\infty\), since then \(I(M)=o(\log M)\). More generally it applies per \(\log J\) whenever \(\log J/j\to\infty\). The proved \(\gamma\ge\log(10.925)\) gives a full-recovery cost of at most \((0.418226+o(1))j\log j\) tetrahedra, with all logs natural. The coefficient is per nat. An asymptotically smaller order requires a stronger inventory than this fixed-rate certificate. [All-size growth limit](../sphere-growth-alternatives.md) · [Certified rate](cyclic-word-enrichment-of-the-primitive-sphere-inventory.md)

For example, if the thin growth law \(\log S_n\sim a n\log^* n\) holds with \(0<a<\infty\), then (1) gives the sharp price

\[
        T(j,1)\sim T(j,1)-N_0\sim \frac{j\log j}{a\log^*j} .
\]

Indeed \(\log B(n)\sim a n\log^*n\) by monotonicity of \(n\log^*n\) and bounding the sum by \(n\) times its largest term. At \(n\) of constant times \(j\log j/\log^*j\), \(\log^* n=\log^* j+O(1)\); testing constants just below and above \(1/a\) proves the inversion. Thus the extra marking tetrahedra can dominate the linear comb size in a full dense matching construction and still fit the proposed rate. The inverse-census formula quantifies the best archive **in terms of the sphere count itself**. Using it to assert unguided superexponential sphere growth would assume the needed census bound. An independently built geometric chart can instead be compared directly with this budget. [Dense and sparse volume budgets and all-size transfer](marking-budget-for-iterated-log-sphere-growth.md)

The [native verifier](verify_inverse_census_comb_register.py) ran 159 independently relabelled sheet-action round trips. It checks that every original matching contact survives each cut, recovers the joint ordinal from the target-ordered slots, and checks the compatible list of ranks. The cases include complete recovery at 611, a three-way list at 612, the flag-location changeover at 622/623, and 889 specified source names on 1,024 surviving contacts. The general donor and sphere-count estimates follow from the proofs above.
