# A complete Motzkin fibre with full symmetric image

Fix odd \(m\ge3\), put \(q=2m+1\), and work on \(\mathbb Z/q\). Fix the two permutations \(a(i)=-i\), \(b(i)=1-i\). Write \(x_0=(0\ 1)\) and prescribe the entire first conjugate \(x^{-1}ax=x_0 a x_0\). Allow every involution \(x\) with exactly one fixed point in that fibre. All images \(\langle a,b,x\rangle\) are the natural \(S_q\). The exact number of simultaneous classes is
\[
               \sum_{j=0}^{\lfloor(m-1)/2\rfloor}
                \binom{m-1}{2j}(2j-1)!!\,2^j .
\]
The exact number that give a three-sphere in the four-colour table \((1,a,b,x)\) is
\[
                      \sum_{j=0}^{\lfloor(m-1)/2\rfloor}
                   \binom{m-1}{2j}\operatorname{Cat}_j
                  =\operatorname{Motzkin}_{m-1} .
\]
The first count has logarithm \(\tfrac12m\log m+O(m)\); the second has logarithm \(m\log3+O(\log m)\). Both are on a fixed pair with a fixed conjugate of \(a\).

The prescribed conjugate has sole fixed point 1, so \(x(0)=1\), and involutivity forces \(x(1)=0\). The prescribed value at 0 of the conjugate implies \(x(-1)=-1\). On the remaining sites \(x\) commutes with \(a\). It permutes the radius pairs \(\{i,-i\}\), \(2\le i\le m\), by a partial matching. At a singleton it must equal \(a\), since its one fixed point has already been used. Each matched pair of radii admits two registrations. Conversely all these choices pass the prescribed conjugacy and cycle type. Since \(ab\) is the full cyclic shift by \(-1\), a simultaneous relabelling fixing \(a,b\) is a translation commuting with negation. Odd degree forces it to be the identity. Different completions give different conjugates of \(b\) as well. Whatever the choices, \((ax)^2\) is a single three-cycle on \(\{-1,0,1\}\). Its translates under \(ab\) include all adjacent three-cycles, which generate \(A_q\). The involution \(a\) is odd, so the full image is \(S_q\).

## The sphere condition

Identify each triangle side transposed by a generator with its mate and leave a fixed side on the boundary. The connected surface obtained from the three involutions \(a,b,x\) has the [six-return group as its fundamental group](when-the-six-return-diagram-reduces-to-a-surface.md). Each single-generator return contracts a fixed loop or identifies the two directions of a paired side. A mixed return fills the polygon around an interior vertex; at a boundary vertex it reads a path followed by its inverse. These are exactly the dual surface relations. There are fixed sides, so trivial group is equivalent to the surface being a disk.

For each pair of our involutions the two-colour graph has one alternating path with the fixed ends and some alternating circles. Each circle contributes two product cycles and the path contributes one, including a shared fixed point as a singleton path. The number of triangle vertices of that two-colour type is \((C(uv)+1)/2\). With \(q\) triangles and \(3(m+1)\) edges the surface characteristic is
\[
                 \chi=\tfrac12\big(C(ab)+C(ax)+C(bx)-q\big).
\]
The disk condition is exactly that \(ax\) be an oriented noncrossing permutation in the full order \(ab\), since \((ab)^{-1}ax=bx\) and \(C(ab)=1\). The three marginal maps involving the identity colour are always planar for involutions, and this last condition makes the fourth planar too. All vertex links in the bipartite four-colour table are then spheres. Its fundamental group is trivial by the surface calculation, so the resulting closed orientable three-manifold is a three-sphere.

In the cyclic order \(ab\) the consecutive triple \((1,0,-1)\) already has the required orientation in \(ax\). The rest of \(ax\) fixes the sites of each unused radius and uses two transpositions for each matched pair of radii \(i<j\). In one registration they pair \(+i,+j\) and \(-i,-j\). In the other they pair \(+i,-j\) and \(+j,-i\). The latter two chords alternate, so that registration always fails. The former two chords lie on opposite arcs of the circle. Across several pairs they are noncrossing precisely when their matching on the linearly ordered radii is noncrossing. This proves both displayed counts, including the empty matching. The growth of the Motzkin sum follows for example by applying Stirling's bounds to the binomial-Catalan sum: its upper bound is \(3^{m-1}\), and the term near \(2j=2(m-1)/3\) is at least \(3^{m-1}/m^{O(1)}\).

Rooted or coloured tables are what the formula counts exactly. Forgetting the colours and the chosen shore in a connected table costs at most 48 possible readings, so its exponential order carries over to unmarked outputs. This calculation uses the prescribed reflections and involutive connector; it does not estimate all successful fibres in the [universal symmetric slice](the-inverse-conjugate-slice-contains-every-sphere.md).

## A centralizer-index upper bound for arbitrary retained permutations

For a fixed retained pair \((a,b)\) on \(q\) sheets put \(w=a^{-1}b\), \(J=C(a,b)\), and \(Z=C(w)\). Any successful connector \(x\) makes \((w,a^{-1}x)\) componentwise planar by the vertex-link condition. The number of such connectors up to simultaneous relabelling is at most \(q C^q[Z:J]\) for an absolute \(C\) when the completed table is transitive. Indeed there are exponentially many unlabelled componentwise planar permutation pairs on \(q\) sites. Each component is a bipartite plane map with one edge per site; root the components and encode an ordered list of their sizes and rooted maps. For a prescribed named first permutation \(w\), each unlabelled pair has at most \(|Z|\) possible named second permutations. Multiplication by \(a\) recovers the connector uniquely. Dividing by \(|J|\) gives weighted mass; the stabilizer of a transitive triple has order at most \(q\). The original retained marginal is itself componentwise planar for every sphere, so the union over all retained pairs with \([Z:J]\le K^q\) has an exponential bound for every fixed \(K\). Fixed colour changes cost a constant. This applies without a short-description hypothesis on either conjugate. When \(w\) is a full cycle the single marginal already restricts the named connector count to \(\operatorname{Cat}_q\).

The [verifier](verify_motzkin_sphere_fibre.py) exhausts the fibres through 19 sheets. At 7 and 11 sheets it also builds the actual four-colour triangulations and recognizes them with Regina. The sphere counts at 7, 11, 15 and 19 sheets are respectively 2, 9, 51 and 323, out of 3, 25, 331 and 5,937 completions.

For the retained universal pair on \(12n+1\) sites this particular index can be evaluated exactly. Before the one-site insertion \(u_0^{-1}v_0=s_2s_1\) has four three-cycles per regular tetrahedral component. Inserting the new site in one transposition of \(u_0\), while extending \(v_0\) by that fixed site, inserts it in exactly one cycle of \(u_0^{-1}v_0\): delete the new point from that product to recover the original. Hence \(u^{-1}v\) has type \(3^{4n-1}4^1\). With the exact joint centralizer from the universal slice, the index is
\[
         [C(u^{-1}v):C(u,v)]
          =\frac{4\,3^{4n-1}(4n-1)!}{12^{n-1}(n-1)!}
          = n^{3n}\exp(O(n)).
\]
This identifies the size of the loss if one applies the single-marginal centralizer-index bound directly to the retained pair that represents every sphere.
