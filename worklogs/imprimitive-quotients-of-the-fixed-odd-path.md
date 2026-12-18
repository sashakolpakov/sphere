# Every block quotient of the fixed odd path passes the same test

Use the [nine-block cubic action with a fixed odd path](opening-the-polygon-in-the-cubic-mother.md) on $9p$ sites for $p=2k+1$. On each fibre the known full cycle is $t=UV$, the two reflections are $U,V$, and $T$ fixes one distinguished point $e$. It matches the two prescribed sets of $k$ points and contains one prescribed pair. Write $D_k$ for the number of passing named $T$. Passing means that the based first returns of the cubic commutator normally generate the point stabilizer.

Use coordinates $x\in[-k,k]$ for $t^x e$. In increasing positive order the sites are $v_0,v_{k-1},\ldots,v_1$, and in increasing order of negative magnitude they are $u_0,u_{k-1},\ldots,u_1$. Therefore $T$ exchanges the positive and negative halves, fixes zero and exchanges $1,-1$. In these coordinates $U:x\mapsto-x$ and $V:x\mapsto-x-1$.

**Descent.** Suppose the three fibre permutations preserve a system of $b>1$ blocks, where $1<b<p$. Then $p=bd$ with $b,d$ odd, the blocks are exactly the residues modulo $b$, and the quotient $T_0$ is a candidate in $D_{(b-1)/2}$. If $T$ passes then $T_0$ passes.

Indeed a block containing zero for a regular cyclic action is a subgroup, and its translates give the whole partition. Put $j=(b-1)/2$ and $h=(d-1)/2$. There is a unique expression
$$
                 x=i+bq,\qquad -j\le i\le j,\quad -h\le q\le h .
$$
For $i>0$ the block contains $h+1$ positive and $h$ negative points, and for $i<0$ the counts reverse. The block of zero is fixed. The other block pairs must therefore exchange the two sign classes, and the prescribed pair descends.

For the group claim, take the map of cubic actions that reduces $x$ modulo $b$ in each of the nine fibres. Let $H\le K$ be corresponding fine and coarse point stabilizers in $C_3*C_3$. The coarse return normal subgroup contains every fine return based above it, viewed as a power of a conjugated first return downstairs. It therefore contains $H$ when the fine action passes. There is a native commutator rectangle whose return on a named fibre is $L=t^2$ or its inverse: take the square with three reference entries and the central entry $L$ in the cubic table. On $b$ sites $L$ has period $b$. The corresponding coarse first-return word permutes the $d$ fine points above a coarse point by addition of $2b$ up to sign, a full $d$-cycle. Use that point for the basepoint, or conjugate the return along a path to it. If $w$ is this coarse peripheral then $K=H\langle w\rangle$ since the latter factor is transitive on $H\backslash K$. The coarse normal subgroup thus equals $K$, proving actual normal generation downstairs. This excludes a finite residual quotient as well.

**Lifts.** For one coarse candidate the exact number of fine candidates preserving these blocks, before normal generation, is
$$
            h!\,\frac{\big[(h+1)!\,h!\big]^j}{h+1}.
$$
The zero block has an arbitrary matching between its $h$ positive and $h$ negative points. In each of the $j$ other block pairs the fine positive and negative parts map to their opposite parts independently, of sizes $h+1$ and $h$. The pair containing $1,-1$ specifies one of the matches in the larger part. In particular the number of passing lifts is bounded by that factor times $D_j$ when summed over coarse candidates.

If $T$ normalizes $\langle t^b\rangle$, each coarse candidate has exactly one possible fine candidate,
$$
                     T(i+bq)=T_0(i)-bq.
$$
Normalization makes the action affine on every $q$-cycle, with the same unit slope $a\bmod d$. The zero block fixes zero and sends $1,\ldots,h$ to their negatives. Summing gives $a\equiv-1\pmod d$ because $1+\cdots+h=(d^2-1)/8$ is a unit modulo the odd number $d$. On each nonzero source block, $q\mapsto-q$ already gives the correct sign reversal. Any other translation after this reflection would preserve a nonempty proper consecutive interval in $\mathbb Z/d$, which has trivial translation stabilizer. Conversely the displayed formula defines a candidate with the required normalization. A passing lift is therefore recoverable from its smaller passing quotient alone.

More generally, suppose every block map is affine but the slopes can depend on the block. Then each coarse candidate has exactly $2^{j-1}$ possible fine candidates. Indeed on a nonzero block any affine bijection takes a consecutive interval of length $h$ to a prescribed interval of length $h$. For $h\ge2$, among the nonzero shifts of such an interval the overlap $h-1$ occurs exactly at $\pm1$. Thus the slope is $+1$ or $-1$. The same conclusion holds for $d=3$ since these are all units. Each slope determines a unique translation and the inverse gives the opposite block map. On the block containing $1$ only slope $-1$ preserves its prescribed partner $-1$. The zero block still has slope $-1$. There are no forward choices on a paired block beyond that binary sign.

This gives a strict-size recursion for passing actions with a complete tower in which each successive fibre has bounded size at most $D$, or else all maps on that stage's fibres are affine. Stop at a bounded degree. Their total inventory is at most $C_D^p$: a bounded fibre contributes at most $\exp(O_D(p))$ choices per stage by the factorial formula, and an affine stage at most $2^p$. Choices of the divisor $b$ cost at most $p$. At the next stage the degree is at most $p/3$, so the logarithms sum geometrically. Without such a tower, the formula retains the full $h!$ and $(h+1)!$ freedom for general maps inside the blocks.

The [checker](verify_fixed_odd_path_block_quotients.py) compares the coordinate reflections with the original path, tests the normalizing lift formula and verifies the counts of raw lifts directly on one pair of nested actions.
