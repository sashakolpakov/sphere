# How many common-alphabet geodesic comparators a general matching needs

On $2n$ sites let $p$ be a perfect matching. Start with $W(p)$, and allow each additional bank to impose $W(\lambda^{-1}p)$ on the same letters, where $\lambda$ is any transposition-geodesic permutation for the numerical cycle. The choices of $\lambda$ can depend on the complete matching and on every previous choice. For all but an $e^{-c n}$ fraction of the $(2n-1)!!$ matchings, every one of these banks contributes at most
$$
                (\log 16+\varepsilon)\,n/\log n
$$
independent rational abelian relations modulo $W(p)$, for any fixed $\varepsilon>0$ and all sufficiently large $n$. Here $c>0$ can depend on $\varepsilon$. Consequently $o(\log n)$ such banks leave abelian rank $n-o(n)$ for this fraction of the inputs. To kill an arbitrary unknown matching with just these comparators requires at least $(1/\log16-o(1))\log n$ banks in the worst case. The conclusion concerns the [shared-alphabet comparisons](oppositely-oriented-coset-banks-with-two-seam-returns.md). A narrower factorial family can have substantially larger rank gains per bank.

## The actual rank of one return system

The pairs of $p$ give $n$ generators after $W(p)$, with the letters on the two ends of each pair equal to inverses. Take the ribbon map with vertex rotation $\lambda^{-1}$ on the specified, individually named darts and edge reversal $p$. Write $F=c(\lambda^{-1}p)$ and let $C$ be the number of orbits of $\langle\lambda,p\rangle$. The $F$ face words are exactly the added cycle words, with an arbitrary fixed orientation for each edge and the opposite sign on its other dart. Their abelianization is the incidence matrix of the dual graph: each column has one positive and one negative entry, possibly in the same row. Its rank is $F-C$ over the rationals, also over every prime field. Linear combinations from previous banks can only reduce the newly independent rank.

## Removing a dual forest

For every specified $\lambda$ and $1\le r\le n$, the number of matchings with $F-C\ge r$ is at most
$$
     {2n\choose 2r}(2n-2r-1)!!\operatorname{Cat}(r).
$$
Use $(-1)!!=1$. Select $r$ edges from a dual spanning forest. Record their $2r$ original darts as a subset of the globally named sites; pair the remaining darts arbitrarily. Deleting the selected edges one at a time merges two distinct incident faces, since contracting forest edges never makes an uncontracted forest edge into a loop. Vertices of the original rotation with no incident undeleted dart remain as isolated vertices with one face, retaining their ordered list of named corners.

The partial pairing and the specified vertex rotations determine the cyclic lists of unpaired slots in every resulting face. At each undeleted edge use the original rotation and skip the unpaired slots, retaining their order in that gap. At an isolated vertex use the original cyclic list. Restoring the forest only splits these faces. In each final deletion region the inserted edge-pairs are noncrossing with respect to its slot list: reverse the deletions, successively splitting the current cyclic list into the two intervals bounded by its restored pair. Thus at most a Catalan number of pairings is possible in each region. Concatenating the lists after choosing deterministic origins injects their combined choices into the noncrossing pairings of all $2r$ slots. This proves the estimate even if the original map was disconnected. One can select a deterministic dual forest for the coding argument, although overcounting with all eligible subsets gives the same bound.

## Uniformity over adaptive banks

The fraction in the fixed-$\lambda$ estimate simplifies to
$$
  {2n\choose 2r}\frac{(2n-2r-1)!!}{(2n-1)!!}\operatorname{Cat}(r)
       = \frac{2^r n!}{(n-r)!\,r!\,(r+1)!}
       \le \left(\frac{2e^2n}{r^2}\right)^r .
$$
There are $\operatorname{Cat}(2n)\le 16^n$ geodesic comparators: each is the permutation of a noncrossing partition with its cycles in the inherited cyclic order. Take $r=\lceil(\log16+\varepsilon)n/\log n\rceil$. The logarithm of the fixed-comparator probability bound is at most $-(\log16+\varepsilon)n+o(n)$. The union bound therefore controls all comparators simultaneously, including any sequence selected using the input. The argument also works for any advance catalogue of at most $\exp(Bn)$ vertex rotations, replacing $\log16$ by $B$.
