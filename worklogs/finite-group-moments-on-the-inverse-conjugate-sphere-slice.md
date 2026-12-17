# Finite-group moments after fixing the second conjugate to its inverse

The [inverse-conjugate reduction](the-inverse-conjugate-slice-contains-every-sphere.md) contains ordinary face pairs and individually folded faces. The following coefficient formula counts homomorphisms of the actual residual groups on the entire slice. Fix a finite group \(G\) of order \(q\) and a positive integer \(s\). For fixed parameters it takes polynomially many arithmetic operations in the number \(n\) of source tetrahedra. The constants depend on both parameters.

Work on the bare \(12n\) sheets, with named tetrahedra and one fixed local chart per tetrahedron. Let \(u_0\) pair the two flag occurrences of each tetrahedron edge, and let \(v_0\) cycle its face triples. For a connected planar connector \(x\) write \(Q_x\) for its actual first-return group and \(c_x=C(u_0x)\). On one tetrahedron choose \(a_i\in [s]\times G\) at each of its twelve sites. Read each face as the cyclic triple of ordered pairs \((a_i,a_{u_0i})\), in its \(v_0\)-order. Its type \(\tau\) is its orbit under cyclic rotation and simultaneous right multiplication of all group entries. Define \(\tau^*\) by reversing the order and interchanging the two entries at every site. Let \(k_\tau\) be the stabilizer size of a representative under rotations and right multiplications. Let \(b_\tau\) count the reflections of its three cyclic positions that, together with interchanging both entries, take the representative to itself with identity group transport. Both numbers are independent of the representative.

Let \(F\) sum the monomial in the four face types over the \((sq)^{12}\) tetrahedron states. For an inventory \(T=(m_\tau)\) of \(4n\) faces define \(W(T)\) by the following factors.

* For each unordered dual pair \(\tau\ne\tau^*\) the two multiplicities must agree. Otherwise the factor is zero. With common multiplicity \(m\) it is \(m!\,k_\tau^m\).
* For a self-dual type of multiplicity \(m\) the factor is
\[
 \sum_{j=0}^{\lfloor m/2\rfloor}\frac{m!}{(m-2j)!\,2^jj!}\;k_\tau^j b_\tau^{m-2j}.
\]
Each matched pair permits exactly \(k_\tau\) reversing phases with their compatible group transports. A fold requires identity transport, giving \(b_\tau\) choices.

Put \(B_n=\sum_T [X^T]F^n\,W(T)\), with \(B_0=1\). Then
\[
 n![z^n]\log\!\left(\sum_{j\ge0} B_j z^j/j!\right)=q^{n-1}\sum_{x\ {\rm connected}}(sq)^{c_x}|\operatorname{Hom}(Q_x,G)|. \tag{1}
\]
Give each oriented pair of faces a transport \(g\), its inverse in reverse, and each fold the identity. Across a pair matching \(i\) to \(j=x(i)\), compatibility requires \(a_{u_0j}=a_i g\) and \(a_j=a_{u_0i}g\), with tags preserved. Equivalently heights propagate by the transport around the cycles of \(u_0x\). There are \((sq)^{c_x}\) choices of tags and starting heights if every cycle product is one, zero otherwise. The [graph presentation](the-inverse-conjugate-slice-contains-every-sphere.md#the-remaining-test-on-a-graph-including-invariant-triples) shows that a connected candidate has \(q^{n-1}|\operatorname{Hom}(Q_x,G)|\) flat transport assignments, by setting a spanning tree to the identity with its basepoint fixed. Disconnected components have independent assignments, giving the logarithm. The number of face types is fixed for fixed \(G,s\); raising \(F\) to the \(n\)-th power and summing over all inventories uses polynomially many operations.

Varying \(s\) separates the \(c_x\) values by polynomial interpolation. Using \(G=D^j\) at successive integers \(j\) gives power moments of \(|\operatorname{Hom}(Q_x,D)|\) at each cycle count. Its finite histogram is determined since this integer is at most \(|D|^{n+1}\). The fixed-parameter running time does not apply uniformly to those varying tests. This formula treats individually folded faces on the universal inverse slice. A [different inventory](finite-group-face-inventories-for-the-one-shore-count.md) treats registrations between two tetrahedral shores.

At one source tetrahedron the values of \(B_1\) for \((s,G)=(1,1),(2,1),(1,C_2)\) are 270, 3,240 and 3,576. The [verifier](verify_inverse_slice_face_inventory.py) compares each inventory with an independent sum over all 270 planar connectors and their flat transports. It also checks the phase and transport multiplicity on all dual readings of a noncommuting \(S_3\)-valued example.
