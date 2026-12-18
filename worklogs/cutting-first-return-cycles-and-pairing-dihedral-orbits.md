# Cutting first-return cycles and pairing dihedral orbits

Use the [three-block action of the flag mother](reading-the-twisted-square-error-around-its-cycles.md), with left permutations, full successor $V$, and $Y\le K\le V, Z\le V$ in transposition length. This note concerns $D^2=YDZ$, so every second return is a single site. Put
$$
 E=DY^{-1},\qquad T=KY^{-1},\qquad C=ET^{-1}.
$$
The second returns give $x_i x_{Yi}^{-1}x_{D^{-1}Yi}^{-1}=1$. The remaining returns are the ordered products of the $x_i$ on the cycles of $C$.

## When a cut compares two existing letters

Set $a_i=x_{Y^{-1}i}$. The single-site equations say exactly $x_i=a_{E^{-1}i}^{-1}a_i$. Around each $C$-cycle the added word is therefore cyclically conjugate to the product, in the same order, of
$$
                         r_i=a_i a_{T^{-1}i}^{-1}.
$$
Indeed the first factor in $x_{Ci}$ is $a_{T^{-1}i}^{-1}$. The products of the $r_i$ around the cycles of $T^{-1}$ telescope.

**Cut lemma.** If $T\le E$, adding the first returns is equivalent over any group to identifying $x_{Y^{-1}i}=x_{Y^{-1}Ti}$ at every site. The original single-site equations remain available.

The $T$-cycles lie within $E$-cycles and $c(T)+c(C)=n+c(E)$, where $c$ counts cycles. The bipartite incidence graph between the $T^{-1}$- and $C$-cycles, with one edge per site, has $c(E)$ components since $C T=E$. The graph is a forest. A leaf's word forces its surviving $r_i$ to be one. Induction kills every $r_i$. Conversely those identities imply all the new words. In particular a matching $T$ whose pairs split $E$-cycles adds one equality per pair.

## The exact groups for arbitrary involutions $Y,Z$

Here $E$ is also an involution, since $DZD^{-1}=Y^{-1}D$ and $E$ is conjugate to the latter. Conversely any two involutions $Y,E$ give a numerical square by taking $D=EY$, $Z=YD^3$. In fact $YDY=D^{-1}$. The graph with one edge for each transposition in either involution is a union of alternating paths and alternating even cycles, allowing isolated sites and double edges. The single-site equations give the free product of the following groups on these components.

| Component | Divisible by 3 | Otherwise |
| --- | --- | --- |
| Path on $q$ sites | $F_1$ if $3\mid q$ | $1$ |
| Circuit on $2q$ sites | $F_2$ if $3\mid q$ | $C_3$ |

To verify the words, put $z_i=x_{Di}$. They give $z_i z_{Di}=z_{Zi}$. An orbit of $D$ is indexed by $j\bmod q$ with $D(j)=j+1$. On a path there is one such orbit, on a circuit two. The involution $Z$ reverses its order and exchanges the two orbits in the circuit case. Writing a prime for the image orbit (possibly itself), choose an origin there and write $Zj=(b-j)'$. The two rows at $j,Zj$ imply
$$
 z'_{b-j}=z_j z_{j+1},\qquad z'_{b-j+1}=z_{j+1}^{-1}.
$$
Thus $z_j z_{j+1} z_{j+2}=1$ and $z_{j+3}=z_j$. On a circuit the other orbit is determined by the inverse formula with no further condition. Conversely the three-term products and that inverse formula imply the original rows on both orbits. When $3\nmid q$ the single remaining generator has cube one. On a path the inverse formula additionally imposes a reflection on the three slots. With three distinct slots, the two exchanged letters are inverse, so their product equation kills the fixed slot and leaves one free letter. With one slot its square and cube are both one.

The visible subgroup is $\langle Y,Z\rangle=\langle Y,D^3\rangle$. A path on $3q$ sites joins a visible orbit of size $q$ to one of size $2q$, since $Y$ reflects the three residue classes of the $D$-clock. A circuit on $6q$ sites joins three visible orbits. Thus pairings or triple partitions of repeated visible orbits do enter before the $C$-return test. In a path packet every nontrivial site letter is one of the two signs of its one free generator, independent of $q$.

For a path where a cut kills this generator, take
$$
 Y=(0,1)(2,3)(4,5),\quad E=(1,2)(3,4),\quad T=(1,2).
$$
Then $D=(0,2,4,5,3,1)$, $Z=(0,4)(1,5)$, $K=(0,2,3,1)(4,5)$. With $V=(0,2,3,1,5,4)$ the required prefix tests hold, whereas $D\not\le V$. The fixed sites of $E$ have trivial $x$ and the pairs have inverse $x$, directly from $x_i=a_{Ei}^{-1}a_i$. Now $C=(3,4)$ fixes 1 and 2, so the added words kill $x_1,x_2$. The single-site row $x_1=x_{YE1}^{-1}x_{Y1}=x_3^{-1}x_0$ kills $x_3$, hence $x_4$ also. Disjoint copies in consecutive intervals give any number of simultaneously killed free generators.

## Equal involutions force a third prefix

If $Y=Z$, then $D^3=1$. Write $s=Y$. Every full pass in this sector satisfies $D\le K$. In particular at a fixed prefix triple there are at most ${\rm Cat}(n)$ possibilities for $D$.

Indeed the component types above have sizes 1, 2, 3 and 6. Size 2 here is a double edge. A two-site path would give $D$ of order two. Let $t$ count the size-three components plus twice the size-six components and $e$ the size-two components. By the table the single-site group has mod-3 first homology of dimension $t+e$, and $|D|=2t$.

Make a graph with the cycles of $T$ as vertices and the transpositions of $E$ as edges, a dart $i$ incident to its $T$-cycle. Write $h=c(\langle T,E\rangle)$ for its number of components, counting isolated vertices. Since $Y\le K$, $c(T)=c(K)+|s|$. Replacing $E$ by $s$ therefore gives a forest with $c(K)$ components. Its components contain entire $K=T s$ cycles, and the graph has $c(K)$ more vertices than edges. This also proves that its components are exactly the $K$-cycles.

Turn the $s$-edges back into the $E$-edges. On a three-site path slide one endpoint of an edge, which increases the component count by at most one. On a six-site circuit transform one alternating matching into the other by two switches of pairs of edges. A switch increases the component count by at most one. On adjoining both matchings the four endpoints already belong to at most two components of the old graph, so at most one join occurs. The same argument applies in reverse. Thus $h\le c(K)+t$.

In the $E$-graph, $x_i$ on a nonfixed dart denotes its oriented edge letter, arriving at $i$, with $x_{Ei}=x_i^{-1}$. A fixed dart has $x_i=1$. The $C=ET^{-1}$ words are signed closed walks since $Ci$ is reached across the edge at $T^{-1}i$. Their span in the edge space has dimension at most the cycle rank
$$
             |E|-c(T)+h=h-c(K)\le t,
$$
using $|E|=|s|$ on the listed components. Their image must kill all $t+e$ dimensions. Thus $e=0$, $h=c(K)+t$, and the added words have rank at least $t$. The sum of their vectors in each component is zero since every edge occurs in both directions. Hence $c(C)\ge h+t=c(K)+2t$. Conversely $|K|\le |D|+|C|$ implies $c(C)\le c(K)+|D|=c(K)+2t$, proving $D\le K$.
