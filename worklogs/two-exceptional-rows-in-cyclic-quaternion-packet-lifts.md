# Two exceptional rows in cyclic quaternion packet lifts

There is an exact correspondence between two families of full planar barbell readings. The first consists of degree-\(d\) readings whose hidden permutation has order three with one fixed point. The second consists of the three-role quaternion packet readings equipped with a named symmetry which cycles the roles and acts on their common addresses by the same \(q\), with \(q^3=1\). Here \(d>1\). The correspondence also describes the relation between the two **native groups**. Two marked rows suffice to recover the larger presentation from the smaller one after adjoining a cyclic role shift. One example gives a degree-21 reading with native group \(Q_8\times C_7\) and two noncommutative permutation groups of order 168. [Three-role packet equations](three-packet-transports-over-the-quaternion-barbell.md) · [Full-clock barbell height group](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md)

## The two reading spaces

Compose rightmost first. In packet coordinates write \(t_r=q^r t q^{-r}\) for the three hidden transports, with roles taken modulo three. Their visible permutations are \(w_r=t_r t_{r+1}^{-1}t_{r-1}^{-1}\). They satisfy \(w_r=q^r w q^{-r}\), where \(w=w_0\). Set \(a=t^{-1}q\). Direct multiplication gives
\[
              w=tq t^{-1}q t^{-1}q,\qquad
              \kappa=q^{-1}w=a^{-1}q a^2,\qquad
              w_2w_1w_0=\kappa^3.
\]
A full packet clock requires \(\kappa\) full and \(3\nmid d\). Planarity is \(3\delta(w)=d-1\), where \(\delta(v)=d-c(v)\). Write \(d=3m+1\). In \(\kappa=q^{-1}w\) the distance inequality gives \(\delta(q)\ge2m\). The opposite inequality follows from \(q^3=1\). Thus \(q\) has \(m\) triples and exactly one singleton, and \(\delta(q)+\delta(q\kappa)=d-1\). Equivalently \(q\) is reverse noncrossing in the \(\kappa\)-order.

On the smaller barbell take the clock \(\kappa\), transport \(T=a^{-1}\) and hidden reading \(Y=\kappa T\). Its registered permutation is precisely \(q=T^{-1}\kappa T^2\). It has a planar page by the preceding equality, and \(Y=TqT^{-1}\) has the same cycle profile as \(q\). Conversely, given any such small reading, put \(a=T^{-1}\), recover its \(q=T^{-1}YT\), and take \(t=qT\). The formulas reconstruct all three transports and reverse the calculation. Forgetting a symmetry on a role-labelled table costs at most \(d\) choices. Indeed \(q t_r q^{-1}=t_{r+1}\) determines \(q\) from one site image, because the \(t_r\) generate a transitive group containing the full packet clock. The material table has a bounded alphabet of role marks. [Linear-size native table and marked inverse](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md#direct-recovery-and-checks)

## The signed native relations

Let \(G\) be the group on the actual height letters \(h_{r,i}\) with rows \(h_{r-1,i}=h_{r,i}h_{r+1,t_ri}\). The simultaneous role and address shift is an automorphism of order dividing three. Adjoin its order-three operator \(c\), so \(c h_{r,i}c^{-1}=h_{r+1,q i}\). Writing \(u_i=h_{0,i}\), elimination of the other two role families gives
\[
        G\rtimes\langle c\rangle
          =\langle c,u_i\mid c^3=1,\ u_{q i}=c u_i c u_{T i}c\rangle.
\]
Indeed the role-zero row is \(c^{-1}u_{q i}c=u_i c u_{q^{-1}ti}c^{-1}\), and \(q^{-1}t=T\). Its \(c\)-translates supply all remaining rows.

Let \(e\) be the \(q\)-singleton. Read the \(\kappa\)-circle in linear order starting at \(\kappa e\) and ending at \(e\). Let \(L_i\) be the zero-based position modulo three. Then \(L_{\kappa i}=L_i+1\) except at \(e\), where the value stays zero. Likewise \(L_{qi}=L_i-1\) except at \(e\). To check the second fact, take the three positions of a triple in increasing order. The two open intervals between consecutive positions consist entirely of other complete triples by noncrossing and the choice of the last position for \(e\). The positions therefore have consecutive residues, in forward order, while \(q\) rotates backwards.

Set \(v_i=c^{L_i}u_i c^{1-L_{Ti}}\). The resulting presentation is
\[
    \left\langle c,v_i\ \middle|\ c^3=1,\quad
    v_{qi}=c^{[i=e]}v_i v_{Ti}c^{[i=a^2 e]}\right\rangle.       \tag{1}
\]
The initial exponent is \(L_{qi}+1-L_i\). The terminal exponent is \(1+L_{T^2i}-L_{Tqi}\), and \(Tq=\kappa T^2\) puts its only exception at \(T^2i=e\). The two marked addresses may coincide. Killing \(c\) gives exactly the smaller native height presentation. Thus finiteness upstairs requires finiteness of the original smaller group. The signed insertions in (1) retain information needed to test the converse.

## A noncommutative finite reading

Take \(\kappa=(0123456)\), \(Y=(1\,3\,4)(2\,6\,5)\). The visible \(q=(0\,2\,1)(3\,6\,5)\) fixes 4. The three physical packet transports are
\[
  (0\,5)(2\,3\,6\,4),\quad
  (1\,6\,5\,4)(2\,3),\quad
  (0\,5\,3\,4)(1\,6).
\]
Their three \(w\)'s are \((2\,6)(3\,4),(1\,5)(4\,6),(0\,3)(4\,5)\). Each triple generates a transitive group of order 168, as direct enumeration checks. The [verifier](verify_cyclic_quaternion_transports.py) checks both complete packet equations and the two marked positions at every planar reading with hidden singleton zero through degree ten. With Regina's `--regina` check, Tietze simplification of the 21 literal native relators at this displayed input gives
\[
                  \langle A,B\mid A^3 B A B, A^4 B^{-1} A^6 B^{-1}\rangle.
\]
Here \((AB)^2=A^{-2}\), so \(A^2\) commutes with \(A,AB\) and hence with \(B\). The other row gives \(B^2=A^{10}\). The first row now gives \(B A B^{-1}=A^{-13}\). Comparing conjugates of \(A^2\) gives \(A^{28}=1\). These identities bound the order by 56. For the matching quotient, send \(A\) to \((i,g)\) and \(B\) to \((j,g^5)\) for quaternion units \(i,j\) and a generator \(g\) of order seven. Both rows hold, and the images generate \(Q_8\times C_7\). The resulting sphere completion has a 56-sheet cover. [Finite-group sphere transfer](counting-finite-fillings-via-sphere-covers-of-the-barbell.md)

The construction compares finite-group counts in every admissible degree. The degree-seven computation certifies one finite order. For the sphere growth problem it suffices to exhibit a superexponential stock of distinguishable finite readings relative to their degree, allowing their group orders to grow arbitrarily. [Order-independent transfer for finite groups](sphere-growth-from-triangulations-with-finite-fundamental-group.md)
