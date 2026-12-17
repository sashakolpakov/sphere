# Three leaf visits per name in a full partner clock

Let \(s=(0\,1\,\ldots\,j-1)\) and choose permutations \(f,g\) on its transposition geodesic from the identity. The following construction transforms an ordinary registration \(p\in S_j\) into a [four-page table](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md) with a full partner. Its exact group on \(j\) generators \(x_i\) has three families:

* the positive cycle words of \(p\);
* the positive cycle words of \(pgf^{-1}\);
* one word \(\prod_{i\in C}x_i x_{f(i)}^{-1}\) for each oriented cycle \(C\) of \(U=pg^{-1}p^{-1}f\).

The table has \(4j\) sites, hence the native construction costs \(16j\) tetrahedra. At a fixed \(f\) the clock and numerical sites are fixed. Reading the four-page input recovers \(p,g\) by the formulas below. Each successful registration therefore costs only the existing polynomial reading multiplicity in the count of unmarked spheres.

## The two orders and their group

Use physical sites \(r_i,a_i,b_i,c_i\). Write down the following two cyclic lists by traversing \(i\) in the order \(s\):
\[
 D:\quad r_i,a_i,b_i,c_{f(i)},\qquad
 T^{-1}:\quad r_i,a_{p(i)},b_{p(i)},c_{pg(i)}.
\]
The first comparison page cycles the roots \(r_i\) by \(s\), swaps \(a_i,b_i\) for each index, and fixes the other sites. The second swaps \(b_i,c_i\) and fixes the others. Both pages are noncrossing in both displayed orders. The root polygon is drawn on the first page with each adjacent \(a,b\) pair in the corresponding boundary interval. On the second page the matching in the first circle is \(L_i\leftrightarrow R_{f^{-1}(i)}\) in the reduced cyclic order \(L_0,R_0,L_1,R_1,\ldots\). Its disk criterion is exactly that \(f\) be geodesic from the identity to \(s\). The second order uses \(g\) by the same calculation after removing \(p\) from its leaf labels.

For a full \(T\), its one positive relator lets one replace every letter by \(h_{T^{-1}i}^{-1}h_i\) for prefix products on the \(T\)-circle, with one origin set to the identity. A page noncrossing on \(T^{-1}\) lies on a shortest path that splits that circle at every step. Its cycle words equate precisely the prefixes in each page cycle, by the [split-only midpoint calculation](two-adaptive-geodesics-certify-every-permutation.md#a-block-with-two-different-splitting-runs). Thus the joint classes here are one common root and one leaf \(x_i\) for each triple \(a_i,b_i,c_i\). Use the common root as origin. A cycle of \(TD\) now reads the product of \(h_i h_{Di}^{-1}\) around the cycle, up to cyclic conjugation. This follows by moving the first prefix inverse to the end in the product of \(h_{T^{-1}i}^{-1}h_i\).

The permutation \(TD\) preserves each of the four types. On type \(r\) its index map is \(p^{-1}\) and its factor is \(x_i^{-1}\), so inverting the rows gives the first family. It fixes type \(a\) pointwise, where the factors cancel. On type \(b\) its index map is \(U\) with factor \(x_i x_{fi}^{-1}\). On type \(c\) it acts by \(pgf^{-1}\) with factor \(x_i\). These are all the returns. Given a numbered table, take the successor and third successor of each \(r_i\) in \(T^{-1}\). Their labels recover \(p(i)\) and \(pg(i)\).

## Which packets can be joined

Put \([i]=\operatorname{Orb}_{\langle f,g\rangle}(i)\). Substitution
\[
                  x_i=Z_{[p^{-1}i]}^{-1}Z_{[i]}
\]
annihilates every row. The first two families telescope since \(gf^{-1}\) fixes each class. In the difference family the factor becomes \(Z_{[p^{-1}i]}^{-1} Z_{[p^{-1}fi]}\), and \([p^{-1}Ui]=[p^{-1}fi]\). The image has free rank \(\#\operatorname{Orb}(f,g)-\#\operatorname{Orb}(f,g,p)\). Indeed the components of the graph on class names with edges \([p^{-1}i]\to[i]\) are the joint components after adding \(p\). Products along paths express the difference of any two vertex names in the same component, and the differences from one origin per component freely generate the image. In particular success forces \(p\) to preserve every joint \((f,g)\)-component.

For example let \(d=gf^{-1}\) and take \(p\) to be an involution reversing \(d\). The two positive families give \(x_{pi}=x_i^{-1}\) and \(x_{di}=x_i\). Individually reflected \(d\)-cycles contribute trivial roots: either \(p\) or \(pd\) has a fixed site there. A pair of exchanged \(d\)-cycles contributes one free root. If exactly one pair is exchanged, the quotient is cyclic of order the gcd of the sums of \(\epsilon_i-\epsilon_{fi}\) on the individual \(U\)-cycles; here \(\epsilon\) is \(+1,-1\) on the paired cycles and zero elsewhere, and order zero denotes the infinite cyclic group. Pairing a cycle of one \((f,g)\)-packet with a cycle of another forces this gcd to vanish by the preceding free quotient.

## Two long reflected cycles and one movable singleton per packet

Take \(j\) packets and three indices \((i,0),(i,1),(i,2)\) in each, in this numerical order. Let \(f\) advance the second coordinate cyclically in each packet. For \(g\) set
\[
 g(i,0)=(i-1,1),\qquad g(i,1)=(i,2),\qquad g(i,2)=(i+1,0).
\]
The cycles of \(f\) are triples of adjacent positions. Those of \(g\) are triples of adjacent positions straddling successive packet boundaries. Thus both pages qualify. The permutation \(d=gf^{-1}\) advances role 0, retreats on role 1, and fixes role 2. Put \(p(i,0)=(a-i,0)\), \(p(i,1)=(b-i,1)\), and \(p(i,2)=(Pi,2)\) for an arbitrary involution \(P\). Here all arithmetic on packet indices is modulo \(j\). The two long cycles die by reflection. Write \(J_1 i=a-1-i\) and \(J_2 i=b-i\). The remaining exact presentation has the cycle words
\[
                         W(P),\quad W(PJ_1),\quad W(PJ_2)
\]
on the packet variables. Indeed \(U=p f^{-1}(pd) f\) acts on roles 0, 1, 2 by \(J_a J_{b+1},\ J_2P,\ PJ_1\), respectively, where \(J_c i=c-i\). The first role contributes empty factors, the second inverse single letters, the third positive single letters. Inverting the second family's words reverses their cycle order.

The two reflection phases can differ by any prescribed shift, even one growing with the count of packets. At fixed phases \(P\) must preserve each \(\langle J_1,J_2\rangle\)-orbit. For its class notation \([i]\), use \(x_i=Z_{[Pi]}^{-1}Z_{[i]}\); all three families telescope. Thus the freedom to match equal-length rotation orbits between components does not yield sphere registrations in this template.

The [finite checker](verify_three_leaf_full_clock.py) compared all four literal role returns to these permutations, both noncrossing orders, the native binary nullity, and the component quotient on 5,463 inputs (exhaustive through four leaf names). It found 1,787 with zero binary homology; the group calculation above is independent of the homology check.
