# Rooting a sphere inside a four-tetrahedron join

Let $a_n$ count fully flagged one-vertex sphere triangulations and $A(z)=\sum_{n\ge1}a_nz^n$. Forgetting the root reveals a symmetry of the [four-tetrahedron join](four-tetrahedron-joins-at-the-one-vertex-growth-rate.md). Every genuine prepared shore in an unflagged table has an opposite genuine shore. The two shores together contain the whole table and overlap in exactly the join's four tetrahedra. Distinct sets of four tetrahedra obtained this way are disjoint. We call each such set a collar. Throughout, a genuine shore has a connected exterior and is an actual two-pillow ball from a flagged one-vertex sphere.

In particular, the number of flagged tables of size $N$ whose root tetrahedron belongs to a collar is exactly

\[
                   24\sum_{i+j=N-4}a_i a_j.                              \tag{1}
\]

The sum is over ordered positive sizes. A separate consequence is a four-tetrahedron splitting operation with a unique multiset of terminal spheres. We also obtain an exact recurrence for all binomial moments of the number of visible collars.

## Reversing a collar

Use the parameter corner labels in the [native pillow preparation](verify_pillow_slit_words.py). The four cells form an inner pair and an outer pair. With corresponding corners named consistently, each of the inner twins meets the old child $X$ across face 3, its twin across faces 0 and 1, and its corresponding outer cell across face 2. Each outer cell meets its twin across faces 0 and 3 and the old parent $P$ across face 1. All internal maps in these labels are the identity. The two exterior pairings at each end may have arbitrary maps.

Exchange the two pairs and apply the corner transposition $(1\ 3)$ to all four cells. This gives the identical six internal pairings in the reverse description. To see that the reversed child is the original parent, restore its receiving face across the two old face-1 banks by matching corresponding collar coordinates. This is exactly the original face map of $P$, by the two attachments of the original join. Relative to either incoming bank those coordinates now supply a full flag for preparing $P$. The matching across the other end restores the old face of $X$. This check works when the two banks in an old sphere lie on the same tetrahedron. It takes place on the formal facets before any outside vertex identifications.

For any actual unrooted occurrence, first flatten it to obtain its parent by the [relative removal argument](exact-occurrences-of-inserted-one-vertex-spheres.md). Its two newly private vertices and the third rim vertex have distinct degrees in the isolated ball. The outer twins are its two exit tetrahedra, and their single inward neighbours outside that pair are the inner twins. Hence both its four collar cells and its old child are determined. The reversal just constructed gives its opposite occurrence, with the same four cells together with all the old parent tetrahedra. Reversing twice restores the original shore. Removing only the four collar cells in the dual leaves two nonempty connected sides. Each is an old closed sphere with one dual face edge removed, and a connected even graph has no bridge.

Suppose two distinct collars $C,D$ share a chamber. Its unique double-edge neighbour is its twin. Its other two neighbours lie respectively in the other twin pair and outside its collar, and are distinct. Thus the two collars share an entire twin pair. If a chamber lies outside $C\cup D$, root it. For each collar take its direction whose shore avoids this root. The [rooted disjointness and private-cell result](four-tetrahedron-joins-at-the-one-vertex-growth-rate.md#why-the-candidate-regions-are-nested-or-disjoint) says their four collar cells are disjoint, a contradiction. If $C\cup D$ exhausts the table, the complement of $C$ is just the other twin pair of $D$, hence connected, again a contradiction. The same four cells cannot give two different collars because their twin pairs and the two pairs of external banks determine the splitting up to reversal.

Write $k(T)$ for the number of unrooted collars of a table $T$. For each root outside a given collar, exactly one of its two shores avoids the root. A root inside that collar belongs to both shores. Consequently the total number of root-avoiding genuine occurrences of all sizes is $k(T)-\mathbf 1_{\{\text{root in a collar}\}}$.

## Counting the flags

Give an unflagged table weight $1/|\operatorname{Aut}(T)|$, allowing both orientations. A full flag acts as a rigid marking on a connected table. A marked collar has four framings: choose its child side and its incoming bank. In the isolated guest the three boundary degrees then prescribe the order on that bank. This specifies full flags on both restored spheres, including the corner order on the parent that realizes the chosen attachment with identity alignment. Conversely, from these two flags insert at the parent's specified bank with this fixed alignment. The six corner alignments of the original join are precisely the six possible orders of the three parent corners here. The four collar framings account for both orders of the sides even at equal sizes. Any automorphism preserving a framing fixes an ordered tetrahedron and is trivial.

It follows that the weight of tables with one marked collar is $[z^{N-4}]A(z)^2/4$. Each collar contains four chambers with 24 flags each. The disjointness theorem converts the count of marked root incidences into (1). At $N=6$, (1) gives $24\cdot12^2=3456$ flags inside collars. The 42 unflagged tables with one collar have two size-five shores apiece. Their 1728 remaining flags each admit one root-avoiding size-five shore. The [native verifier](verify_exact_one_vertex_patterns.py) obtains precisely these 42 types by forward construction and by the independent reverse census.

At six and seven tetrahedra every collar has a size-five shore, since its two old sides have positive sizes summing to $N-4$. Testing every shore before excluding the root gives **1,877,376** collar-free flags at $N=6$ and **27,938,580** at $N=7$. The six-cell run regenerates the entire census. At seven cells the faster verifier regenerates all 24 dual pairings that admit a five-cell candidate and uses the completed census totals at the other 335 pairings. Their dual graphs certify that all those flags belong to the collar-free count.

## Splitting several collars

Suppressing a collar removes four cells and restores the unique face pairing on each of the two sides. The output consists of two closed one-vertex spheres. Another already visible collar survives, including its internal maps. Here are details at adjacent collars, where this last assertion needs care.

Let $D$ be the collar to keep and write $U,V$ for its two old sides. A distinct collar $C$ is connected and disjoint from $D$, so it lies in, say, $U$. Of the two shores of $C$, let $B$ be the one not containing $D$. Then $B\subseteq U$, since $V$ is connected to $D$ away from $C$. Splitting $C$ on the side containing $D$ replaces $B$ by the pairing of its two exterior banks. If $U\setminus B$ is nonempty, this replacement leaves it connected. Indeed $U$ was connected, and a connected two-terminal subgraph can be replaced by the edge between its terminals. If only one terminal lies in $U\setminus B$, deleting the one-ended portion still leaves the remainder connected. Thus $V\cup D$ is the very same prepared guest with a connected exterior.

The sole other possibility would be $U=B$. Restoring $U$'s original face when suppressing $D$ would then close the genuine two-triangle-boundary ball $B$ by pairing its two faces. Its three distinct rim vertices can give a one-vertex closure only under a three-cycle. That closure has fundamental group $\mathbb Z/3$: the quotient boundary has one edge and a triangular 2-cell of degree three, and the interior is one 3-cell. This contradicts the closed sphere on the $U$ side. In particular suppression cannot cap off an empty region between two visible collars.

Both orders of suppressing $C,D$ now give the same three sphere tables. On every surviving bank follow the old facet map through any deleted pair of portals by its prescribed affine map until the next surviving bank. The composition is independent of which collar was suppressed first. Faces already paired in a single parameter tetrahedron follow the same rule. This gives a local diamond also with the old tetrahedra individually labelled. On a disjoint union, reductions in different components commute. Each suppression strictly decreases total tetrahedron count, so induction on that count gives a unique terminal union, up to isomorphism and order of its components. One can retain the labels of the surviving tetrahedra and record the four labels removed at each suppression in an unordered set, since the same diamonds preserve those data.

If the terminal union consists of $s$ spheres with sizes $n_1,\ldots,n_s$, every split history gives a binary tree of joins with the exact size identity
\[
                      N=\sum_{i=1}^s n_i+4(s-1).
\]
The terminal pieces have no literal collar. An insertion into an internal face of a collar can hide that collar until a later suppression. The terminal union does not specify the attachment faces, and the argument for uniqueness of the union does not give a unique binary order or a count of the possible reassemblies.

## An exact recurrence for unrooted collars

Take inputs $P,X$, opening their specified faces $F,G$. Let $b_P(F)$ be 1 if $F$ is one of the six internal face pairings of a collar of $P$, and 0 otherwise. Define $b_X(G)$ in the same way. Then
\[
 k(P\mathbin{\mathrm{join}}X)=1+k(P)+k(X)-b_P(F)-b_X(G).                 \tag{2}
\]
An input collar hit internally loses one of its six pairings. A collar hit on an external pairing or missed completely retains the prepared shore on the other side: its opposite exterior is modified by inserting a connected two-terminal ball. Its internal data stay intact and its exterior stays connected. This applies to the child side by reversal. Conversely any visible output collar other than the new one survives suppression of the latter by the preceding argument, and so comes from an input collar. The four cells of such a survivor keep all their internal pairings. This proves (2), including self-adjacent old receiving faces.

Define
\[
 U(z,y)=\sum_{T\ \mathrm{unflagged}}
    \frac{z^{|T|}y^{k(T)}}{|\operatorname{Aut}(T)|},\qquad A(z)=24zU_z(z,1).
\]
Exactly $6k(T)$ of the $2|T|$ physical faces are internal to a collar. Each face names 12 full flags by a choice of bank and corner order. Thus the input series for flagged openings with weight $y^{k-b}$ is $24\{zU_z+3(1-y)U_y\}$. Mark an output collar and use the four framings above with (2). This gives the formal identity
\[
                   U_y=144 z^4\{zU_z+3(1-y)U_y\}^2 .                     \tag{3}
\]
In particular $U_y(z,1)=z^4A(z)^2/4$, as required by (1). More generally let $u_j(z)=[w^j]U(z,1+w)$ and $L_j=z\partial_z-3j$. The unrooted binomial moments satisfy
\[
 (j+1)u_{j+1}=144z^4\sum_{i=0}^j(L_i u_i)(L_{j-i}u_{j-i}).
\]
The unmarked coefficients determine every moment. These identities do not determine whether their common unmarked sphere count has a finite exponential rate.
