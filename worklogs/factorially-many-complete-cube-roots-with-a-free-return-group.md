# Complete roots on five-cycles with an exact free return group

There is one connected pair of planar prefixes on $18m$ sites for which at least
\[
                  \frac{m!}{5^{m/5}(m/5)!}
\]
distinct permutations solve the full twisted square. Here $5\mid m$. Every displayed solution has material group $F_{4m/5}$. The expression counts the full ordinary roots before the sphere test.

In the [nine-sheet substitution](a-nine-sheet-cube-and-square-lift-in-the-ternary-action.md), take $f=2m$ with copies called positive and negative. Let $J$ exchange the copies of each name. Use coefficients $P=Q=J$, $S=1$, and let $R$ be a numerical full cycle on the positive copies fixing the negative copies. The coefficient group is transitive. The planar width condition holds because $JR$ is a full cycle on $2m$ names, so $|Q|+|PR|+|QP^{-1}|+|R|+2|S|=m+(2m-1)+(m-1)=2f-2$. These choices fix both prefixes independently of the root.

Choose any permutation $\pi$ of the positive names consisting entirely of five-cycles. Set $k$ to $\pi$ on the positive copies and its inverse on the corresponding negative copies. The first equation $k^3=J k^2 J$ holds. The second equation for $w$ has the unique solution
\[
                w=k^3 R k^{-2}R^{-1}k^{-3}
\]
both for permutations and for group-valued lifts with coefficients fixed. The reversible substitution recovers $k$ from the named root. The usual enumeration of five-cycles on labelled names gives the displayed count. As the fixed visible pair is transitive, its simultaneous centralizer has size at most $18m$.

The material group follows from the same substitution over an arbitrary group $K$. Lifting the first equation to $K\wr S_{2m}$ is equivalent to $\widetilde k^5=1,\ J\widetilde kJ=\widetilde k^{-1}$ with voltage-free $J$. Equivalently the lifts are the groupoid arrow assignments on the action of $D_5=\langle j,k\mid j^2=k^5=1,\ jkj=k^{-1}\rangle$, with every $j$-arrow set to the identity. Each of the $m/5$ orbits is regular on ten sites. Its action groupoid has exactly one arrow between each two objects. After identifying the ends of the $j$-pairs, choose one reference pair. The four transports to the remaining pairs are free, and the transport on any arrow is the difference of its endpoint values. Distinct ten-site orbits share no letters after the second equation has been eliminated. Consequently the group universally representing these lifts is $F_{4m/5}$.

There is also a restriction on the [single-sheet pin method](pinning-the-visible-components-of-a-universal-twisted-square.md) for this family. On old phases $0,5,6,8$ the transports $X_i$ are the powers $k^{-2},k^3,k^{-5},k^{-3}$. A unary pin at a sheet of one of these phases sets a single endpoint difference to the identity inside its five-vertex orbit graph, after ignoring the sign copy. Thus a collection of such pins kills the group exactly when the selected undirected edges connect the five names in every $\pi$-cycle. If such pins pass the prefix tests after attaching singleton mates, their output can encode only exponentially many different $\pi$.

Indeed colour the old charts and the added singleton mates inside the final connected plane map associated with the two extended prefixes. It has $O(m)$ edges and $e^{O(m)}$ such marked records. Marking an added singleton as such recovers both original rotations by deleting these darts. The old rotations are connected, fixed and known, so a root dart suffices to restore their numerical reading. Each inserted dart now specifies both its old $Z$ predecessor $i$ and its old $Y$ predecessor $Ci$. This recovers the pinned arrow $Di=YCi$. After its base phase and sign are read, the two endpoint names of the pinned $k$-power are known, since the inverse-voltage convention in the nine-sheet substitution just reverses that power on the fibre. Their connected components recover the five-element sets. There are at most $24$ choices of cyclic order on each set. The phases containing $R$ in their reduced transports, and comparisons between two nonsingleton material letters, are outside this argument.
