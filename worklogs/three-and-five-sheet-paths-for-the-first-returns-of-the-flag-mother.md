# Three- and five-sheet path blocks in the Nielsen flag mother

For a connected mixed permutation $\rho$ on the two banks $u_i,w_i$, use the [Nielsen sphere test](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md). Its first returns are $t,v$, and $A(u_i)=w_i$, $A(w_i)=u_{vti}$. Passing requires $c(\rho)+c(A\rho^{-1})=m+2$ and the trivial group with relations $\rho(u_i)=u_iw_i$, $\rho(w_i)=w_i$. A path block is an orbit of two involutions $t,v$ whose transpositions trace an alternating path.

* The number of passing actions up to simultaneous conjugacy on $m$ indices with involutive first returns and every joint orbit of size at most three is at most $C^m$. The mixed cycles may use any available numbers of switches.
* Five-sheet path blocks already give the unrestricted sphere counting problem, even with every site marked. If $R^{(5)}_m$ counts these fully alternating passing actions with five-sheet path blocks, and $r_n$ counts arbitrary passing Nielsen actions on $n$ indices, then
$$
                         r_n\le R^{(5)}_{5n}\le 48 S_{150n}.
$$
Together with the reverse inequality of the Nielsen reduction this makes a uniform exponential bound on the five-sheet actions equivalent to one on all sphere triangulations. Their commutator defect $m-c(t^{-1}vtv^{-1})$ is exactly $4m/5$.

## All involutive blocks of at most three sheets

Let $I$ denote a one-site block. On two sites let $U$ have only a $t$ transposition, $W$ only a $v$ transposition, and $J$ both transpositions on the same pair. A transitive three-site block $P$ necessarily has roles $a,b,c$ with $t=(a\,b)$, $v=(b\,c)$. These exhaust the possibilities. Since $c(t)=c(v)$, there are equally many $U$ and $W$ blocks.

Mark every single-bank run start of $\rho$. Its matched $t$-row and $v$-column have the same number of marks. Each block has at most one two-mark $t$-doublet and at most one two-mark $v$-doublet. Their registration is a partial bijection $\tau$ on blocks, from the former to the latter, with a binary phase per match. The other row/column matches have a single mark per bank.

Write $y_s$ for the $w$-bank letter at index $s$. Along every $w$ run this letter is constant. Multiplying around a mixed cycle gives its positive cyclic $t$-row word because the consecutive $u$ runs run between successive $w$ values, which telescope. Thus each $t$-fixed site has value one. At a $t$-doublet the two $y$ values are $x,x^{-1}$ for one block variable $x$. A single-mark pairing gives exactly its cyclic $t$-row word once each $w$ run is constant. On a two-mark pairing from block $i$ to $j$, after the doublet elimination the sole remaining equation equates $x_i$ to the quotient of the two $y$ values on the matched $v$-doublet of $j$, in the phase order. All $u$ values are given by the adjacent $w$ runs and prefixes. Hence the following is the full presentation.

* A $P$ has $y_a=x,y_b=x^{-1},y_c=1$. Its $v$ doublet, when marked twice, supplies $x^{\pm1}$ to the incoming equation; otherwise $y_b=y_c$ pins $x=1$.
* A $J$ has $y$ values $x,x^{-1}$. Its $v$ doublet supplies $x^{\pm2}$ when marked twice; otherwise it imposes $x^2=1$.
* A $U$ has a variable and no $v$ doublet. A $W$ has only trivial letters and supplies one if its $v$ doublet is marked twice. An $I$ has no variable or doublet.

The directed graph of $\tau$ is a disjoint union of paths and cycles, including isolated vertices. Along a path the variable at its source is a signed power of the variable at its end, by successive elimination. Each $U$ is a source with no constraint on its own variable. Its path must reach a $W$, since any other endpoint would give an infinite cyclic factor. These paths exhaust the $W$ blocks by the equality of counts. Every remaining nonisolated path or isolated $P,J$ has only $P,J$ blocks. If it starts at $J$, the residual cyclic relator has even exponent. If it starts at $P$, its endpoint exponent is $\pm2^j$, with $j$ the number of $J$ targets. Thus a remaining passing path contains only $P$ blocks. Each directed cycle has group $\langle x\mid x^{1-\epsilon 2^j}\rangle$ where $j$ counts its $J$ blocks and $\epsilon$ is the product of its signs. Triviality forces $j=1$ and $\epsilon=+1$. This argument uses the full abelianization, including torsion.

### The cycles after the two-mark registrations

Set $\rho_0=t_Uv_W$, $D=A\rho_0^{-1}$ and $\alpha=\rho\rho_0^{-1}$. The factor of $\alpha^{-1}$ at a two-mark match is a four-cycle alternating between the two marked pairs. Apply all such factors to $D$ first, giving $D'$. A $P$ starts with one $D$ cycle, in order $u_a,w_b,u_b,w_a,u_c,w_c$. In particular its two $v$ marks and its two $t$ marks strictly alternate when both doublets are marked twice. Each of $U,W,J$ starts with two $D$ cycles because $D$ pairs $w_i$ with $u_{ti}$ there. The doublet marks of each bank are split between these two cycles. An $I$ has one cycle.

For a component $H$ of the partial bijection, write $m_H$ for its site count, $q_{t,H},q_{v,H}$ for its row and column counts, and $h_H$ for its number of two-mark matches. Write $f_H=c(D'|_H)$ and put
$$
                 e_H=m_H-q_{t,H}-q_{v,H}+h_H+2.
$$
In each of the group-passing components above one has $f_H\le e_H$.

1. For an $I$ or a path of $P$ blocks, $f_H=e_H=1$. Along the path each four-cycle acts on two distinct present cycles, one per component so far. On its four darts the old first return swaps opposite positions of the alternating four-cycle. Their product is another four-cycle, merging the two old cycles into one.
2. On $U\to\cdots\to W$ with $j$ internal $J$ blocks one has $e_H=1+j$. Track the exiting $t$ pair. Start with two cycles, each carrying one of its darts. On inserting a $P$, an entering single-cycle state remains one by the preceding computation. In a two-cycle state the source pair is split, hence the first return on the four gluing darts is just the transposition of the target pair. Its product with the alternating four-cycle gives two cycles, each containing one source dart and one target dart. Since the next $t$ pair alternates with the target pair on $P$, its two darts remain split. On inserting a $J$, the target pair is split and its opposite-bank successor darts lie one in each arm. Consequently a single-cycle source gives two cycles, each carrying an exit, and a split source gives one cycle (the four-dart first return before gluing is the identity). Thus each $J$ toggles the state. At $W$ the same split target closes the computation, giving $f_H=1$ for even $j$ and $2$ for odd $j$. This proves $f_H\le e_H$.
3. On a directed cycle with one $J$ and otherwise $P$ one has $e_H=3$. Open at $J$ and start with its two cycles, each carrying one $w$ mark of $J$ and one exiting $u$ mark. Each successive $P$ in the preceding split-state calculation keeps the two original arms separate and leaves an exiting $u$ mark in each. At closure the old first return on the four gluing darts is a perfect matching, each pair consisting of one $J$ input and one final output. These are adjacent in the alternating four-cycle, so multiplication gives three cycles. This includes a self-loop at $J$. Thus $f_H=e_H=3$.

### Counting the remaining connections

Let $s$ count the components $H$, $F=\sum_H f_H$, $h=\sum_H h_H$, and $q=c(t)=c(v)$. There are $q-h$ remaining one-mark transpositions $\Lambda$. The global block connections are connected, so at least $s-1$ of these transpositions merge cycles if the edges of a component spanning tree are applied first. Consequently
$$
          m+2-q=c(D'\Lambda)\le F+q-h-2(s-1).
$$
This says $F\ge m-2q+h+2s=\sum_H e_H$. All local inequalities and the global cycle bound are therefore equalities. In particular every component has at most three $D'$ cycles and every $U$–$W$ path contains at most one $J$.

Use the $D'$ orders on the ends of the one-mark transpositions to form a rotation system. Include every $D'$ cycle having no such end as a separate isolated vertex with one face. Its vertex count is $F$ and the face count is $c(D'\Lambda)$. There are exactly $F-s+1$ connected maps: after the $s-1$ tree edges every remaining transposition splits a permutation cycle, so both of its endpoints are already in one map component. Euler's identity and the attained bound give total genus zero. Make a bipartite incidence graph between these planar maps and the $s$ local components, with one edge per $D'$ cycle. It is connected and has $F$ edges and $F+1$ vertices, hence is a tree.

Root the incidence tree. Record the path or cycle of blocks at each local node with its choices of marks and internal phases, choosing an origin for a cycle. These records cost $C^m$ over all nodes, including the distribution of their lengths. They specify all $D'$ cyclic orders there. The other nodes are rooted connected planar maps with $q-h$ edges total and at most $F$ vertices. These have $C^m$ encodings, e.g. by a plane spanning tree and a noncrossing pairing in its boundary order. The rooted incidence tree has an ordered-tree encoding of the same size by ordering the children at a map node through a traversal of the rooted map and at a local node by its at most three $D'$ cycles. Mark the parent slot in each local decoration or map. The cyclic-origin choices aligning the ends at a map vertex with their predetermined $D'$ order cost at most the product of the positive vertex degrees and hence $2^{O(m)}$. Isolated vertices require no origin. The maps then recover every one-mark pair, the path/cycle decorations recover all two-mark matches, and together these give $\rho$. This proves $C^m$ for all involutive blocks of size at most three. The homogeneous $P$ sector has defect $2m/3$.

## Five sheets and full alternation

For an involution $T$ and permutation $p$, put $V=pTp^{-1}$. The fully alternating action
$$
         \rho'(u_i)=w_{pi},\qquad \rho'(w_i)=u_{T p^{-1}i}
$$
has first returns $T,V$. Direct multiplication gives
$$
 c(\rho')=c(T),\qquad c(A'\rho'^{-1})=c(p)+c(T^{-1}VTp).
$$
Indeed $A'\rho'^{-1}$ restricts to $VTpT^{-1}$ on the $u$ names and $p^{-1}$ on the $w$ names. Eliminating $u_i=x_{pTi}$ gives $x_{pi}=x_{pTi}x_i$. The two rows of a $T$-pair imply $x_{Ti}=x_i^{-1}$ and retain one comparison $x_i=x_{pTi}^{-1}x_{pi}$. A $T$-fixed point has $x_i=1$.

Use the five-site paths from the [original Nielsen construction](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md#reading-the-group-and-the-numerical-equality) on each index of a given passing $\rho$. On roles $0,1,2,3,4$ take
$$
       T=(0\,1)(2\,3),\qquad Y=(1\,2)(3\,4),\qquad V=TYT=(0\,3)(2\,4).
$$
The transport $p$ sends the ordered $T$-pair named $\rho(e)$ to the ordered $V$-pair named $e$, for $e$ running through all $u_i,w_i$. The $T$-pairs are ordered $(0,1),(2,3)$ and the $V$-pairs $(0,3),(2,4)$. On fixed points set $p(4_i)=1_{vt i}$ using the original first returns $t,v$. Thus $V=pTp^{-1}$. The two return counts of that construction are $c(p)=c(\rho)+c(A\rho^{-1})=n+2$ and $c(Yp)=n$. Here $T^{-1}VT=Y$ and $c(T)=3n$, giving exactly $5n+2$ in the new flag count.

After the $T$-pair eliminations, the letter values in role order are $u_i,u_i^{-1},w_i,w_i^{-1},1$. The two $V$-comparisons in the new group read $\rho(u_i)=w_i u_i$, $\rho(w_i)=w_i$. Reversing all words gives the original presentation. In particular triviality transfers. The original five-path proof gives transitivity of $\langle Y,p\rangle$ for a passing input. Since $Y=T p T p^{-1}T$, the subgroup $\langle T,p\rangle$ is transitive as well, precisely what is needed for connectivity of the new mixed action with its index pairings.

Each $T,V$ path has intrinsic role order $1,0,3,2,4$, starting at its unique $V$-fixed site. The new action recovers $T,V,p$, so the transport between the named ordered pairs recovers the old $\rho$ up to simultaneous relabelling. This proves the injective inequality. Each path has $TV$ a five-cycle and the commutator $(TV)^2$ also a five-cycle, giving the claimed defect. The sphere transfer gives the other inequality.

[Permutation checks of the local circuits, cycle equality and recovery](verify_three_and_five_nielsen_paths.py).
