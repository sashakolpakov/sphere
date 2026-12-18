# Cyclic return groups on the two rails of the quartet path

In the [four-site path test](a-free-group-on-a-matching-of-the-steps-of-one-path.md) there are connected actions of arbitrarily large degree whose whole residual group is cyclic. An explicit set has trivial group for every $g\equiv3\pmod4$ and group $C_3$ for every $g\equiv1\pmod4$. Its test uses a closed chain of equations on all $g$ generators.

## Two noncrossing matchings and one sequence of differences

Write $n=2g$, $T=(0\ 1\ \cdots\ n)$, $L_i=2i$ for $0\le i\le n$ and $R_i=2i+1$ for $0\le i<n$. The $U$ edges pair $L_i,R_i$. The $A$ edges pair $R_i,L_{Ti}$. Their remaining sites are $L_n,L_0$, respectively. Let $\pi$ be an involution of $0,\ldots,n$ with exactly one fixed site $n$, and use it for $B$ on both rails. Then $A,B$ form a path exactly when $\pi,T\pi T^{-1}$ have a single orbit. Indeed contracting the $A$ edges identifies $R_i,L_{Ti}$ into a single vertex $i$, with $L_0$ at $n$. The two induced $B$ matchings are $\pi,T^{-1}\pi T$ including the fixed end for the missing $R_n$. Simultaneous conjugation by $T$ gives the assertion.

Restrict $V$ to preserve the two rails. Noncrossing in $UA$ means separate noncrossing in the ordinary numerical order on each rail because the two lists occupy disjoint intervals, one in reverse. The $R$ rail has even size and has a perfect matching $\delta$, extended by fixing $n$. Put $\theta=\pi T\pi$. In any passing instance the matching on the $L$ rail must be

\[
                              \phi=\theta\delta\theta^{-1}.
\]

To see this, put $Y=BVB$ as in the path test and contract the $A$ edges. The $Y$ matchings on the resulting $n+1$ vertices are $P=\pi\delta\pi$ and $Q=T^{-1}\pi\phi\pi T$. The ordinary alternating circuits are exactly those of $A,Y$, with their neutral $A$ steps suppressed. At least $g$ are required for the rank on $g$ generators. Two matchings with one fixed point each have at most $g$ circuits on $2g+1$ sites. Equality forces only digons and the one singleton, hence $P=Q$ as claimed.

Conversely take any such $\pi,\delta$ passing the path test and with both $\delta,\phi$ noncrossing. Write $c_i$ for the common site name at $R_i,L_i$, with $c_n=1$ and $c_{\pi i}=c_i^{-1}$. The entire remaining presentation consists of these identifications and

\[
       c_i^{-1}c_{\theta i}
          =c_{\delta i}^{-1}c_{\theta\delta i}
                 \quad\text{for every ordinary pair of }\delta.       \tag{1}
\]

In fact the circuit through $R_j$ reads $c_j^{-1}c_{Pj}c_{TPj}^{-1}c_{Tj}$. Set $j=\pi i$ and use $T\pi=\pi\theta$. The resulting equation is (1), without changing the order of noncommuting letters.

## A cyclic group from one changed pair

Suppose $\delta,\phi$ share $g-1$ ordinary pairs. In the $\theta$ order starting immediately after $n$, matched positions of $\delta$ are then exactly $g$ places apart among the $2g$ ordinary sites. For a proof, shifting a $\delta$ edge by $\theta$ gives a $\phi$ edge. The $g-1$ common edges therefore give $g-1$ arrows among the $g$ $\delta$ edges with indegree and outdegree at most one. A cycle would give a proper nonempty $\theta$-invariant set avoiding $n$. Thus all $g$ edges form one chain. Its first edge contains $\theta n$, the fixed point of $\phi$, and tracking its two sites through the $g$ edges gives two runs of length $g$ partitioning the ordinary sites. In the $\theta$ order the first run starts just after $n$. The other is its complement, proving the claim.

Define $D$ to interchange $j$ and $j+g$ for $0\le j<g$, fixing $n$. Since $\pi$ takes $T$ to $\theta$ and fixes $n$, the preceding conclusion gives $\delta=\pi D\pi$. A pass requires $\langle D,\pi\rangle$ transitive on the ordinary sites. Indeed the [necessary name graph](spanning-trees-of-the-quartet-return-words.md) connects those sites and $n$ using $\pi,\delta,\phi$. The one changed edge can join $n$ to just one ordinary component of $\langle\delta,\pi\rangle$. This is conjugate to the stated condition.

Under that transitivity hypothesis set $x_j=c_{\pi j}$, including $x_n=1$. Equations (1) now give

\[
       x_{i+g}x_i^{-1}=x_{i+g+1}x_{i+1}^{-1}\qquad(0\le i<g).
\]

The common value $z$ satisfies $x_{i+g}=zx_i$ also at $i=g$, so $x_0=z^{-2}$. An ordinary $D$ step left-multiplies by $z^{s_i}$, where $s_i=1$ for $i<g$ and $s_i=-1$ for $g\le i<n$. A $\pi$ step inverts. Starting from $0$, one alternating circuit covers all sites. Thus every $x_i$ is a power of $z$. For the exact group put $k=-2$, $i=0$, and repeat

\[
                    k\gets-k-s_i,\qquad i\gets\pi D i
\]

$g$ times. If $k_*$ is the final integer, the group has presentation $\langle z\mid z^{k_*+2}=1\rangle$. Conversely the traversal assigns powers to all $x_i$ meeting the equations and the single relation closes it, so this determines the order, including the infinite case.

## Explicit successful allocations

Let $g$ be odd, choose $\delta=(0\ 1)(2\ 3)\cdots(n-2\ n-1)$ and set $b=(g^2+1)/2$ modulo $n$. Use

\[
 \pi(i)=
 \begin{cases}
 i+b \pmod n&0\le i<n,\ i\text{ even},\\
 i-b \pmod n&0\le i<n,\ i\text{ odd},\\
 n&i=n.
 \end{cases}
\]

The number $b$ is odd, and $2b\equiv1\bmod g$. The formula $\pi D\pi=\delta$ follows by starting at an even site, where the displacement modulo $2g$ is $g+2b\equiv1$. Consequently $\phi$ just replaces the $\delta$ edge $(\pi0,\pi g)$ by $(n,\pi g)$, fixing $\pi0$. Both matchings are noncrossing since all the retained $\delta$ edges are consecutive.

Let $S$ rotate the ordinary $n$ sites. Alternating $\pi$ and $S\pi S^{-1}$ advances by $2b$ on the even sites, so they form one circuit since $\gcd(b,g)=1$. Replacing the edge of $S\pi S^{-1}$ incident to $0$ by the edge from its other end to $n$, leaving $0$ fixed, gives $T\pi T^{-1}$ and opens exactly this circuit into one path. Also $\pi D$ advances on even sites by $g-b$. Since $\gcd((g-b)/2,g)=1$, the ordinary $D,\pi$ form one alternating circuit as required.

To compute the exponent, the successive start indices are $j_r=r(g-b)\bmod 2g$ for $0\le r<g$. Thus $k_*+2=4-\sum_{r=0}^{g-1}(-1)^r s_{j_r}$. For $g=4h+1$ one has $j_r/2=r h\bmod g$, derived from $(g-b)/2\equiv-1/4\bmod g$. The first sign is $+$ and each complete block of four starting at $r=1\bmod4$ has signs $++--$. The alternating sum is 1. For $g=4h-1$ use $j_r/2=-r h\bmod g$. After the initial $+$ the complete blocks starting at $r=1\bmod4$ have signs $-++-$, with the last partial block $-+$. The alternating sum is 3. This proves the asserted orders 3 and 1. At $g=1$ the sum is directly 1.

The numerical cost of each successful case is $72(4g+1)$ tetrahedra by the four-site transfer. This specific cyclicity mechanism allows only exponentially many registrations even when $\delta$ varies. For a fixed noncrossing $\delta$, $\pi$ exchanges the named matchings $D,\delta$. The required ordinary transitivity forces their union to have at most two ordinary components, since $\pi$ permutes the components involutively. One image per component then determines all of $\pi$, for at most $(2g)^2$ choices.

[Checks of both rail matchings, cyclic words and the group orders](verify_cyclic_quartet_rails.py)
