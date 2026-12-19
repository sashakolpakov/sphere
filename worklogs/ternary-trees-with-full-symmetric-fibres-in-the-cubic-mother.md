# Ternary trees with full symmetric fibres in the cubic mother

Let $\Lambda=S_3*_{C_2}S_3$ with generators $r,s,t$ and return $p=rs$ as in the [cubic subgroup criterion](../cubic-peripheral-amalgam.md). Use right path products. Set
$$
        q=12l+10,\qquad
        C_l=\frac1{2l+1}\binom{3l}{l},\qquad l\ge1.
$$

**Theorem.** At index $6q$ there are at least $C_l$ passing conjugacy classes of subgroups of $\Lambda$ with distinct normal cores and the same permutation image up to relabelling. The action is imprimitive with six blocks. Its order as a permutation group is $96(q!/2)^6$. Over one fixed block the relative action is the natural $\mathfrak S_q$ and one specified relative return is full. Even the cycle types of all three relative returns are fixed. Thus full symmetric alternatives to the [normal cyclic case](normal-cyclic-full-return-in-the-cubic-mother.md) occur with exponential multiplicity.

## The subgroup and the exact tree test

Start at index six with
$$
            r=(0\,1\,2)(3\,5\,4),\quad
            s=(0\,1)(2\,4)(3\,5),\quad
            t=(0\,3)(1\,4)(2\,5).
$$
The quotient graph of the amalgam has one vertex for each factor and three edges $e_j$ indexed by $j\bmod 3$, corresponding to the $t$ pairs. Use $e_0$ in the spanning tree and read $e_1=a,e_2=b$ going from the $s,t$ factor to the $r,t$ factor. The stabilizer $D$ is free on $a,b$. A step of $p$ reads $e_i e_{ir}^{-1}$ on the dart $i$. Its singleton cycles $0,3$ and four-cycle $(1\,4\,5\,2)$ give the three words up to conjugacy
$$
                         a^{-1},\qquad b^{-1},\qquad
                         w=b^{-1}aba^{-1}ba.
$$

Write $A,B$ for the images of $a,b$ on $q$ letters. Suppose $w(A,B)$ is a full cycle. A lift passes if and only if the bipartite graph with the cycles of $A,B$ for vertices and one edge per letter is a tree. Indeed it is connected by transitivity. On a pass the [full return count](two-full-returns-in-imprimitive-actions-of-the-cubic-mother.md#what-one-full-return-forces) gives $c(A)+c(B)=q+1$, making it a tree. Conversely delete one arrow of each $A$ and $B$ cycle in the two-generator Schreier graph. It stays connected and has $q-1$ edges. It is therefore a spanning tree, and the omitted arrows give a free basis represented by the two families of returns. The test follows. Conversely oriented cyclic orders at the two colours recover $A,B$ up to simultaneous conjugacy from the ordered tree. In particular this entire full-$w$ sector has an exponential upper bound.

## A full cycle for every ordered ternary tree

Start with a rooted full ordered ternary tree with $l$ internal vertices. Take its internal vertices black, leaves white, and insert a bivalent white vertex on each black-black link. Attach its root through one more bivalent white vertex to a new black vertex of degree three, with its other two branches single white leaves. Mark the first of these two leaves. The ordered children follow the parent at each old black vertex in cyclic order. At the new black vertex use the cyclic order marked leaf, other leaf, root branch. The tree has $m=4l+3$ edges and rotations $A_0,B_0$ at white and black respectively. In particular $A_0^2=1$. Root decomposition gives the series $F=1+zF^3$ for the input trees, with coefficient $C_l$ by inversion.

Replace every edge by a path of three edges, relabelled $0_e,1_e,2_e$ from its black end. Extend the marked leaf by one more edge to a new black leaf. Let $A,B$ be the new white and black rotations. The degree is $q=3m+1$. Their cycle types are
$$
               A:\ 1^{2l+2}2^{5l+4},\qquad
               B:\ 1^1 2^{4l+3}3^1 4^l.
$$

Put $K=BA$. For any bipartite tree the product of its vertex rotations of the two colours is full, since deletion of a leaf simply bypasses its edge in that permutation. Thus $K$ and $K^3$ are full. The first return of $K^3$ on the $0_e$ is $B_0A_0$. Indeed for $f=eB_0$ other than the marked edge we have
$$
                     0_e\ \to\ 1_f\ \to\ 2_f\ \to\ 0_{f A_0}
$$
under $K$. This determines the first return except at one place and the remaining image is forced by bijectivity. Since $A$ is involutive,
$$
                            w(A,B)=B^{-2}K^3 .
$$
The first factor acts only on the $0_e$, where it is $B_0^{-2}$. Thus the first return of $w$ there is $B_0^{-1}A_0$, conjugate to $(B_0 A_0)^{-1}$ since $A_0$ is involutive. Every orbit meets those sites because $K^3$ was full and its arrows outside them are unchanged. This proves fullness of $w$ and hence the pass.

The unique black vertex of degree three is recognizable. Its arms terminating after four and three edges are the marked and ordinary leaf arms. The third arm first reaches a degree-four vertex at distance six. Every branch from a degree-four vertex away from that root either ends at distance three or reaches the next degree-four vertex at distance six. This recovers the exact ordered input. Thus the $C_l$ actions of $D$ are distinct up to simultaneous conjugacy.

## Symmetric generation and the six simultaneous projections

The permutation $B^4$ is a single three-cycle on the root edges $0_e$. Two of these sites are consecutive under $K^3$ by the ordinary unmarked leaf at the root. The supports of its conjugates by powers of $K^3$ therefore connect all sites. Three-cycles on connected triples generate the alternating group. For instance, start with one triple and adjoin overlapping triples. A new point with two old points gives all triples with that new point by conjugating and taking inverses. If a triple has two new points, first conjugate it to replace the old point by another old point. These two triples yield one with two old points and one new point, after which both new points can be added. The even degree makes $K$ odd, proving $\langle A,B\rangle=\mathfrak S_q$.

Let $N$ be the kernel of the degree-six action. The six projections of $N$ in the induced action are normal in copies of $\mathfrak S_q$, since the six block stabilizers are conjugate. The element $p^4\in N$ is trivial only over block $0$, has order three over block $3$, and order $q$ over each of the other four blocks. Conjugate it by the transitive base action. Every projection is nontrivial, hence contains $\mathfrak A_q$, and the six projection kernels are distinct. They remain distinct on $[N,N]$. Use a commutator $[p^4,h]$ with $h\in N$. It is trivial in the zero coordinate and can be made nontrivial individually in each of the other coordinates since the centralizer of $\mathfrak A_q$ is trivial. Conjugating these commutators suffices.

Thus $[N,N]$ maps onto $\mathfrak A_q^6$. For completeness, in a subdirect product of copies of a nonabelian simple group with pairwise distinct projection kernels, project to all but the last factor. This projection is full by induction. Its kernel in the last factor is normal, so is full or trivial. In the latter case the last projection factors through a homomorphism from the other factors. Their images commute and are normal, forcing it to factor through just one, contrary to distinctness.

The sign quotient is independent of the tree. Use coordinates in which $r,t$ have zero transport and $s$ has transport $e_i^{-1}e_{is}$ at $i$, for $e_0=1,e_1=A,e_2=B$ repeated modulo three. This realizes exactly the stated graph words by putting the sheet labels at the $r,t$ factor. The three generators on the signs and blocks are $r,t$ with zero signs and $s$ with signs $\delta_i+\delta_{is}$, where
$$
                           \delta=(0,l,l+1,0,l,l+1)\pmod2 .
$$
Closing these three permutations gives order $96$ in both parities. The base has order $24$ and the kernel on signs consists of $000000,101110,110101,011011$ by the [finite multiplication check](verify_ternary_symmetric_fibres.py). Taking the full preimage under the sign quotient gives the same group for every input of a given size.

Finally the kernel of the induced $\Lambda$ action recovers the relative action. In the quotient by that kernel the six simple factors of the image of $[N,N]$ are its minimal nontrivial normal subgroups as an abstract direct product. The unique one centralized by $p^4$ is at $0$. The kernel of the conjugation action of $D$ on that factor is exactly the kernel of its original degree-$q$ permutation action, by the trivial centralizer. This determines the action up to simultaneous conjugacy since automorphisms of $\mathfrak S_q$ are inner at $q\ge22$. Indeed transpositions are distinguished among involutions by their class size. For $k\ge2$ disjoint transpositions the ratio to the transposition class size is $(q-2)!/(2^{k-1}k!(q-2k)!)>1$ in this range (for $k\ge4$ use $q\ge2k$ and increase $k$ from four). Maximal families of $q-1$ pairwise noncommuting transpositions are the stars, recovering the points. This proves distinctness of the normal cores, and hence of the subgroups up to conjugacy.

In particular the full symmetric, nonnormal case has exponential growth already for the one fixed long return on this index-six base. The rate provided here is $\log(C_l)/q\to\log(27/4)/12$ in relative degree. The incidence-tree upper bound applies to this particular choice of the full return.
