# The full Catalan rate persists among long conjugates of a fixed pair

Use the [rigid five-block action](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md#one-full-wreath-image-with-rigid-fixed-pages) with input pages \(B=M=1\). Here one can take \(H=h+7\) for every \(h\). The padding puts one reversed 5-cycle and one adjacent transposition on the seven spare sites of \(M'\). Both are disjoint from the original \(h\) sites. Let \(a=D_{5H}\), let \(b=\widetilde M'\), and for a numerical input partner \(P\in S_h\) let \(v\) be the lifted padded partner. The pair \(a,b\) is fixed throughout this degree. Its centralizer is trivial, so the \(h!\) pairs \((vav^{-1},vbv^{-1})\) are all different.

The successful partners in this slice are exactly the \(\operatorname{Cat}_h\) noncrossing permutations on the \(D_h\) circle. The two endpoint cycle families give the one-vertex surface group of genus \((h+1-c(P)-c(P^{-1}D_h))/2\), and the two coincident extra pages repeat the first family. The padding and lift preserve this group.

Measure length in the fixed pair by counting occurrences of a power of \(b\) in an expression which may use arbitrary powers of \(a\) and \(b\). The exponents have no cost. For every \(1\le k\le h/24\), for all sufficiently large \(h\), at least
\[
              4^{\,h-6k}/h^{O(1)}
\]
successful conjugate pairs have the property that **every expression for \(vbv^{-1}\) requires at least \(kh/44\) powers of \(b\)**. In particular the number whose conjugate needs \(\Omega(h^2/\log h)\) such factors has \(h\)-th root tending to 4, the same as the complete successful list. Taking \(k\) a small fixed fraction of \(h\) gives exponentially many successful conjugates requiring quadratically many factors. Every conjugate does belong to \(\langle a,b\rangle\), since this is an index-two normal subgroup of the full wreath image.

## Cost on one fibre

On the numerical \(H\)-circle let \(\rho\) be cyclic distance, and set
\[
                 E(F)=\min_t\sum_s \rho(Fs,s+t).
\]
On any one starting fibre a power of \(a\) induces a cyclic translation to its target fibre. A power of \(b\) has the identity internal permutation except when the starting fibre is residue 0. There it induces a power of \(M'\). This moves five points inside an interval of length five, and two inside one adjacent pair. Its total cyclic displacement is at most \(5\cdot4+2=22\). Tracking a starting fibre through an expression with \(l\) powers of \(b\) thus gives \(E(F)\le22l\). Indeed move the translations to one end, leaving conjugates of the sparse steps by translations. Total displacement is invariant under translating the coordinates and is subadditive under composition, by the triangle inequality and reindexing the sum. Choose the remaining total translation in the definition of \(E\).

Put \(\bar P=P\oplus 1_7\). On the fibre of residue \(P_0(3)\), the restriction of \(vbv^{-1}\) to the outgoing fibre is \(\bar P^2\). The inverse partner from \(P_0(3)\) to 3 contributes \(\bar P\) because \(\epsilon_3=-1\). The middle \(M_0\)-step goes from 3 to 2 without a fibre change. The partner leaving 2 contributes \(\bar P\) again. It follows that every expression for \(vbv^{-1}\) has at least \(E(\bar P^2)/22\) such factors.

## Counting large displacements inside the exact sphere test

Let \(t=\lfloor h/2\rfloor\). Force \(k\) cycles on the triples
\[
             A_i=2i,\qquad B_i=2i+1,\qquad C_i=t+k-1-i
                  \qquad (0\le i<k),
\]
in reverse numerical cyclic order. The triples are nested, with their first two slots adjacent. Fix the last \(3k\) original sites. Independently choose any reverse-order noncrossing permutation on \([2k,t)\) and another on \([t+k,h-3k)\). The first interval is inside all the triples, and the second is outside all of them. No crossings occur. The two freely chosen intervals contain \(h-6k\) sites altogether, giving at least \(4^{h-6k}/h^{O(1)}\) different successful \(P\)'s by the Catalan formula.

In \(\bar P^2\) each triple has two arrows between the far slot \(C_i\) and one of its two near slots. Each has cyclic displacement at least \(h/4\) even on the padded circle. For any comparison translation by \(u\), the sum on all \(3k\) triple sites can drop by at most \(3k\rho(0,u)\). The \(3k\) forced fixed sites contribute exactly this much. Thus \(E(\bar P^2)\ge kh/2\), proving the factor bound. Choosing \(k=\lfloor h/(24+\log h)\rfloor\) gives the full-rate assertion. The argument concerns word expressions in powers of the two fixed permutations. The noncrossing partition itself still describes each of these partners in \(O(h)\) bits.

The [direct check](verify_long_wreath_conjugates.py) builds the conjugated permutation on all five fibres and independently minimizes displacement over every translation on the specified fibre. It tests nine noncrossing fillings of the two free intervals at each of \(h=48,97,240,384\).

The [universal long-conjugate construction](one-sparse-fixed-pair-for-all-long-sphere-conjugates.md) uses a fifth comparison to keep this same sparse generating pair while both original pages vary, and inserts the protected displacement into any given input without changing its group.
