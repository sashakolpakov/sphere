# Exponential dihedral square actions and the exact full-clock count

Consider the [two planar permutation pairs with a square relation](two-planar-schreier-pairs-with-one-square-relation.md). Impose that $R,S,A=XR,B=SY$ are involutions, allowing fixed sites and the identity. The total number of passing simultaneous-conjugacy classes on $d$ sites is at most $C^d$ for an absolute $C$. At $d=4n$ there are at least $\operatorname{Cat}_n/(4n)$ such classes.

If **both $X$ and $Y$ are full cycles**, the exact number is
$$
 \begin{cases}
  \displaystyle\prod_{p^e\parallel n}p^{e-1}(p-2),
    & d=n\text{ or }2n\text{ with }n\text{ odd},\\
  0,&4\mid d .
 \end{cases}
$$
The empty product is one. All passing full-clock actions have ordinary dihedral image.

## The cyclic subgroup and its quotient

Write $r=R,s=S,a=A,t=rsr$, and $w=(rs)^2=ts$. Then $X=ar$, $Y=at$, and $B=sat$. Imposing $B^2=1$ is equivalent to $awa=w^{-1}$. We may compute the native filled stabilizer in
$$
     M=\langle r,s,a\mid r^2=s^2=a^2=1,\ awa=w^{-1}\rangle.
$$
Indeed each of the four involution-square relations is a power of an actual first return at every site. Imposing all their ambient conjugates therefore preserves the final filled stabilizer. Both local Euler conditions hold throughout this permutation sector. For instance the $a,r$-graph of an orbit consists of an alternating polygon or a path after singleton loops are erased. In both cases $c(a)+c(r)+c(ar)$ on that orbit is its size plus two. The same argument applies to $s,B$.

All three generators invert $w$, so $\langle w\rangle$ is normal. On a transitive action its cycles have the same length $m$. On their $b=d/m$ orbits the action factors through
$$
     \bar M=M/\langle w\rangle=\langle r,s,a\mid r^2=s^2=a^2=(rs)^2=1\rangle .
$$
The image of the upstairs point stabilizer is the whole downstairs block stabilizer: the preimage of the latter is the product of the point stabilizer and $\langle w\rangle$. Every upstairs return maps to a conjugate of a power of the corresponding downstairs return. Downstairs $t=s$ and $B=sas$. Thus, for a passing upstairs action, the downstairs stabilizer already becomes trivial on filling the first returns of $r,s,a,ar,as$.

Take one triangle per downstairs site with sides named $r,s,a$. Glue sides paired by a transposition, matching the named corners, and leave singleton sides on the boundary. This is a connected compact surface: the link at a vertex is an alternating circuit or path of the corresponding generator pair. The three-generator Schreier presentation, after singleton loops and involution digons are killed, is its dual graph. Actual returns of each product of two generators fill the interior vertex cycle once. At a boundary vertex the alternating path contributes a freely trivial walk. In particular, after adding the actual $rs$ returns as well, the surface group is trivial. The surface is a sphere or a disk.

The surface with its side names determines the quotient action up to simultaneous relabelling. There are at most $\exp(O(b))$ possibilities. Fill a disk boundary by one distinguished extra face, and use the usual rooted planar-map encoding by a plane spanning tree, the cut ends of the remaining edges and a noncrossing matching. The extra face and the three side names cost $O(b)$ further bits. Given one quotient, choose coordinates on every $w$-orbit in which $w$ adds one modulo $m$. Because each return generator $a,r,s$ inverts $w$, its transport on each block is $i\mapsto c-i$ with one of $m$ constants. Thus there are at most $m^{3b}$ lifts per quotient. Summing over $m\mid d$ proves the exponential upper bound, since $b\log m=O(d)$.

## What happens before capping the last pair

In the actual downstairs group we imposed $(rs)^2=1$, without adding all first returns of $rs$. The distinction is explicit. A regular four-site $\langle r,s\rangle$-orbit gives an ordinary vertex filled once by $(rs)^2$. An alternating path gives a redundant relation. A two-site orbit on which $r=s$ swaps the sites gives a two-edge interior vertex link whose square, rather than the link itself, is filled. Its presentation is that of an order-two cone point: remove its open vertex disk and kill the square of the resulting boundary loop. This describes the downstairs group exactly, since $ar$ and $as$ were already filled at their actual returns.

Suppose now that $X,Y$ are full upstairs. Then $ar,as$ are full downstairs, so each of the two corresponding alternating graphs is a single path, including the single-site convention. Each satisfies $f_a+f_r=2$ or $f_a+f_s=2$, where $f$ denotes fixed-site count. There is boundary, so the ordinary downstairs surface is a disk. Its group with any interior order-two cone points has a nontrivial $C_2$ quotient, since the puncture loops freely generate before their squares are killed. The actual downstairs triviality therefore excludes every two-site $r=s$ swap.

Put $v=o(r,s)$ and $f=f_a+f_r+f_s$. There are $2+v$ vertices in the triangle surface, $(3b+f)/2$ edges and $b$ triangles; hence $b+f-2v=2$. For each $r,s$ orbit $O$, its contribution $|O|+f_r(O)+f_s(O)-2$ is one for a singleton, two for an orbit of size two with just one generator switching, and two for a regular orbit of size four. These exhaust the possibilities after the cone case is excluded. The remaining contribution is $f_a$. A single mixed two-orbit would give unequal $f_r,f_s$. A single regular four-orbit would give $f_a=0=f_r$, contradicting the path condition. Thus there are only one or two singleton orbits: $b\le2$ and both $r,s$ act trivially on the blocks.

## Arithmetic and the inverse construction

Fix $X=\tau$, the successor on $\mathbb Z/d$. Since $X=ar$, the involution $r$ is a reflection $i\mapsto h-i$. Since $X$ commutes with $w$, the latter is a power of $\tau$. Let $L=rs$, so $L^2=w$. We just proved that $L$ preserves each $w$-orbit. Commuting with $w$ there makes it a shift by $c$ with $2c=1\pmod m$. This forces $m$ odd and $L=w^{(m+1)/2}$ everywhere. In particular $L=\tau^q$. If $b=2$, both $r$ and $L$ preserve parity, so $h$ and $q$ are even. A rotation of the full clock now puts $r(i)=-i$ in both the odd and even cases.

Set $n=m$. For $d=n$ odd, $q$ runs over the units modulo $n$ because $w=\tau^{2q}$ is full. For $d=2n$ with $n$ odd, $q$ is the unique even lift of a unit modulo $n$. The forced permutations are
$$
     s(i)=-q-i,\qquad a(i)=1-i,\qquad Y(i)=i+1-q,\qquad B(i)=-1-i.
$$
The other clock $Y$ is full precisely when $q-1$ is a unit modulo $n$. Distinct $q$ remain distinct after simultaneous conjugacy: a relabelling fixing $X$ is a rotation and fixes every power $rs$ of $X$. Chinese remaindering gives the stated count.

To prove every candidate passes, use the presentation
$$
   M=\langle r,s\rangle*_{\langle w\rangle}\langle a,aw\rangle
$$
of two infinite dihedral groups amalgamated along the indicated infinite cyclic subgroup. In the first factor $w=(rs)^2$; in the second $w=a(aw)$. This amalgam has precisely the preceding presentation. The point stabilizer is the fundamental group of the induced graph of groups: vertices are the orbits of the two factors, edges are the $w$-orbits, and local groups are the corresponding stabilizers. The peripheral $B$ is conjugate to $aw$ by $s$.

For odd $d$ the graph has one edge. Both factors act with the product of their two reflections a full odd cycle. Their alternating graphs are paths, so both factor stabilizers are killed by the singleton and involution returns of their reflections. For $d=2n$ the first factor has the two parity orbits. Its rotations have odd order $n$ on each, and both alternating paths are filled by the same argument. In the second factor $a$ swaps the parity orbits and $w$ is full on each; the point stabilizer there is $\langle w^n\rangle$. It is the incident edge group, already killed in the first factor. There are two edges, both incident to this second-factor vertex and to distinct first-factor vertices. The graph is again a tree, so the filled stabilizer is trivial. This proof only needs the four reflection return families.

## Exponentially many passing actions without the two full cycles

Let $r,s$ act regularly as the commuting toggles on each of $n$ quartets, regarded as a square made of its four chamber triangles. For a rooted ordered binary tree on $n$ vertices give its root square an incoming side $i$. At each square pair the side $ri$ by $a$ to the incoming side of the left child if present; pair $si$ to the incoming side of the right child if present. All unused sides are $a$-fixed. The triangle surface is a disk, obtained by adding each square along one boundary side. Its $r,s$-orbits are all regular, so $(rs)^2$ already fills their vertex links.

Here $w$ acts identically on every site. At an $a$-fixed boundary site, both $a$ and $aw=sBs$ have singleton returns. Their product kills $w$ there. All ambient conjugates of $w$ are $w^{\pm1}$, so this kills its whole kernel in the stabilizer and the native group is the downstairs disk group. Every resulting action therefore passes. Starting from the named root side the ordered tree is read by propagating through $r,s,a$. Forgetting it costs at most $4n$ readings. This proves the exponential lower comparison.

The [native verifier](verify_full_clock_dihedral_square_actions.py) checks the full-clock classification through degree eight directly in the three-free-generator presentation, testing every remaining involution after normalizing the first clock and reflection.
