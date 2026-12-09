# Two mixed controllers reduce the conjugator, but do not yet cap the record

For the P=id compression-body source, fix a d-cycle Q and let R vary over the d-cycles. A conjugator σ with R=σQσ⁻¹ can always be encoded by two involutions with a forest transposition graph. This is an exact algebraic simplification of a possible mixed-ramification cap. It does not supply the required relative cap geometry.

## Two involutions and an explicit forest

On each cycle σ=(a_0,...,a_(k-1)), define

    S(a_i)=a_(-i),       T(a_i)=a_(-i-1),

with subscripts modulo k. Then ST=σ. S and T are involutions. Their transposition graph is connected on this cycle because ST acts transitively, has maximum degree two, and has exactly k−1 edges. It is therefore a path. Over all cycles the graph is a forest with d−c(σ) edges. In particular

    c(S)+c(T)=d+c(σ).

Both controller monodromies have mixed ramification indices one and two, and only two named controller types are needed. Together with a physically retained Q-frame they algebraically recover the conjugate R. Writing a conjugate meridian using a different access path alone would not retain this frame or produce a new tangle.

## The transparent unlink model has exactly the missing handles

Take the degree-d branched cover of a three-component unlink with meridian permutations Q,S,T. Q is transitive, so the cover is connected. Its underlying manifold is

    #^(d−c(σ)) (S²×S¹).

Here is a direct calculation that also identifies why this is not a sphere cap. Split the unlink into three branch balls and the complementary three-punctured sphere. The latter has d lifted copies. For a component with monodromy M, its branch ball lifts to c(M) punctured spheres, with d boundary spheres in total. The gluing graph therefore has d+c(Q)+c(S)+c(T) vertices and 3d edges, and is connected. Its first Betti number is

    2d+1−c(Q)−c(S)−c(T)=d−c(σ).

Gluing punctured spheres along this graph gives exactly the displayed connected sum. This statement concerns the transparent unlink cover itself. It does not assert that a cut sphere in that model already has the required Q/R four-ended tangle registration.

## Spherical trivalent controller junctions reimpose noncrossing

At a trivalent branch point with local meridians Q,S,(QS)⁻¹, Q a full cycle and S an involution, the lifted vertex link is connected. Its Euler characteristic is

    1+c(S)+c(QS)−d.

It is a sphere precisely when c(S)+c(QS)=d+1, or equivalently S lies on the transposition geodesic from identity to Q. Thus S is a noncrossing partial matching in the Q order. There are at most 3^d such choices. A fixed number of controller stages of this type, with their current full-cycle frames determined by the preceding stages, therefore supplies only exponentially many choices. Allowing a generic reflection factor at such a junction introduces positive-genus links.

## The actual remaining geometric task

The forest factorization gives an explicit stock of d−c(σ) handles to remove. It does not give their simultaneous cancelling curves in a fixed relative cap. Each transposition has two actual sheet feet in the existing Q-ball; connecting these feet while keeping the boundary identification requires registered corridors. The abstract forest does not price those corridors. Likewise, a fixed-degree simple branched representation of a handlebody must retain the correspondence of all its branch endpoints; the representation theorem alone cannot discard that boundary data.

A positive construction would supply a linked mixed-controller tangle or another relative cap that cancels this handle stock at subentropy cost, while retaining the original P=id truncated record. None is claimed here. The [compression-body source](the-planar-branch-graph-and-its-compression-body-covers.md) and its factorial inverse remain valid independently of this unfinished cap.
