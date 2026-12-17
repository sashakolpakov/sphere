# A signed numerical clock with two independent noncrossing comparisons

Fix an even number of slots \(n\), a numerical full cycle \(C\), and an arbitrary fixed-point-free involution \(\lambda\). Independently choose a noncrossing permutation \(S\) in the cyclic order \(C^{-1}\) and a noncrossing permutation \(T\) in the order \(C\), orienting each block in its stated order. Set
\[
             P=C\lambda,\qquad L=P^{-1}TP.
\]
Use letters \(x_i\) with \(x_{\lambda i}=x_i^{-1}\). Each cycle of \(P\) contributes the product of its letters in cycle order if its length is even and the square of this product if its length is odd. Each cycle of \(S L^{-1}\) contributes one more relation, the cyclic product of
\[
                              x_i x_{L^{-1}i}^{-1}.
\]
These are the complete defining relations for the order-two test of an actual plane-map edge pairing on \(16n\) darts. In particular, a stock with unbounded logarithmic count per slot and group \(C_2\) would give the requested lower bound for spheres. A single set of signed variables serves both families. [Edge-pairing transfer](pairing-the-edges-of-one-plane-map-in-the-universal-commutator-sum.md)

## Explicit pairing and verification of the relations

The two central vertex sets are \(U_i,V_i\). Their horizontal edges are \(e_i:U_i\to U_{Ci}\) and \(f_i:V_i\to V_{C^{-1}i}\). Insert two parallel rungs \(r_i,d_i\) from \(U_i\) to \(V_i\). Pair \(e_i\) with \(f_{Pi}\), matching the tails. Pair \(r_i\) with \(d_{Pi}\), swapping the ends. The rotations on the two central rails are respectively (outgoing, first rung, second rung, incoming) and (outgoing, second rung, first rung, incoming). This is a plane annular ladder.

Outside the two central rails add vertices \(B_i,B'_i\), material radial edges \(U_i B_i,V_i B'_i\), and exterior horizontals \(B_i\to B_{Si},B'_i\to B'_{Ti}\). In each old rail rotation the new radial edge lies between the incoming and outgoing horizontals on the exterior side. At every new vertex use (outgoing, incoming, radial). The polygons of each noncrossing partition draw disjointly in its exterior disk, with the radial edges attaching outward to the old rim. The two exterior disks have opposite induced numerical orders, explaining the two choices of cyclic direction. This also works for singleton loops and two-edge polygons. Pair the two radial edges indexed by \(i,Pi\), and the two new horizontal edges indexed by \(i,Pi\), preserving their ends.

For the group computation give the oriented \(h\)-edges Petrie labels with reverse equal to inverse, as in the [surface presentation](petrie-surfaces-and-pairings-on-a-tree-of-parallel-bundles.md). At \(U_i\) its outgoing and incoming horizontal germs lead respectively to \(V_{Pi}\) and \(V_{P^{-1}i}\), since \(C^{-1}PC^{-1}=P^{-1}\). The outgoing germ occurs in parallel to the first rung and exterior radial, and the incoming germ occurs in parallel to the second rung. The listed rotations give actual two-sided faces between consecutive parallel copies. Their digons set the first rung and radial to the outgoing signed letter \(x_i\), and the second rung to \(x_{C^{-1}i}\). The central rung pairing now says \(x_i=x_{C^{-1}Pi}^{-1}=x_{\lambda i}^{-1}\). The radial bonds identify the exterior outgoing letters with the very same \(x_i\), by the exterior parallel digons.

Removing these digons leaves two alternating degree-two graphs. On the central graph a step along the outgoing germ from \(U_i\), then backwards along an incoming germ, lands at \(U_{P^2i}\). Its word is \(x_i x_{C^{-1}P^2i}^{-1}=x_i x_{Pi}\). Each component bounds a disk on each side and provides this circuit word once up to inverse. For an even \(P\)-cycle, the two parity classes give identical cyclic full products. For an odd cycle the full product occurs twice in its one word. On the exterior graph the outgoing and incoming transports between the two shores are \(P\) and \(TPS^{-1}\). Its two-step return is \(SL^{-1}\), and the backwards incoming edge reads \(x_{S^{-1}(SL^{-1})i}^{-1}=x_{L^{-1}i}^{-1}\). These two degree-two graphs account for all the remaining faces. The rotations and digons thus give the presentation by literal generator substitutions.

The original charts for \((S,T)\) have exponential inventory. After the eight families of edges and one clock origin are marked, the positive orientation of the central clock gives all slot names. The rail pairing reads \(P\) and hence \(\lambda\). Alternatively, at fixed named \((C,S,T)\) the edge-pairing test has the polynomial inverse bound proved in the transfer. Consequently the choice of the two noncrossing permutations cannot itself provide the required growth.

## What the unmodified quartic stock gives

Before adding the exterior polygons and radial bonds, only the first family of relations occurs. When all \(P\)-cycles have even length, this is exactly the fundamental group of the closed orientable map with vertex rotations \(P\), edge reversal \(\lambda\), and unique face \(P\lambda=C\). Its dual has one vertex and its face boundaries are precisely the displayed products. In particular both parity classes of each quartic cycle supply the same surface relation. Taking \(P\) quartic does give two four-site central components per cycle with enough raw relators by number. The duplicate parity words explain their deficit in the group.

One can also compute what the two exterior numerical links of that central chart remember. On the outgoing top horizontal darts the permutations \(Ac,AhA^{-1}h\) restrict to \(C,P^2\). On the outgoing bottom darts they restrict to \(C^{-1},P^{-2}\), directly by following the two central rotations above. At either end one recovers \(C,P^2\) with its named colours. The involution law on \(C^{-1}P\) gives
\[
                       PC^{-1}P^{-1}=C(P^2)^{-1}.
\]
Since \(C\) is transitive, one specified dart image determines \(P\) at every other dart. Thus choosing square roots inside this unchanged product chart cannot create factorially many registrations over one fixed end.

## Singleton comparisons

The exterior words may also be written with \(D=C^{-1}TC\) as a first return of \(S\lambda D^{-1}\lambda\), with per-step word \(x_i x_{D^{-1}\lambda i}\). For instance \(S=L\) makes all rows the direct equalities \(x_i=x_{Si}\). Suppose the subgroup generated by \(S,\lambda\) is transitive, so these identifications and the signed mate law alone leave at most one cyclic generator. The additional identity \(\lambda S\lambda=D\) gives a short inverse. Indeed \(\langle S,D\rangle\) is normal of index at most two in \(\langle S,\lambda\rangle\), and conjugation by \(\lambda\) exchanges its two named generators. Once the image of one slot in each of the at most two orbits is specified, all of \(\lambda\) follows. There are only exponentially many such registrations, since the independently named noncrossing permutations and those two images have exponential inventory. The general non-singleton rows need no such conjugacy.

[Verifier of the literal rotations, signed Tietze identifications, remaining cyclic words and numerical links](verify_signed_edge_pairing_clock_layer.py)
