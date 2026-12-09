# Sphere counts before and after splitting all two-edge cuts

Let \(s_n\) count the connected bipartite, four-edge-coloured graphs on \(n\) black and \(n\) white chambers representing \(S^3\), with distinguished black chamber and named colours. Let \(b_n\) count those whose dual graph has no two-edge cut. Parallel edges count with multiplicity. The two-chamber sphere is an atom, with \(b_1=1\). Set
\[
 S(x)=1+\sum_{n\ge1}s_n x^n,\qquad B(t)=\sum_{n\ge1}b_n t^n .
\]
There is an exact identity of ordinary formal power series
\[
                         S(x)=1+B\bigl(xS(x)^4\bigr).                 \tag{1}
\]
All four face colours participate. An uncoloured table with \(2n\) tetrahedra has at most \(48n\) readings, from a propagated colour assignment, choice of shore and black root.

## Physical cuts and canonical reconstruction

Each colour is a perfect matching. For a subset of chambers, the number of cut edges of one colour directed out of black minus those directed out of white equals the black-minus-white size of the subset, independently of colour. The graph has no bridges, since each edge belongs to an alternating two-colour circuit. In a two-edge cut both crossing edges therefore have the same colour \(c\) and opposite directions.

The two cut triangles share all three boundary edges. For each other colour \(d\), the alternating \(c,d\) circuit through the first crossing must return across the only remaining crossing. This identifies the corresponding one of the three boundary edges. The three corner colours are distinct, so the two parameter triangles form an embedded two-sphere. Its sides are the two components of the cut graph. In \(S^3\) the sides cap to spheres by PL Schoenflies. The cap in the face table pairs the two exposed triangles on that side. This is inverse to slitting a closed manifold along an embedded triangular disk, which opens a ball whose boundary is the doubled disk. In particular joining two spheres by cross-splicing one \(c\)-edge from each gives a sphere.

Partition vertices of the dual graph into classes that cannot be separated by a two-edge cut. Contracting the three-edge-connected components of a bridgeless graph gives a cactus after discarding internal loops, allowing a cycle made of two parallel edges. Let \(V_0\) be the class of the black root. Every component outside \(V_0\) touches it in exactly two edges, the two ends of one cactus cycle at \(V_0\). In a nontrivial contraction \(V_0\) cannot be a singleton: its four incident edges would split into pairs of the same colour, impossible at one chamber. Each component outside the root class has a black chamber at its outgoing \(c\)-attachment and a white chamber at the other end. Close the two external edges by the same-colour splice on both sides, rooting the detached sphere at that black chamber. Closing every component gives a rooted sphere on \(V_0\). It has no two-edge cut. Such a cut would extend to one in the initial graph by putting each detached component on the common side of its attachment ends, or on either side if those ends straddle the cut. This would separate two members of \(V_0\). [Cactus representation of cut pairs](https://algo.uni-rostock.de/storages/uni-rostock/Alle_IEF/Inf_ALGO/Publications/Mehlhorn2017.pdf#page=16)

Conversely take a rooted atom on \(n\) black sites. Independently at each of the \(4n\) edges insert nothing or a whole rooted sphere. For an edge of colour \(c\), cut that edge and the outgoing \(c\)-edge of the child's black root and cross-splice. Cutting the child's root edge leaves its graph connected, including when that edge belonged to an earlier splice. Every pair of vertices of the original atom still has three edge-disjoint paths, by substituting disjoint detours for the used edges. Each child's entire vertex set lies beyond its own two-edge cut. Thus the root class recovers the old atom and the outside components recover the whole rooted children. An automorphism of a connected edge-coloured graph fixing a chamber fixes the end of every walk with prescribed colours, hence is the identity. This proves (1) without symmetry factors.

## An amplification criterion

Write \(\rho,\rho_B\) for the radii of \(S,B\), with \(\rho_B=\infty\) allowed. Unbounded logarithmic count per tetrahedron is equivalent to \(\rho=0\) in this four-colour model by the general sphere encoding. It is also equivalent to \(\rho_B=0\). If \(B\) has positive radius the analytic implicit-function theorem at \((x,S)=(0,1)\) gives \(S\) positive radius, and \(s_n\ge b_n\) gives the converse. [Transfer between native and unrestricted sphere counts](cubic-plane-edge-triples-and-the-sphere-group.md#the-counting-consequence)

Suppose instead that \(\rho>0\). Then \(S(x)\ge1+xS(x)^4\) bounds the increasing \(S(x)\) as \(x\uparrow\rho\). The radius is finite since \(s_n\ge1\) for every \(n\). Set \(S_0=S(\rho)>1\). Positivity in (1) gives
\[
 \rho_B\ \ge\ \rho S_0^4\ >\rho .
\]
In terms of the limsup exponential rates per black chamber, \(\lambda=1/\rho\) and \(\mu=1/\rho_B\), this reads \(\mu\le\lambda/S_0^4\). The finite-rate hypothesis forces a strict growth gap between all sphere graphs and the graphs with no two-edge cuts.

It would therefore be enough to recode rooted sphere tables on \(n\) black chambers into rooted atoms on at most \(n+o(n)\) black chambers, with \(\exp(o(n))\) preimages per output. It suffices to do so on a subfamily attaining the total limsup rate under the finite-rate hypothesis. Such a map would imply \(\lambda\le\mu\) by summing the atom counts up to the target size (there are arbitrarily large atoms, so \(\mu\ge1\)). This contradicts the strict gap. More generally, for size \(\alpha n+o(n)\) and fibre at most \(\exp(\delta n+o(n))\), a necessary condition under the finite-rate hypothesis is
\[
                    \delta+(\alpha-1)\log\lambda\ \ge\ 4\alpha\log S_0 .
\]
The inequality charges both additional tetrahedra and information lost by forgetting the input. The near-size-preserving recoding remains open.

## Which inputs could close the gap

Give each atom a marker \(u\). The recursive decomposition gives \(S(x,u)=1+uB(xS(x,u)^4)\). Set \(T=x(1+uB(T))^4\). Lagrange inversion and differentiation of \((1+uB(t))^{4n+1}\) give, for \(n,k\ge1\),
\[
 [x^n u^k]S(x,u)=\frac{\binom{4n+1}{k}}{4n+1}[t^n]B(t)^k.
\]
For \(0<t<\rho_B\), the last coefficient is bounded by \(t^{-n}B(t)^k\). Uniformly for \(k=o(n)\), both the binomial factor and \(B(t)^k\) contribute at most \(\exp(o(n))\). Taking \(t\uparrow\rho_B\) shows that the subfamily with sublinear atom count has rate at most \(\mu\). In the finite-rate case, choosing one \(t\) strictly between the two radii shows that even \(k\le\varepsilon n\) gives a rate strictly below \(\lambda\) for some fixed \(\varepsilon>0\). Any full-rate recoding must therefore handle a positive density of components.

The [Regina enumeration](verify_all_colour_sphere_atom_series.py) independently tests sphere recognition and the absence of a two-edge cut. For \(n=1,2,3,4,5\), the full rooted sphere counts are \(1,7,79,1165,20542\) and the full atom counts are \(1,3,21,257,4053\). Substitution into (1) gives the same sphere counts at every size. These are counts with named colours and a black root on \(2n\) tetrahedra.

## The cost of forgetting an entire family of decorations

There is a weaker recoding target that permits arbitrarily many lost slit positions. Assume the full sphere series has positive radius \(\rho\). Let \(D\) be any proper substock of the atoms, with \(0\le D\le B\) coefficientwise and at least one strict inequality. Write \(W=1+D(xW^4)\) for its rooted closure. Then
\[
                  W(\rho)<S_0,\qquad \operatorname{rad}(W)>\rho .
\]
The first inequality follows from coefficientwise domination with a strict positive coefficient. For \(x<\rho\), differentiating the full equation gives \(4x S(x)^3 B'(xS(x)^4)<1\). The argument \(y=\rho W(\rho)^4\) lies strictly inside the radius of \(B\). At \(\rho\), the partial derivative for the equation of \(W\) is at most \((W(\rho)/S_0)^3<1\), by coefficientwise comparison of the derivatives at the two arguments and passage to the limit from below. Analytic implicit continuation and positivity prove the radius assertion, including the case of the empty stock.

Suppose a near-full-rate set of size-\(n\) inputs can be described by one output sphere atom of size \(m\le n\) and a forest of \(4m\) ordered \(D\)-decorations of total size \(n-m\), with at most \(\exp(o(n))\) original rooted inputs per full description. Empty decorations are allowed at all sites. The candidate-description series is bounded coefficientwise by
\[
                            B(xW(x)^4).
\]
At \(x=\rho\) the inner argument is strictly less than \(\rho_B\), and \(W\) is analytic past \(\rho\). This composition has radius strictly larger than \(\rho\), contradicting full exponential rate, even after the subexponential multiplicity. The result also holds with a sublinear size error by summing across the corresponding size window. Consequently this weaker recoding would force superexponential sphere growth.

In particular one may forget entire melonic subtrees and all their positions, provided they can be attached to the \(4m\) actual output slots in the inverse description and the other information meets the multiplicity budget. Take \(D(t)=t\), so \(W=1+xW^4\). The binomial loss from placing sparse melons, and even the loss from erasing whole nested melon trees, are automatically within this quantitative budget. A construction that registers the remaining attachments is still required. More generally the allowed error family may contain *every* atom type except one fixed rooted type.

There is also an atom-pattern consequence for the canonical rooted decomposition. Fix one rooted, colour-named atom type of size \(j\). Mark its occurrences by \(u\), put \(D_u=B-(1-u)t^j\), and \(W_u=1+D_u(xW_u^4)\). At any fixed \(0<u<1\) the same strict analytic argument yields \(\operatorname{rad}(W_u)>\rho\). Choose \(x_1\) strictly between the two radii. The number of size-\(n\) inputs with at most \(\varepsilon n\) occurrences is bounded by \(W_u(x_1)x_1^{-n}u^{-\varepsilon n}\). For sufficiently small \(\varepsilon>0\), this has growth rate strictly below \(1/\rho\). Thus, conditional on finite growth, each fixed atom type occurs with positive linear frequency outside a family of strictly smaller exponential rate. The frequency bound is type-dependent.

## Independent words review

The canonical reconstruction, formal identity and the final forest/pattern arguments pass. In the strict-substock argument, coefficientwise strictness gives W(rho)<S0 even when the removed type is arbitrarily large. The argument y=rho W(rho)^4 is strictly inside rho_B. Passing to the full-series derivative bound at the endpoint shows that the restricted implicit derivative is at most (W(rho)/S0)^3<1. Positivity and analytic continuation then give a genuinely larger radius, not merely convergence at rho.

The candidate series B(xW^4) counts the stated atom plus all of its ordered decoration positions. It is analytic beyond rho because both its inner series and its strictly interior argument have a margin. A uniform subexponential multiplicity and a sublinear size window preserve that strict rate loss. This does not assert that arbitrary erased data can be assigned to those slots: the actual forest registration remains a hypothesis. The same proof applies to the nonnegative fractional stock D_u, and the inequality u^k>=u^(epsilon n) for k<=epsilon n gives the claimed pattern bound. The positive frequency is allowed to depend on the chosen rooted atom type.
