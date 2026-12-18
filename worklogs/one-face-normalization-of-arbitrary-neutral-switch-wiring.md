# Preserving arbitrary prescribed wiring on a single accessible clock

Let \(D\) be an even set of \(n\ge2\) sites, \(x\) a perfect matching, and \(\delta\) any permutation of \(D\). Regard the \(\delta\)-cycles as vertex rotations and the \(x\)-pairs as edges. Loops, parallel edges, disconnected components and vertices of any degree are permitted. Put \(t=x\delta^{-1}\), and let \(f=c(t)\).

There is a single full clock \(\widehat t=\widehat x\widehat\delta^{-1}\) with a perfect matching \(\widehat x\) and at least two \(\widehat\delta\)-cycles, on
\[
             \widehat n=n+2(f-1)+2\mathbf1_{\{c(\delta)=1\}}\le3n
\]
sites. Its old matching edges and the cyclic order of all old sites at their original vertices are unchanged. Every partial matching \(p\) on \(D\) extends injectively by fixing the new sites. It satisfies the planar side and ordered rank conditions of the [neutral-batch theorem](neutral-matching-batches-on-a-passing-strip-of-unbounded-genus.md) on the new clock if and only if it satisfies the same conditions on the old wiring, including when the old clock was disconnected. The [neutral access theorem](neutral-strip-access-to-arbitrary-matching-states.md) then places this exact normalized interface in a passing strip. Its access path depends only on the wiring and can be reused for every repeated choice of \(p\).

## Merging two clock cycles

Take darts \(c,d\) on distinct current \(t\)-cycles. Put \(a=\delta^{-1}c,\ b=\delta^{-1}d\). Insert fresh darts \(u,v\) in the respective \(\delta\)-corners \(a,c\) and \(b,d\), and add \(x(u)=v,\ x(v)=u\), preserving \(x\) on every old dart. The new clock replaces
\[
                c\longmapsto t(c),\qquad d\longmapsto t(d)
\]
by
\[
                c\longmapsto v\longmapsto t(d),\qquad
                d\longmapsto u\longmapsto t(c).
\]
All other old steps persist. This joins exactly those two cycles and creates no new \(\delta\)-vertex. The identity holds also when old \(\delta\)-cycles are singletons or two insertion sites are consecutive at the same vertex.

When the old ribbon graph is disconnected, first choose darts in two different components. Each new matching edge connects the two chosen components. Once connected, every further merger can be made with both darts at the same vertex, using a new private loop there. Otherwise, if every \(\delta\)-vertex met just one \(t\)-cycle, every \(t\)-cycle would be \(\delta\)-invariant. It would then also be \(x\)-invariant because \(x=t\delta\), contradicting connectedness unless there is already one face. After exactly \(f-1\) insertions the clock is full.

If there is only one \(\delta\)-vertex, add a leaf. Choose \(c=\delta(a)\), insert fresh \(u\) after \(a\) in that vertex, let the other fresh dart \(v\) be a singleton \(\delta\)-vertex, and pair \(u,v\) under \(x\). The new clock replaces \(c\to t(c)\) by \(c\to v\to u\to t(c)\). Thus the single clock stays full and the normalized graph now has the extra vertex required by neutral access. Since \(f\le n\), even this case costs at most \(3n\). The empty wiring has a single empty choice and contributes no entropy.

## What a batch sees

For an old \(p\) fixing all the new darts, the ribbon graph of its active bands on \(\delta\)-vertices retains exactly the old cyclic order of its endpoints. The inserted marked stubs and the optional isolated vertex preserve planarity componentwise. The graph of the same \(p\)-edges on \(x\)-pair vertices acquires only isolated vertices from the new \(x\)-pairs. Consequently the component-joining decision at every prefix of every ordering agrees on both graphs, giving the equivalence above. The coloured spanning-forest characterization is also unchanged on its active edges. [Order-free forest test](a-unique-coloured-spanning-forest-for-schreier-switches.md)

In particular the normalization charges only a constant multiple of the total number of prescribed switch ports, even if the local private pairings have high valence and many faces. It makes no assumption on how many settings actually pass the neutral test.
