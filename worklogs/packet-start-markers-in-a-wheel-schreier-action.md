# Packet-start markers in a wheel Schreier action

Let $t,P$ be full cycles on $n\ge3$ indices. Choose nonempty starts $J$, let $C$ be the first return of $P$ on $J$, choose $j_0\in J$ and put $u=C^{-1}j_0$. Let $\eta$ be any permutation of $J$. A packet starts at $j\in J$ and follows $P$ until just before its next start. Write $W$ for the linear $P$-order beginning with $j_0$.

There is a [square action of the mother group](two-planar-schreier-pairs-with-one-square-relation.md) on $2(1+2n+|J|)$ rectangle sheets with the following two exact planar tests and stabilizer presentation. Use left permutation composition. Let $t_J$ be the first return of $t$ on $J$.

1. The black pair is planar precisely when $\eta\le t_J$ in absolute order.
2. On the sites $O,A_i,B_i,M_j$, form the circle $\kappa$ by listing $O$, all $A_i$ in $t^{-1}$ order from a chosen numerical cut, and then the $B_i$ in $t^{-1}W$ order, with $M_i$ immediately before $B_i$ for each $i\in J$. Define $q$ by pairing $A_{P^{-1}i}$ with $B_i$ for $i\notin J$ and fixing the remaining $A$'s. On starts take $M_j\mapsto B_j\mapsto M_{\eta^{-1}Cj}$, inserting $O$ into the arrow out of $B_u$. The white pair is planar precisely when $q\le\kappa$.
3. With generators $x_i$ the complete square stabilizer has relations
   $$
   \begin{aligned}
      x_i &= x_{ti}x_{P^{-1}i} &&(i\notin J),\\
      x_j &= x_{t\eta^{-1}j}x_{tC^{-1}j}^{-1}x_{C^{-1}j} &&(j\in J),\\
      x_u &= x_{tu}.
   \end{aligned}
   $$
   If the two tests pass and the group is trivial, the sphere transfer applies. For fixed $t,J,j_0,\eta$ and numerical cut, $L$ different passing orders give, by the [four-tetrahedron transfer](four-tetrahedra-per-square-schreier-site.md),
   $S_{4d}\ge L/(96d)$ at $d=2(1+2n+|J|)$. The black pair is fixed and connected, and the white registration recovers $P$ from its order of the $A_i$.

## Constructing the actions

Use the [Schreier path presentation](cyclic-registrations-on-an-ordered-tree-of-schreier-paths.md). Let $H=\{O,A_i,B_i,M_j\}$. Take a second copy $\bar H$ and $X$ interchanging matching copies. The ordered list at $O$ is $(O,A_i\text{ in }t^{-1}\text{ order})$. The list at $A_{ti}$ is $(M_i,B_i)$ when $i\in J$ and $(B_i)$ otherwise. Other lists are empty. Write $l(v)$ for the owner of $v$'s list. The path ending at $z$ consists of the barred entries of its ordered list followed by $z$.

The old return $\theta$ on $H$ fixes $O$, exchanges $A_i,B_i$, and sends $M_j$ to $M_{\eta j}$. Close paths according to $\theta$ to get $U$, and put $R=UX$. The new return $\pi$ lists $O$, then for each successive packet its marker, its $A$'s in packet order and its $B$'s in reverse packet order. Closing by $\pi$ gives the full cycle $S$ and $Y=XS^{-1}R$.

In the black rotation graph $(X,U)$, suppress each transposition of $X$ to an edge. Before inserting markers the graph is a wheel with rim labels in $t$ order, together with an adjacent loop at $O$. At rim vertex $i$, its three cyclic incidences are the incoming rim edge, the root spoke, and the outgoing rim edge. The new marker at $A_{tj}$ occurs between the outgoing and incoming incidences and hence on the outside circuit. That circuit runs in $t^{-1}$ order. The added edges join these sites to vertices rotating by $\eta$. The outside face splits into $c(\eta t_J^{-1})$ faces. The Euler change from the plane wheel is $c(\eta)+c(\eta t_J^{-1})-|J|-1$, giving the first test. The white pair restricts after deleting fixed leaves to $(q^{-1},\kappa)$, since $q=\theta^{-1}\pi$ and the lists are read in $\pi$ order. This proves the second test.

Let $g_v$ denote the path generator and anchor $g_O=1$. The square at $z$ says $g_{\pi z}=g_{l(qz)}g_{l(z)}^{-1}g_z$. Put $x_i=g_{A_i}$. Inside each packet the $A$ steps give the nonfirst relations. Its last $A$ moves without a change to its $B$. Returning on the $B$'s undoes each of those increments. Thus $g_{B_i}=x_i$ everywhere. The step from $M_j$ to $A_j$ has identical parents on both sides and gives $g_{M_j}=x_j$. The steps out of the first $B$'s now give the start relations. The split at $O$ gives $x_u=x_{tu}$ and $x_{j_0}=x_{t\eta^{-1}j_0}$, equivalently the stated root equation and the ordinary start relation at $j_0$. These substitutions eliminate the auxiliary generators without introducing additional rows.

## Vanishing along cyclic dependencies

Take $\eta=C$. The black test is that $P$ and $t$ give the same cyclic order on $J$. Every start generator equals a common $y$. The white test consists of the displayed uncut pairs, the adjacent pairs $(M_j,B_j)$ for $j\ne u$, and the one triangle $(M_u,B_u,O)$. In particular the positions of $tP v$ in $W$, for $v\in P^{-1}(J^c)$, must follow the numerical $t$ order of $v$ starting at the prescribed cut. They must all precede $tu$ in $W$ so that their chords lie on the same side of the root triangle as the $A$'s.

Suppose $i=tu$ lies outside $J$ while $ti$ and $P^{-1}i$ lie in $J$. Its row gives $x_i=y^2$ and the root gives $x_i=y$, so $y=1$. On $J^c$, draw the arrows $i\to ti$ and $i\to P^{-1}i$ whenever their ends lie in $J^c$, retaining multiplicities. The group is trivial if each strongly connected component is either an acyclic singleton or has exactly one more internal arrow than vertices. Process the sink components first. Once all external inputs at a component are $1$, a singleton without a loop vanishes. In a component with the specified excess, every vertex has at least one internal outgoing arrow. Exactly one vertex has two, and all other rows equate their generator with the one at the far end of their single arrow. Those paths reach the branching vertex by strong connectivity. Its row becomes $z=zz$, killing the whole component.

For example take $t=(0\ 1\ 2\ 3\ 4\ 5\ 6)$, $W=(2,4,5,6,0,1,3)$, $J=\{0,2\}$ and first numeric $A$-site $A_5$. The pin is $1$. The component on $4,5,6$ has four internal arrows and collapses by its branching row. The [native verifier](verify_packet_start_markers.py) checks both Euler defects and computes the unreduced square group independently. The criterion allows cyclic dependencies at linear cost. Unbounded normalized log counts would require a stock of registrations satisfying both circle tests at that cost.
