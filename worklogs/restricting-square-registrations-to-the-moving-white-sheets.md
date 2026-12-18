# Restricting square registrations to a common set of moving white sheets

Let a family of [square registrations](two-planar-schreier-pairs-with-one-square-relation.md) share the same named black chart $(X,R)$. Write $U=RX$, and use left permutations. Assume that all white permutations $Y$ have support in the same set $XH$, with $h=|H|\geq1$. Assume simultaneous transitivity and planarity of each colour pair on its orbits. Each white permutation $S$ satisfies $S=RY^{-1}X$.

**Compression theorem.** There is a common named black chart on $d'\leq4h-2$ sheets supporting distinct square registrations indexed by all distinct inputs, with the same filled point stabilizers. It has the same number of black components. If the black chart is connected, $L$ passing inputs on the original named chart yield
$$
                   S_{1728d'}\ \geq\ L/(2304d').
$$
The estimate is independent of the original sheet count. In particular a stock with $\log L/h$ unbounded would give the superexponential sphere lower bound.

## Keep the marked ends and their black successors

For $u\notin H$ we have $S(u)=U(u)$. The arrows $u\mapsto Uu$ at those sites break the $U$-cycles into paths ending on $H$, together with the full cycles that miss $H$. An isolated marked end is a path of length zero. Name a path by its end. Closing the end of each path to the beginning of another describes $S$ by a unique permutation $\pi$ of $H$. On the remaining full cycles $S=U$. Let $\theta$ be first return of $U$ on $H$. If $u\in H$, then $Uu$ is the beginning of the path named $\theta u$, while $Su$ is the beginning of the path named $\pi u$. Thus
$$
                Y(Xu)=X\pi^{-1}\theta u\quad(u\in H),
                  \qquad Y(i)=i\quad(i\notin XH).                  \tag{2}
$$

Retain $M=H\cup XH$, of size at most $2h$. Restrict each cycle of $X^{-1}$ and $U$ to its retained sites in the original cyclic order, dropping empty cycles. These are the rotations of the black bipartite map with product $X^{-1}U$ conjugate to $R$, so they are planar on each orbit. In detail, $(X^{-1},U)$ has the same orbit partition and the same three cycle counts, up to ordering, as $(X,R)$. Restricting the rotations deletes the other edges from this plane map and removes isolated vertices. Every resulting component inherits a plane rotation. Denote the restricted rotations by $\widehat X^{-1},\widehat U$. Crucially $\widehat Xu=Xu$ for every $u\in H$ since both endpoints of that arrow survive.

Form $\widehat S$ by closing the retained paths by the same $\pi$, then $\widehat R=\widehat U\widehat X^{-1}$ and $\widehat Y=\widehat X\widehat S^{-1}\widehat R$. The first-return clock $\theta$ on $H$ is unchanged. Equation (2) therefore preserves $Y$ on $XH$, with all other sheets still fixed. On retained sites $\widehat S$ is exactly the restriction by first return of $S$. Indeed, erasing unmarked sites only shortens the paths composing each cycle; whole paths closing by $\pi$ retain their named ends. In the white rotation pair, all erased sheets are $Y$-fixed leaves. A white component erased in its entirety consists of a single $S=U$ cycle disjoint from $M$. All remaining components preserve their white orbit partition on retained sites and remain planar. This holds for every choice of $\pi$ in the stock.

## Restore each old black component

Every restricted black component contains a site of $H$. Every site is marked or an $X$-successor of a mark, and the two members of each such pair belong to the same restricted component. So there are at most $h$ restricted black components. Every old black component retains at least one site. A black orbit missing $M$ has $Y=1$ and $S=U$ throughout and is therefore a joint orbit of its own, contrary to transitivity with $H$ nonempty.

Reconnect the restricted parts of each old black component in any fixed tree order. For each join, take one new sheet on each of the two sides, insert it into a $\widehat U$-cycle on that side and initially make it $\widehat X$-fixed. These are pendant edges of the black chart. Now make the two new sheets a $\widehat X$-transposition. This merges one cycle of $\widehat X^{-1}$ and one of $\widehat X^{-1}\widehat U$ across the two sides while leaving $\widehat U$ unchanged. The joined component is connected and planar by the cycle formula. None of the new sheets belongs to $H$ or changes $\widehat X$ on $H$. Continue defining the white pair by closing the enlarged paths as before. This inserts $\widehat Y$-fixed leaves into $\widehat S$-cycles and does not change a path name or the cycle order of old marks. In total at most $2(h-1)$ sheets have been added.

## Equality of the presentations

Let the incidence graph have one vertex per black or white orbit and an edge $e_z$ per sheet. For $u\notin H$ the row at $Xu$ identifies $e_u=e_{Su}$. These edges have the same black and white endpoints. Imposing just these rows leaves one parallel-edge representative per path or full $U$-cycle above. Each remaining square, at $Xu$ for $u\in H$, reads
$$
              e_{Xu} e_{X\theta^{-1}\pi u}^{-1} e_{Su}e_u^{-1}=1.       \tag{3}
$$
Here $e_{Su}$ is represented by the path named $\pi u$. The first two occurrences are represented by the paths or full cycles containing the indicated sites of $XH$. The last occurrence is the path named $u$.

An erased full $U$-cycle disjoint from $M$ has one edge left after the identifications. Its white endpoint is a separate orbit of $Y=1$ and $S=U$. This edge is pendant and occurs in none of (3); erasing it and its white endpoint preserves the group. Every other representative keeps the same black and white endpoints after restriction and reconnection. Thus the reduced incidence graphs agree after these pendant deletions, and (3) agrees letter for letter. Inserting the extra sheets only lengthens existing paths or cycles. Choosing the same incidence spanning tree in these reduced presentations proves equality of the filled groups. It also proves connectedness of the compressed incidence graph, equivalently simultaneous transitivity.

Distinct inputs have distinct $\pi$. The common new chart retains every named end and knows the first site on each retained path, so the compressed $\widehat S$ recovers $\pi$. If the black chart is connected, its automorphism group acts freely on sheets, hence has at most $d'$ elements. Dividing by this and applying the rectangle transfer proves the count. For disconnected black charts the argument gives the same result with $|\operatorname{Aut}(\widehat X,\widehat R)|$ in place of $d'$.

The [direct square-group check](verify_moving_white_sheet_compression.py) starts with 48 sheets, two deleted black connector edges and an entirely erased eleven-sheet white orbit. Restriction splits the surviving black pair. Reconnecting gives six sheets and preserves both a trivial group and infinite cyclic examples.
