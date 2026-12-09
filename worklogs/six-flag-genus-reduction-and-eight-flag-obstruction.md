# A controlled six-flag reduction, and its eight-flag boundary

The [short-meridian note](short-cycle-primitive-meridians.md) already proves primitivity for native alpha curves with at most six intersections. The new points here are locality in the cut component, controlled construction of its remaining meridians, and an actual sphere-core inverse. This extends the [two/four-flag macrostep](a-macroscopic-genus-or-registration-drop-for-bounded-returns.md) but does not provide an iteration.

The upper agent independently checked the cycle-rank bound, the adjacent disk-slide construction and its cost, the residual-class and nonseparating-meridian arguments, and the whole-patch inverse. It also independently reran the fixed fourteen-tetrahedron certificate to exit zero with the stated sphere recognition, attaching word and signature.

## The local component through six flags

Retain one alpha circle with L<=6 flags in a contracted integral homology sphere chart. Its beta support has u names; let c_0,c_1 be the component counts of its two alternating matchings. Their union is connected. Its handlebody H has spine Lambda with cycle rank b=u-c_0-c_1+1. Since each matching has L/2 edges, c_i>=u-L/2, and c_i>=1. Thus b<=min(u-1,L-u+1)<=L/2<=3.

If a beta name occurs once, its Lambda edge is not a bridge: the attaching walk traverses it once. Choose a spanning tree omitting it. The complementary co-cores include a disk E meeting alpha once. Keep E fixed. At an intersection of another disk adjacent along alpha to the unique E intersection, slide that disk over E along the intervening arc, on the side cancelling the intersection. The band misses the other disk boundaries and every delta spot. Repeat at the next adjacent intersection. At most L-1<=5 ordinary slides leave every disk except E disjoint from alpha. Its two-handle cancels E, leaving a handlebody of genus b-1<=2.

The bands are parallel to alpha and miss all other alpha curves. If every old beta circle has length at most D, each final meridian uses its original boundary and at most five parallel copies of E. It therefore meets other alpha curves at most 6D times. At most two meridians remain, so 12D bounds their total intersections. A bounded number of marked flags and side bits, or a deterministic choice in the marked child, supplies the slides.

With no singleton, the mod-two cofactor rank condition excludes all-even multiplicity partitions. Up to six flags, only 3+3 remains. Each alternating matching connects the two beta names because their multiplicities are odd. Lambda has two parallel edges, so H is a solid torus. The signed column is a(e_A-e_B); a unit cofactor forces |a|=1. The simple attaching curve winds once in H and its two-handle gives a ball. No remaining meridian is needed.

## The sphere-core reduction

Suppose the input represents S3, all k alpha circles have length at most six, and every beta circle has length at most a fixed D>=2. Treat k<=2 as bounded terminal. Each alpha conflicts by beta support with at most 6(D-1) others. Select exactly r=ceil(k/(6D-5)) circles with disjoint supports; p=k-r>=2.

Each resulting native component is one of the pieces above or an isolated beta edge. After the selected attachments they are handlebodies of genus at most two. Their union along delta disks is a handlebody; the complement is the old alpha handlebody cut along the r selected disks. The actual sphere core has genus k-1-r and exactly k-r old alpha circles.

The native cut has total delta intersections T<=12p. In each positive-genus patch install two parallel copies of every meridian constructed above. They add O(D r) intersections and cut the patch into planar pieces. A whole surviving alpha inside it has nonzero residual homology by independence of the proper subset consisting of it and the retained columns, so it meets a meridian. Each meridian is nonseparating in the enlarged global beta handlebody and must meet the opposite complete disk system of this sphere splitting. The old interface rims meet alpha as before. Hence all region boundaries are mixed and the established planar cellular repair applies.

Supply complete capped children as rooted coloured maps of genus b<=3. Their dictionaries are exponential in their total size. Each marked child determines the disk system, bounded slides, parallel meridians, collar parity and repaired interface. A rooted isomorphism of the whole cellular patch identifies every boundary port, as in the existing whole-patch inverse. The core has O_D(N) flags and all other data and inverse ambiguity cost exp(O_D(N)). A sufficiently weighted N+lambda*k decreases in this step because k>=N/6. Output curve lengths need not satisfy the hypotheses again.

## A genuine eight-flag obstruction inside S3

The [fixed native verifier](verify_eight_flag_nonhandlebody_piece.py) gives a contracted 14-tetrahedron S3 with alpha lengths 8,2,4 and beta lengths 4,6,4. The selected word is B A B A B C A C, with alternating signs starting positive. Both native channels connect all three beta names, so its Lambda is the theta graph. Collapsing its spanning-tree edge A gives the attaching word B^3 C^-2. Thus the compressed component has group <B,C | B^3=C^2>.

Its abelianization is Z, but it has a nonabelian symmetric-group quotient: map B to a three-cycle and C to a transposition. It cannot be free, since a free group with this abelianization would be infinite cyclic. This component in an actual S3 is therefore not a handlebody, although its homology column (-1,3,-2) is primitive.

The complete signed matrix, with beta names A,B,C as rows, is

    [-1   0   1]
    [ 3  -1  -2]
    [-2   1   1].

Every reduced cofactor is a unit. After collapsing A the second alpha has word B^-1 C; together the first two relations force B=C=1. The verifier independently checks all native three-colour spheres, cofactors, attaching words, and Regina recognition of the whole triangulation as S3. Its signature is oLvwLLMPQQcbefklklmnnmknlmaaaaaaaaaaaaaaa.

This obstructs the blanket one-column handlebody argument at eight flags. It is not an obstruction to other simplifications or an exponential counting theorem: this same sphere has a two-flag curve. Primitive abelianization cannot replace geometric primitivity.

There is now an audited way past this particular obstruction: the [controlled longitude replacement](longitudinal-filling-of-eight-flag-row-pieces.md) substitutes a solid torus for the nonhandlebody piece while preserving the ambient sphere and the marked boundary. Its actual longitude and the original piece are priced from the full child diagram. Thus the one-step genus reduction extends through eight flags by replacement, although the statement that the original piece itself is a handlebody remains false.
