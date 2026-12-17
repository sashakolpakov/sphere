# An exact native transversal in the symmetric conjugate sum

Use the [fixed marked pair](one-marked-sheet-and-one-conjugated-matching.md) on \(12n+1\) sheets. Write \(Y=(u,v)\), let \(e\) be the unique fixed point of \(v\), and let \(C=C_{S_{12n+1}}(Y)\). We compose functions right to left. A connector \(x\) fixes \(e\), and the named conjugate is \(Y^x=x^{-1}Yx\). A *native* connector is the flag table of an oriented tetrahedron face pairing followed by the prescribed single melon. Arbitrary vertex links are allowed at this stage.

**Every named conjugate supports at most one connected native connector.** Within any coset containing such a connector, it is the unique member with the following two ordinary symmetric-group conjugacy classes:
\[
            u^{-1}x:\ 3^1 2^{6n-1},\qquad
            v^{-1}x:\ 1^1 2^{6n}.
\]
For an arbitrary coset, add the rooted condition \((u^{-1}x)^2(e)\ne e\) and check transitivity to get a literal native test.

Indeed, delete \(e\) from the cycles of each permutation, putting bars over the restrictions. In the unmarked table \(\bar u\) is a perfect matching; \(\gamma=\bar u^{-1}\bar v\) has \(4n\) face triples. Deletion commutes with multiplication by a permutation fixing \(e\) on the right. Consequently the rooted condition puts \(e\) on the unique 3-cycle of \(u^{-1}x\), so \(z=\bar u^{-1}\bar x\) is a perfect matching. Also \(\gamma^{-1}z=\bar v^{-1}\bar x\) is a perfect matching. Hence \(z\gamma z=\gamma^{-1}\). The involution \(z\) must exchange distinct face triples since a fixed-point-free involution cannot preserve a three-element set. These data are exactly an oriented pairing of tetrahedron faces. Inserting the specified melon recovers the promoted table because \(x\) fixed \(e\).

If \(x'=c x\) with \(c\in C\), then \(c\) fixes the entire marked 13-component pointwise. This follows also from equivariance and its fixed point \(e\) in the transitive marked component. Thus \(x'\) fixes \(e\) and
\[
           (u^{-1}x')^2(e)=e
           \iff x'(u^{-1}e)=u(e)
           \iff x(u^{-1}e)=u(e).
\]
So the rooted condition is automatic throughout a coset containing a native connector.

To prove uniqueness, suppose \(x\) and \(x'\) both pass the two class tests in a coset with connected native \(x\). In the bare table, \(z'=\bar u^{-1}\bar x'=\bar c z\). The two involutions therefore give the identical \(w=z^{-1}\bar u z=z'^{-1}\bar u z'\). Both invert \(\gamma\) and interchange \(\bar u,w\), so they induce the same named conjugation on \(B=\langle\gamma,\bar u,w\rangle\). They agree at a flag mapping into the distinguished ordinary tetrahedron because \(\bar c\) fixes those twelve flags pointwise. The group \(B\) has index at most two in the transitive group \(\langle B,z\rangle\). Equality on that flag propagates to its entire \(B\)-orbit. If there is a second orbit, both involutions give the inverse of this same bijection on it. This proves literal equality, including possible competitors whose connectivity was not assumed.

## How many named conjugates survive the native test?

Put \(T_0=1\) and \(T_n=3^{2n}(4n-1)!!\) for \(n\ge1\). Each oriented pair of distinct face occurrences has three reversing phases. Thus \(T_n\) counts the native connectors on the named tetrahedra before the connectivity condition. Decomposition by the dual component of a specified tetrahedron gives
\[
 D_n=T_n-\sum_{k=1}^{n-1}\binom{n-1}{k-1}D_k T_{n-k}.
\]
The theorem identifies \(D_n\) with the **exact number of named conjugates** supporting a connected native connector among the \((12n)!/|C|\) candidates. In fact \(D_n/T_n=1-O(n^{-1})\). An isolated proper subset of \(k\le n/2\) tetrahedra has union bound
\[
   \binom nk \frac{\binom{2n}{2k}}{\binom{4n}{4k}}\le\binom nk^{-1}.
\]
Use \(\binom{4n}{4k}\ge\binom{2n}{2k}^2\) and \(\binom{2n}{2k}\ge\binom nk^2\). The sum over these \(k\) is \(O(1/n)\). Since \(|C|=12^{n-1}(n-1)!\), the surviving fraction of the named conjugate pool is
\[
               \frac{D_n |C|}{(12n)!}=n^{-9n} e^{O(n)}.
\]
The simultaneous relabellings by \(C\) act freely on this surviving set. Any relabelling stabilizing one of its conjugates fixes its unique native connector, and the transitive completed table has natural full symmetric image. Hence exactly \(D_n/|C|=n^n e^{O(n)}\) native classes survive before testing the filled group. Restricting to connected native inputs therefore leaves a relative factor \(n^{-n}e^{O(n)}\) as the target for an exponential sphere upper bound. The marked flag and orientation of a native sphere cost at most polynomially many classes per unmarked triangulation.

## All six class functions can agree on different actual groups

At degree 37 take the three-tetrahedron Regina isomorphism signatures `dLQbcbchxcb` and `dLQabccbcsw`. Their groups are respectively trivial and \(C_2\). With the same retained pair type, their ordered difference classes agree in the following table.

| Difference | Cycle type |
|---|---|
| \(u\) | \(2^{17}3\) |
| \(v\) | \(1\,3^{12}\) |
| \(x\) | \(1^5 8^4\) |
| \(u^{-1}v\) | \(3^{11}4\) |
| \(u^{-1}x\) | \(2^{17}3\) |
| \(v^{-1}x\) | \(1\,2^{18}\) |

There are such natural \(S_d\) examples at **every** \(d\ge37\). At black sheet 1 of each encoded signature, the cycles of \(x,u^{-1}x,v^{-1}x\) have lengths \(8,2,2\), respectively. Insert a new colour-3 melon on the edge of this sheet, using colour 2 as reference, and repeat there. Each insertion lengthens exactly these three cycles by one and adds a singleton to each of the other three differences. Removing the melons recovers the original filled group. The retained pair gains the same isolated singletons on both tables. The transitive full image at each degree follows by the original 3-cycle argument: \(u^2\) still gives the isolated 3-cycle, its conjugates connect the marked 13-component, and its normal-closure orbit there is preserved by each of \(u,v,x\) since \(x(e)=e\). Connectedness then forces that orbit to contain all sheets. The conjugate 3-cycles generate the alternating group, and \(u\) is odd.

It follows that every irreducible symmetric-group character, evaluated separately on every power of every one of the six differences, takes equal values on the two tables. The connected native injectivity statement concerns the joint named conjugate \(Y^x\), which is different for these two different native fillings at degree 37. [Literal permutation and group checks](verify_symmetric_native_conjugate_transversal.py)

## The mixed centralizer on a native fibre

Suppose a native connector \(x_N\) gives the named second conjugate \(w=x_N^{-1}v x_N\). Let \(V\) be the number of primal vertices of the bare triangulation and \(B\) the number of its vertex links whose triangle-adjacency multigraph is bipartite. Loops count as odd cycles. Then \(\langle v,w\rangle\) has exactly \(t=V+B\) orbits on the \(12n\) ordinary sheets and one singleton on the marked sheet. For the entire partial sphere sum with second conjugate \(w\),
\[
 \sum_{Y':\,(Y')_2=w} \Pr[\mathrm{sphere}\mid Y']
 \;\le\; \frac{K^{12n+1}}{12^{n-1}(n-1)!}\,
              t!\left(\frac{12n}{t}\right)^t .
\]
Here \(K\) is absolute. This includes all first conjugates and all connectors in their fibres. In particular every native one-vertex fibre has conditional sphere probability at most \(e^{O(n)}/(n-1)!\), as does their entire sum at a *single* such \(w\). The same estimate holds when \(V=O(n/\log(n+1))\). Summing over different named \(w\) still requires their number. [Planar-pair estimate (3)](return-cycle-tails-in-every-symmetric-conjugator-fibre.md)

Indeed \(b=v^{-1}x_N=f_1^{-1}f_3\) is an involution and \(w=bvb\). On bare flags the \(v\)-cycles are the triples of black flags at a given tetrahedron corner. The involution \(b\) crosses a face incident to that corner and interchanges the two intermediate ranks through the rank-one move. Contracting each \(v\)-triple therefore gives the disjoint triangle-adjacency multigraphs of the vertex links, with the \(b\)-pairs as their edges. Each link is connected by the definition of a primal vertex as an equivalence class of tetrahedron corners. A walk using an even number of \(b\) steps is a word in \(v,bvb\), since consecutive \(b\) steps separated by \(v^j\) give \((bvb)^j\). Thus the orbits on a connected link are precisely the even-walk classes. There are two for a bipartite dual and one whenever an odd closed walk exists. The colour-zero melon leaves the old colour-1,2,3 matchings untouched and gives each of them the same partner on the new sheet. It adds one fixed sheet to both \(v\) and \(b\).

A simultaneous centralizer element fixes that sheet, permutes the \(t\) ordinary orbits, and is determined on each orbit by the image of one point. For orbit sizes \(s_i\), its order is bounded by \(t!\prod_i s_i\le t!(12n/t)^t\). Substitution in (3) proves the estimate. The orbit calculation holds for arbitrary native vertex links. The checker compares it with independent bipartiteness tests on Regina's actual links for both the bare and the promoted tables, including a one-vertex sphere, the four-vertex double tetrahedron and a one-vertex ideal triangulation. [Verifier](verify_symmetric_native_conjugate_transversal.py)
