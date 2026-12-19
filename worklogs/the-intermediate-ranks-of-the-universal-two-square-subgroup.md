# The intermediate ranks of the universal two-square subgroup

Use the [two-square model of the cubic mother](two-fixed-square-charts-for-the-universal-cubic-extension.md). In $F=\langle k,z\rangle$ take $L=\langle z,k^{-1}z^{-1}k^2\rangle$. Fix $Y,Z$ transitive together on $n$ sheets, name one sheet $o$, and prescribe the $L$ action by $Z,Y$ respectively on these generators. Put $T=\operatorname{Stab}_L(o)$.

Every solution of $K^2=YKZ$ gives $B=\operatorname{Stab}_F(o)$ with $T=B\cap L$. Both $B,T$ have rank $n+1$. **Every strict intermediate subgroup $T<H<B$ has rank at least $n+2$.** More precisely its core contains one of at most $2^n$ explicitly described connected graphs as a free factor. For a pair of solutions the corresponding factor in their intersection has an exact formula in terms of the positions where the solutions agree.

These conclusions hold before the extra test $B=\langle\!\langle T\rangle\!\rangle_B$. The subgroup $T$ is fixed independently of $K$. Conversely every index-$n$ overgroup $B\le F$ of $T$ with $B\cap L=T$ gives one solution since $[L:T]=n$ already gives all the cosets. Transport along $L$ gives the unique action on the prescribed names.

## A fixed folded graph and all the identifications over B

Represent $L$ by the three-vertex graph of the two squares, based at $r$. Reading directed paths from left to right, its positive edges are
$$
    w\xrightarrow{k}v\xrightarrow{k}r,\qquad
    w\xrightarrow{z}v,\qquad r\xrightarrow{z}r.
$$
It is malnormal in $F$. Indeed the simultaneous transitions on unordered pairs of distinct vertices form just the path
$$
                \{w,r\}\xrightarrow{z}\{v,r\}
                       \xleftarrow{k}\{w,v\}.
$$
A reduced nonempty word cannot give a closed walk here, as each edge is uniquely labelled. Equivalently no two distinct vertices support a common nontrivial reduced loop. This proves malnormality since the full Schreier graph just adds trees to this folded core. If a nontrivial word fixed distinct cosets, stripping its conjugating prefix and suffix would give a cyclically reduced loop at two different core vertices.

For a particular solution $K$ the graph of $T$ based at $r_o$ is the connected $n$-sheeted lift
$$
 v_i\xrightarrow{k}r_{Ki},\quad w_i\xrightarrow{k}v_{Ki},\qquad
 w_i\xrightarrow{z}v_{Zi},\quad r_i\xrightarrow{z}r_{Zi}.
$$
Its coordinates change by $K$ on $v$ and $K^2$ on $w$ to give the fixed graph in the linked note. In particular its rank is $4n-3n+1=n+1$. The map to the Schreier graph of $B$ sends all three vertices of subscript $i$ to $i$.

Now map the fixed graph to the Schreier graph of $H$. This map sends a vertex reached by a path to the endpoint of that path from $H$, well-defined since $T\le H$. Only vertices of equal subscript can be identified because $H\le B$. Put $S=\{i:r_i=v_i\text{ in the image}\}$. Applying the two edge permutations and their inverses gives
$$
        w_i=v_i\iff Ki\in S,\qquad w_i=r_i\iff Zi\in S .
$$
Thus for each $i$ the three membership bits
$$
             1_S(i),\quad 1_S(Ki),\quad 1_S(Zi)                     \tag{1}
$$
contain zero, one or three ones. These bits determine the vertex quotient completely. They suffice as well. For any $S$ with no row of weight two, identify the indicated pairs at each $i$. This is an equivalence relation and the edge implications work in both directions, so the image is folded. For example at a common source of two $k$ edges their targets must be the same because $w_i=v_i$ forces $v_{Ki}=r_{Ki}$. A folded graph embeds in the Schreier graph of its based loop subgroup by uniqueness of lifting reduced words, as in the [finite-index argument](the-relative-stabilizer-of-the-two-registration-graphs.md#the-finite-index-case-for-the-based-subgroup). No vertex is lost since every vertex still has incident edges of both labels. Thus all these image graphs really occur.

## The rank formula

Let $a$ count the rows of weight three and $b$ those of weight one. Then $3|S|=3a+b$. The graph has $3n-2a-b$ vertices. Among the $2n$ edges of each label, exactly $|S|$ pairs are identified. The rank is consequently
$$
        4n-2|S|-(3n-2a-b)+1=n+1+\frac b3 .                           \tag{2}
$$
The image graph gives a free factor of $H$, by extending a spanning tree of it to one of the Schreier graph of $H$. If $b=0$ then $S$ is invariant under $K,Z$, hence also $Y$, so it is empty or full. In the first case the factor is $T$, and any strict enlargement by a free factor adds rank. In the second case the image is the entire graph of $B$, forcing $H=B$. This proves the strict intermediate rank bound.

For two solutions $K,K'$ use $H=B_K\cap B_{K'}$, where the subscripts here denote point stabilizers. The image of $v_i$ in the second coset action is $(K')^{-1}Ki$, since the edge labelled $k$ leads to $r_{Ki}$. Thus $S$ is exactly $\{i:Ki=K'i\}$. Formula (2) gives the rank of the image of the common subgroup graph in the paired action. The rest of the intersection graph can add rank. The $2^n$ estimate counts the possible intermediate images relative to **one** solution and does not bound the number of solutions sharing any image.

[Checks of the pair graph, closures, and intermediate ranks](verify_universal_intermediate_ranks.py)

## A pairwise rank bound for the number of solutions

Suppose for every pair in a family the common image graph in the paired action has rank at most $n+1+d$. Then the family has size at most
$$
          \sum_{j=0}^{\min(n,8d+1)}
             \binom nj \left(\binom n2\right)^j .                               \tag{3}
$$
This gives an exponential upper bound whenever $d=O(n/\log(2n))$. In particular an unbounded normalized log count needs pairs whose common image rank exceeds the base rank by $\omega(n/\log n)$ along a subsequence.

Indeed, put $S=\{i:Ki=K'i\}$ and draw the Schreier graph of $K,Z$. For $i\in S$ we have $Ki\in S$ exactly when $Zi\in S$. Thus each colour has $|S|-a=b/3$ arrows leaving $S$, and as many entering $S$. The total directed edge boundary of $S$ is **four times the excess rank** in (2).

Suppose $p$ indices each admit two prescribed distinct images, with all binary combinations realized. Choose $K$ realizing the first option everywhere on these indices. In a spanning tree of its connected Schreier graph pair $\lfloor p/2\rfloor$ disjoint pairs of these indices by edge-disjoint paths. Root the tree and pass at most one unpaired index upward from each subtree, pairing all the others at the current vertex. Choose $K'$ realizing the first option at one end of each path and the second at the other. Each path crosses the boundary of $S$, so $\lfloor p/2\rfloor\le4d$.

For completeness, to count functions from $n$ sites to $n$ images when at most $p$ sites admit such binary choices, project away one site. Count each projection once. If it has $r$ extensions the remaining $r-1$ copies can be charged to the $\binom r2$ pairs of possible images there. For a fixed pair the corresponding projections allow binary choices on at most $p-1$ sites, since the omitted site could be added. This gives the binomial sum by induction with the alphabet size held fixed, starting at one function when no binary choice is possible. Taking $p\le8d+1$ gives (3).

The rank restriction need not hold even for genuine passes. In the [independent eight-site construction](independent-solutions-of-one-connected-twisted-square.md) take opposite choices in every one of the $r$ copies. The solutions agree exactly at positions $0,5$ in each copy, and both those images $1,6$ lie outside the agreement set. Hence $b/3=2r=n/4$. Linear excess alone does not force superexponential multiplicity.

## Forcing individual identifications

Write $H_S$ for the subgroup carried by the image graph for a permitted $S$. If $Q_K=1$, the abelianization of $H_S/\langle\!\langle T\rangle\!\rangle_{H_S}$ is free abelian of rank $b/3$. Indeed $T_{\rm ab}\to B_{\rm ab}$ is onto by normal generation and is therefore an isomorphism between free abelian groups of the same finite rank. The factorization through $(H_S)_{\rm ab}$ splits off the image of $T_{\rm ab}$. Apply (2) to the complement.

Choose paths in the graph of $T$ from the base to each vertex. For $i\in S$ take the loop in the image that goes out to $r_i$ on one such path and back from $v_i$ on the reverse of the other path. If $D\subseteq S$ forces all of $S$ by the rule that two true entries of (1) force the third, then $H_S$ is generated by $T$ and just the $|D|$ indicated loops for $i\in D$.

Indeed this generated subgroup lies in $H_S$. In its Schreier graph the $D$ pairs are identified. The edge implications and transitivity of identification force every identification of the image graph for $S$. All based loops of that graph consequently close in this Schreier graph, giving the reverse inclusion. In particular $|D|\ge b/3$ even without normal generation, by (2).

For $S$ the whole sheet set this determines $B$ exactly. In the fixed graph coordinates the vertices $v_i$ used for the loops are $v_{Ki}$. Thus specifying $D$ and the values of $K$ on $D$ suffices, with at most $\binom{n}{d}n^d$ solutions admitting such a set of size $d$. Equivalently the agreement set with any second solution containing $D$ must be full. Consequently a superexponential family must also escape all forcing sizes $O(n/\log(2n))$.
