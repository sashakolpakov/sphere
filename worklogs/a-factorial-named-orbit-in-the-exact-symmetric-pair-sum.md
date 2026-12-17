# A factorial named orbit in the exact symmetric sphere sum

Let (d=2m+1) with odd (m\ge3). There is a fixed planar retained pair (Y=(u,v)) with all four colours distinct for which at least (2^m m!) **named simultaneous conjugates** admit a full symmetric sphere completion. A subfamily of completions in these conjugator fibres contributes exactly (\binom m h) to the weighted sum, for any chosen (1\le h<m). Consequently a uniform exponential bound on the unweighted intersection already fails. The example also gives an exponential lower bound for the weighted sum when (h=\lfloor m/2\rfloor). [Exact conjugator-coset formula](a-two-colour-return-on-the-blocks-of-the-universal-mother.md)

On the sheets (0,\ldots,2m), let (u=(1\,2)(3\,4)\cdots(2m-1\,2m)). Choose (h) of these transpositions and let (v) be their product. The retained three-colour components lie on singletons and pairs and are planar. The remaining relabelling group has order

\[
       |C(Y)|=2^m h!(m-h)! .
\]

Let (x) run through the full cycles which, from 0, visit consecutively both elements of each (u)-pair in an arbitrary order of pairs and with either orientation inside each. There are (2^m m!) such cycles. For (x=(0\,1\,\ldots\,2m)) the product of (u) and (x^2ux^{-2}) is a three-cycle on (0,1,2). Its translates by (x) give the consecutive three-cycles, which generate (A_d). Since (m) is odd, (u) is odd. Conjugating by (C(u)) proves the same full (S_d) conclusion for every cycle in the packet.

In the actual stabilizer first choose the spanning path in the (x)-cycle, then fill its last edge by the first return (x^d). All (x)-edges now have weight one. At a fixed point of (u) its loop is killed by its one-step return. At a (u)-transposition ((i,j)) with (j=xi), the length-two (u)-return identifies the two directed edges as inverses. The (xu^{-1})-return at (j) has length one in this colour difference, because (xu^{-1}j=xi=j); its two-step word kills the (u)-edge. These returns dispose of every (u)-edge, and the identical argument for the selected subset disposes of every (v)-edge. Therefore the six-return group is trivial. The [sphere criterion for the actual group](fixed-closed-manifold-groups-in-the-six-return-count.md) applies, including the manifold links.

For these cycles (u'=x^{-1}ux) runs once through exactly the matchings for which (u,u') form a single alternating path on the sheets. In the standard order the path is (0,1,\ldots,2m), starting with the (u')-edge and next taking the (u)-edge. Conversely read the unique alternating path from the fixed point of (u). Closing its order into a cycle gives the required (x), and its consecutive pairs after the initial point are precisely the (u)-pairs. In particular distinct packet elements have distinct first conjugates, so their simultaneous conjugates of (Y) are distinct. In each fibre the one displayed conjugator contributes (1/|C(Y)|). This proves the claimed exact packet contribution. For (h=1) the witnessed fraction of the entire orbit of (Y) is

\[
     \frac{2^m m!\,|C(Y)|}{(2m+1)!}
       =\frac{4^m}{m(2m+1)\binom{2m}{m}}
       =\Theta(m^{-3/2}).
\]

Even one unlabelled successful triple in this packet contributes (2^m h!(m-h)!) distinct named conjugated pairs, by relabelling it through (C(Y)). The common centralizer of its (u,u') fixes the starting endpoint of the alternating path and hence every sheet. The number of named conjugates contributed by a single class can never exceed (\min(|C(Y)|,d!/|C(Y)|)\le\sqrt{d!}). For (h=1) the single-class construction reaches this ceiling within a factor (O(d^{5/4})).

## A uniform bound for the weighted sum over a planar retained pair

For every fixed (Y=(u,v)) and (d\ge3), the full symmetric *sphere* sum satisfies

\[
 f_1(Y)\le e^{O(d)}
     \frac{\min\{|C(u)|,|C(v)|,|C(uv^{-1})|\}}{|C(Y)|}.
\]

Indeed fix one retained difference (w), switch reference colour to one of its ends, and retain just (w) and the variable difference (z) to the new colour. For (w=u,v,uv^{-1}) these choices can respectively be made ((w,z)=(u,x),(v,x),(uv^{-1},xv^{-1})). Each successful triple has a planar three-colour restriction at these two permutations, component by component. The unlabelled planar-pair list has (e^{O(d)}) entries, also allowing disconnected maps. With the first coordinate named as the given (w), any one list entry has at most (|C(w)|) choices for its named second coordinate. Each determines (x). The centralizer (C(Y)) acts freely on full symmetric triples, giving the bound. In particular the weighted sum is exponential whenever this centralizer index is exponential. This includes (c(w)=O(d/\log d)) for any one of the three differences, by (|C(w)|=\prod_l l^{m_l}m_l!\le e^{O(d)}c(w)!). In the displayed matching family (C(u)/C(Y)) has index \(\binom m h\), in the sense that ([C(u):C(Y)]=\binom m h\); hence the whole weighted sum there is exponential despite the factorial named intersection.

## The complete mass on prime degrees with one selected edge

Take any odd prime (d=2m+1\ge5) and (h=1). For this section (m) may be even. The entire weighted sum, including all conjugators, is

\[
                  f_1(Y)=m\,\frac{2\,3^m(2m)!}{m!(m+2)!}.
\]

More generally let a retained (v) agree with (u) on selected cycles of (u) and be the identity on the others. Adding (v) leaves the orbit partition of (u,x) unchanged. On every selected cycle the single-step first returns of (uv^{-1}) identify each (v)-edge with the corresponding (u)-edge, with the sheet endpoints respected. On each unselected cycle the singleton (v)-returns dispose of all (v)-edges. The remaining (u,x,ux^{-1}) returns alone present the three-colour surface on its orbits. Consequently transitive tables with planar ((u,x)) have trivial six-return group. In the converse direction triviality gives a sphere and in particular a planar ((u,x)) vertex link. This proves equivalence of spherehood with connected planarity without asserting that an extra return preserves the group of an arbitrary positive-genus surface.

At prime degree transitivity gives primitivity. The conjugates of the distinguished transposition (v) form a nonempty invariant graph on the sheets. Its components are blocks, so it is connected, and transpositions on its edges generate (S_d). Thus every connected planar pair in the present count already meets the full symmetric condition. The same holds at (h=m-1) by using (uv^{-1}) as the distinguished transposition.

Read (u) as the edge involution on darts and (x) as vertex rotation. The face count is (c(xu)=c(ux^{-1})). The one (u)-fixed dart gives a leg. Delete it from its cyclic vertex order, marking the resulting corner. Its (x)-cycle had another dart by connectedness. Insert the leg in that corner for the inverse. This is the standard rooted orientable planar map on (m) edges, with the dart immediately preceding the marked corner as root. A root has trivial automorphism group, and the distinguished (v) records one of its (m) edges. Tutte's rooted map enumeration therefore gives the displayed formula, with loops and multiple edges included. Without the full symmetric restriction, for any odd degree and any nonempty proper selection of (h) pairs the same inverse gives exactly (\binom mh) times Tutte's number of rooted maps. [Tutte, *A Census of Planar Maps*](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/census-of-planar-maps/D50259FBBE9A2BF677D85B1A5A85B16E)

Direct enumeration over all named (x) at (d=5,7) gives respectively 72 and 2,592 connected planar completions. Dividing by the simultaneous centralizers gives 18 and 162, as in the formula.

## Computing the prime sum for any selected transposition

Let (d) be prime, let (u\in S_d) have any cycle type with at least one 2-cycle, and let (v) be exactly one such cycle. The preceding planarity and primitivity arguments apply without requiring the other cycles to be transpositions. The following finite formula reads the whole weighted sphere sum from the cycle type of (u).

For a permutation (y\in S_t), use coefficient extraction in the group algebra to define

\[
 A_y(z)=[y]\left(\sum_{s\in S_t}z^{c(s)}s\right)^2 .
\]

Let (J) be the set of cycles of (u). For (I\subset J), let (u_I) be the permutation on just the sheets of those cycles. Then

\[
 f_1(u,v)=\frac{1}{|C(u,v)|}[z^{d+2-c(u)}]
 \sum_{\mathcal B\text{ partition of }J}
     (-1)^{|\mathcal B|-1}(|\mathcal B|-1)!
     \prod_{I\in\mathcal B} A_{u_I}(z).
\]

Indeed the two-factor coefficient weights (x) by (z^{c(x)+c(ux^{-1})}). Requiring (x) to preserve each union of sheets in a partition of (J) makes the choices on the parts independent. Möbius inversion on the set of partitions retains precisely the transitive pairs. On those pairs the displayed degree is exactly the Euler condition for genus zero. The final division again uses the free action on full symmetric triples. If (m_l) counts the (l)-cycles of (u), the denominator is (\prod_l l^{m_l}m_l!/m_2), since the full centralizer acts transitively on the choices of the distinguished 2-cycle.

These polynomials require only character-table entries. For each ordinary irreducible character (\chi\) of (S_t) of degree (d_\chi), put

\[
 a_\chi(z)=\frac1{d_\chi}\sum_{K\ \text{conjugacy class}} |K|\chi(K)z^{c(K)}.
 \qquad A_y(z)=\frac1{t!}\sum_\chi d_\chi\chi(y^{-1})a_\chi(z)^2.
\]

The left expression is the scalar of the central group-algebra element on the irreducible representation by taking its trace. The coefficient of (y) in its square is the normalized regular trace after multiplication by (y^{-1}), giving the right expression. For checks beyond the rooted ordinary maps, direct enumeration of (x) gives weighted values (12,108,180,210) for retained cycle types ((2,3),(2,5),(2,2,3),(1,2,4)), respectively.

For one selected edge, the [divisor recursion on canonical blocks](the-full-symmetric-sphere-sum-with-one-marked-transposition.md) computes the full symmetric sum at every odd composite degree as well. The fraction lost to imprimitive images decays exponentially in the degree.
