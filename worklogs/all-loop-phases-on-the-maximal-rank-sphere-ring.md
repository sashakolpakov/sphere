# All self-pair phases on the maximal-rank sphere ring

Take the [ordinary looped cycle](maximal-rank-sphere-rings-and-private-return-circuits.md) on \(n\ge3\) tetrahedra. Allow all three phases at every self-pair and bridge. Of the \(9^n\) assignments on a numbered, directed, coherently oriented ring, exactly
\[
 Z_n=\left(\frac{3+\sqrt{17}}2\right)^n+\left(\frac{3-\sqrt{17}}2\right)^n
\]
produce spheres. The ordinary unmarked inventory is between \(Z_n/(4n)\) and \(Z_n\).

Call a self-pair an M if it has the internal monogon and a T otherwise. An M kills its loop generator, has one strand between its outer faces and returns the other two ports to their own side. A T has three through strands with powers \(0,1,-2\) of its own generator, up to order and inversion. These are the [literal twelve-flag calculations](normal-generating-walks-on-the-core-of-a-face-pairing.md#allowing-a-doubled-turn-or-an-orientation-defect).

Suppose an M occurs. Between consecutive M tetrahedra take an interval of \(j\) T tetrahedra and the intervening bridges. The interval has three through paths, and its internal edges carry \(j\) loop generators. At each end only one port can pass the adjacent M. If those ports lie on the same through path, the two others form one closed circuit via their end turns. Its word is the transport on one path times the inverse transport on the other. If the two distinguished ports lie on different paths, tracing the connections gives one end-to-end path and no local closed circuit. This applies also when the interval returns to the only M in the ring.

The remaining end-to-end paths form one circuit around the ring. After eliminating its monogon, split a fixed M vertex into incoming and outgoing halves connected by an edge. Each turnback projects entirely to its own half and the through passage crosses between the halves. Collapsing the connecting edge recovers the original graph, so the lifted walks give the same group. Choose that connecting edge for the global cycle coordinate. The global word contains it exactly once and eliminates it. No interval relator contains it. The remaining group is the free product of the interval groups.

An interval contributes \(F_j\) with at most one relator on its own loop letters. For \(j\ge2\) its abelianization has positive rank. For \(j=0\) the contribution is trivial. For \(j=1\) a sphere requires matched distinguished ports and a difference of one between the two unused exponents. Exactly one through strand qualifies: the unused powers must be \(0,1\) in the stated convention. This prescribes both adjacent bridge phases for each T phase. If every site is T, the three through lanes give at most three unoriented polygon relators in initial rank \(n+1\), so abelianization rules out a sphere for \(n\ge3\).

The T sites must therefore be isolated. Each has two choices and prescribes its two adjacent bridges. Every M-to-M bridge has three choices. The number of ways to choose \(k\) pairwise nonadjacent sites on a numbered cycle is \(n\binom{n-k}{k}/(n-k)\). Thus
\[
 Z_n=\sum_{k=0}^{\lfloor n/2\rfloor}\frac n{n-k}\binom{n-k}{k}\,2^k3^{n-2k}.
\]
This is the weighted matching count of an \(n\)-cycle with weights 2 per selected edge and 3 per unmatched vertex. It is the trace of the \(n\)-th power of the matrix with rows \((3,2),(1,0)\), giving the roots above. From an unmarked output choose a tetrahedron, cyclic direction and global orientation. The previous and next faces then fix each local numbering because \(A_4\) acts sharply transitively on ordered pairs of distinct faces. This gives the factor \(4n\).

The [independent verifier](verify_all_loop_phases_on_sphere_rings.py) constructs ordinary face gluings for every one of the \(9^n\) assignments at \(n=3,4,5\). For each fixed word of self-pair phases it checks the predicted count by Regina recognition. The respective named counts are 45, 161 and 573, giving 9, 21 and 45 unmarked isomorphism types.
