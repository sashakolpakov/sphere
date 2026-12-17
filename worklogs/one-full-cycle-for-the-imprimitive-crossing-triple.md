# One full cycle recognizes the finite imprimitive crossing triples

Lift the [three-chord cube construction](a-double-ring-with-a-square-or-cube-at-maximum-chord-genus.md) to \(d\) sheets, in blocks of six consecutive sites in the order of a full cycle \(S\). At positions \(0,1,2\) pair to \(3,4,5\) on sheets prescribed by three independent permutations \(\alpha,\beta,\gamma\), respectively. Give these pairs phases \(1,1,2\). Use the terminal matching \(H\) on the outer faces with terminal-preserving phase. This note treats the choices for which \(H\) is noncrossing in the full \(6d\)-site circle.

In right-to-left function notation put
\[
 T=\alpha\beta^{-1}\alpha,\quad D=\gamma^{-1}\beta,\quad U=\alpha^{-1}\beta,
 \quad P=S\gamma\alpha.
\]
The actual filled group is finite exactly when \(U\) is a full cycle, \(3\nmid d\) and \(c(P)=c(D)\). Every finite outcome has group \(C_3\) and gives an ordinary sphere with \(18d\) tetrahedra on taking its three-sheeted cover. For fixed \(S\), the number of successful labelled triples is at most \(\binom{4d}{d}/(3d+1)\).

## From the sites to four filled words

The three types of terminal paths from positions \(0,1,4\) cross pair types respectively \(AB^{-1}A,BC^{-1},B^{-1}C\). Their terminal sheet maps are \(T,D,\gamma\beta^{-1}\). The internal circuit of type \(AC\) goes around the sheet permutation \(P\), including one forward ring step across the sheet seam. Noncrossing \(H\) kills each terminal path word. These words imply that the \(B,C\) letters on each sheet \(j\) are equal to a common \(b_j\), with \(b_{Dj}=b_j\), and the \(A\) letters \(a_j\) satisfy \(b_j=a_j a_{Uj}\). Thus the native signed group is
\[
 \langle a_j\mid b_j=b_{Dj},\quad
              \prod_{j\in J}^{P} a_j b_{\alpha j}=1\quad(J\in\operatorname{Cyc}(P))\rangle .       \tag{1}
\]
It always maps onto \(C_3\) by \(a_j\mapsto 1\) in additive notation.

Write \(C=U^2 D^{-1}U^{-2}\), \(X=T D^{-1}\), \(Y=(ST)C\), and \(D_2=C^{-1}\). The original permutations can be recovered as \(\alpha=TU,\ \beta=TU^2,\ \gamma=TU^2D^{-1}\). The inner \(0\)-to-\(3\) matching is planar exactly when \(c(T)+c(ST)=d+1\). In its disk complement, the gaps between \(0_i\) and \(3_i\) group according to the cycles of \(T\); the gaps after \(3_i\) group according to \(TS\), since their exterior boundary goes to \(0_{Si}\) and thence to \(3_{TSi}\). In each region the other matching must be noncrossing. Equivalently, for transposition distance, the remaining tests are \(D\in[1,T]\) and \(\gamma\beta^{-1}\in[1,(TS)^{-1}]\), the latter equivalent to \(C\in[1,(ST)^{-1}]\) by conjugation with \(T^{-1}\). They give
\[
 c(D)+c(X)=d+c(T),\qquad c(D_2)+c(Y)=d+c(ST).                              \tag{2}
\]

Take the free mother group on \(U,D,X,Y\), using the same names for its permutations. In the point stabilizer fill the first returns of \(D,X,Y,W=YU^2XDU\). Add the arrow \(D_2=U^2DU^{-2}\); all its returns are filled as conjugates of the \(D\) returns. The incidence of \(D,X\) cycles within each \(T\)-cycle is a tree by (2), and the same holds for \(D_2,Y\) in each \(ST\)-cycle. The resulting pieces join by the incidence tree of the \(T\)- and \(ST\)-cycles. Indeed the sites connect these two partitions transitively by \(S\), and \(c(T)+c(ST)=d+1\). Therefore all \(D,D_2,X,Y\) arrows can be gauged to the identity simultaneously: propagate once around each filled cycle, then into the next tree piece at its shared site. The definition of \(D_2\) now imposes \(b_j=b_{Dj}\) on the two-step \(U\) transports. Each \(W\) step reads \(a_j b_{\alpha j}\) and its site permutation is \(P=YU^2TU\). This establishes (1) as the actual point-stabilizer quotient.

## The full-cycle test

Change free basis to \(U,D'=U^2 D U^{-2},X'=U^2 X U^{-2},Y\). The four filled words become \(D', X',Y, YX'D'U^3\) up to conjugacy. Split along \(K=U^3\) using the [cyclic-power incidence presentation](fixed-betti-bounds-for-cyclic-power-schreier-fillings.md). Its local vertices are the orbits of \(\langle K,D',X',Y\rangle\); its other vertices are the cycles of \(U\); its edges are the cycles of \(K\). A local orbit is the connected cover of the five-holed sphere with boundary words \(D',X',Y,K,(YX'D'K)^{-1}\), filling all boundary components except those of \(K\). Each remaining oriented boundary is attached to the circle of its containing \(U\)-cycle by degree \(3/\gcd(3,|J|)\), with conjugating letters for edges outside a spanning tree. This also follows directly from Schreier arrows for \(K=U^3\). The local surfaces and attaching exponents are therefore determined by the permutation data.

If the quotient is finite, the incidence is a tree and every local surface is planar: graph loops and local handles would survive on killing all circle groups and all local boundary loops. A circle of degree one as a graph vertex contributes a \(C_3\) factor on killing all local groups, while a degree-three circle contributes nothing. Thus at most one \(U\)-cycle has length coprime to three. There must be one. Indeed the epimorphism in (1) gives one on each \(U\)-arrow and zero on the \(D',X',Y,K\) arrows modulo three. For planar local groups all generators come from their boundary loops. If every \(U\)-cycle length were divisible by three, the map would therefore vanish on every vertex group and on the entire tree of groups.

Suppose there are \(t\) further \(U\)-cycles of length divisible by three. There are \(w=1+3t\) edges in the incidence tree and \(u=1+2t\) local vertices. Overlay the partition into these local orbits and its image under \(U^{-2}\). Each \(K\)-cycle belongs to a single part of both partitions since \(U\) commutes with \(K\). Their bipartite incidence therefore has at most \(w\) distinct edges. It is connected: \(S=Y D' U^{-2}D'^{-1}X'^{-1}U^2\) is full, with its two factors preserving the two partitions respectively. Hence \(2u-1\le w\), forcing \(t=0\). Thus \(U\) is full of length coprime to three.

Conversely for such \(U\), the local graph of groups has a single local surface with one boundary and a single circle, attached by degree three. A degree-\(d\) cover of the five-holed sphere has Euler characteristic \(-3d\). After filling the four families its number of caps is \(c(D')+c(X')+c(Y)+c(P)=3d+1-c(D)+c(P)\) by (2). The local surface has genus \((c(D)-c(P))/2\). It is a disk precisely at the stated equality, in which case the sole relation is a cube and \(Q=C_3\).

For the count, relabel a full \(U\) to a fixed full cycle. Conjugation gives equal counts for all specified full \(S\), and independently for all specified full \(U\), so the two factors of \((d-1)!\) cancel. The permutations give \(P^{-1}Y X'D'=U^{-3}\). At equality their four transposition lengths sum to \(d-1\). The partial products therefore form a three-element multichain in the noncrossing partition lattice of the full cycle \(U^{-3}\). There are \(\binom{4d}{d}/(3d+1)\) such multichains. Each factorization and \(U\) recover \(D,X,T,S\), hence the three original pairings. [Armstrong, type A multichain enumeration](https://ecommons.cornell.edu/entities/publication/50aefbe3-67ca-4ab7-9b5f-4530a8875361)

The [counter and literal face-table check](verify_imprimitive_crossing_triple.py) gives exactly \(1,2,0,22,142,0,2907\) finite labelled triples for fixed \(S\) at degrees one through seven. At degree seven, grouped by transposition length of \(D\) from zero through three, the counts are \(93,1498,1267,49\). This counts registered inputs. Passing to unmarked covers may identify inputs, and the upper bound here applies to this particular family of lifts.
