# Planarity and registered heights for every bipartite spacer pairing

In the [reversed spacer table](reversed-spacer-columns-and-the-sign-of-a-paired-state.md), use \(m=2h\) numerical columns. Pair column \(i<h\) with column \(j=h+p(i)\), where \(p\) is any permutation of \(0,\ldots,h-1\). Write \(\tau\) for the resulting involution. Set \(s_i=g_{i+1},t_i=g_{m+i+1}\), with spacer subscripts taken modulo \(2m\). The cyclic order of the four spacer banks is \(s_L,s_R,t_L,t_R\), each in ascending numerical order. On the real phases 1,2 set \(D=M^{-1}\); fix \(A_i^0\), and use all four-cycles
\[
             (Q_i^0,R_{\tau i}^0,t_i,s_{\tau i}).
\]
These definitions give \(D^2=MK^{-1}F\). Use the table phases \(A_{\rm tab}=DM^{-1}, B=1\). At square 1 exchange slots 2,3 at both \(s_i\) and \(R_{\tau i}^0\) for each left \(i\). This is exactly the stock used by the [native winding argument](the-native-winding-after-two-spacer-square-switches.md); guards can be imposed afterwards.

**Theorem.** For every \(p\) the two cut pole maps are planar with one exposed face per component, and their two port returns are jointly planar. A common cyclic port completion can be chosen so that both completed poles, with all old ports identified across them, are isomorphic to those for \(p=1\). This statement concerns a pair of pole maps, with dart identities across poles required only at the old ports.

In such a reference the literal height-13 occurrence in square 0 slot 3 has the following numerical registration. A site in the pair \((i,h+p(i))\), with either physical column and any phase, is read in the corresponding reference pair with index \(i\) for bank \(L\) and index \(p(i)\) for bank \(R\). The physical left/right role within that pair is preserved.

| Pole | \(A\) height | \(Q\) height | \(R\) height |
|---|---|---|---|
| xor 1 | \(L\) | \(R\) | \(L\) |
| xor 3 | \(L\) | \(L\) | \(R\) |

## Opening the spacer successor

Only square 14 slot 2 contains the table phase \(K\). At a spacer \(x\) denote that dart by \(b_x\). In the open table replace the restriction of \(K\) to spacers by the identity, keeping the phases \(D,A_{\rm tab}\) as defined above. The physical and open ordinary rotations are conjugate by \(b_x\mapsto b_{K^{-1}x}\), fixing the other darts. Indeed the physical occurrence of the open generator \(13_x\) then occupies \(b_{K^{-1}x}\). Swapping the two slots in square 1 commutes with this conjugation. In the names of the open table, the physical xor-\(a\) pairing therefore replaces the edge \(b_x\longleftrightarrow b_x\mathbin{\rm xor}a\) with
\[
             b_x\mathbin{\rm xor}a\ \longleftrightarrow\ b_{Kx}.
\]
Each of the \(h\) pairs is now an identical 22-site open template with four named spacer terminals.

Here is the finite test that allows different copies to have different names in the two banks. Use two layers of the template darts, indexed by \(a=1,3\), with ordinary rotation \(c\) in both. In each layer connect \(d\) to \(c(d)\), and connect \(d\) to \(c(d\mathbin{\rm xor}a)\) unless the associated xor edge has a spacer terminal. Between layers join the two copies of every \(E\) dart (a fixed point of \(c\)). At each omitted directed transition tag its two ends by the bank \(L\) or \(R\) of its terminal. The [finite checker](verify_double_switch_seam_transfer.py) constructs the 1,320 template darts, computes these connected components and checks that each tagged component meets only one bank. It also checks the displayed height tags directly at the twelve types of real sites per side and their remaining phase copies.

On each \(L\)-tagged component of the physical pair \((i,h+p(i))\), map the template identically to the reference module numbered \(i\). On an \(R\)-tagged component use reference module \(p(i)\). On untagged components use \(i\). This is bijective since \(p\) is a permutation. Every retained transition and every port identification is respected. Every restored xor edge is respected too: its source is sent using the physical numerical index of its own terminal, and its destination using that of the giant successor. The terminal order, including the wrap between banks, is the same in the reference. Consequently the two complete cut maps are sent to their reference cut maps, using one shared bijection on *all* \(E\) ports. Transport any planar common completion of the reference by this bijection. The resulting full pole maps are individually connected. A flag of a connected oriented pole determines its identification with the equally rooted reference by its rotation and edge pairing. This proves the claimed numerical registrations once planarity is checked for \(p=1\).

## Planarity for arbitrary size

The computation for the identity reference concatenates identical slices before closing the four terminal banks cyclically. For any graph on a slice keep the partition of its incoming and outgoing terminals by component, with one bit per class recording whether it meets an old port. Count separately all components which have lost their last terminal, and how many of them meet an old port. These data compose exactly under gluing. Use the following six graphs. A 'mark' denotes an occurrence of an old port.

* \(c_a\) uses the ordinary rotation and xor-\(a\) pairing. Its two counts are cut components and those incident to a port.
* \(f_a\) splits each dart \(d\) into out and in. Join \({\rm in}(d)\) to \({\rm out}(c(d))\), and \({\rm out}(d)\) to \({\rm in}(d\mathbin{\rm xor}a)\). Mark \({\rm out}(E)\). The counts are all faces and exposed faces.
* Joint uses both \(f_a\) layers and identifies their outgoing \(E\) positions. Its marked components are the joint orbits of the port returns \(u,v\).
* Face uses both layers, opens each \({\rm in}(E)\) to \({\rm out}(E)\) connection and pairs corresponding outgoing ports across layers and corresponding incoming ports across layers. Starting along a layer 1 return then follows a layer 3 return backwards. Its marked components count the cycles of \(v^{-1}u\).

All graphs cut precisely the xor edges just described. Concatenate right endpoints of each bank to the corresponding left endpoints of the next template. Close the last right bank to the first left bank in the next of the four bank sectors. In each of the six cases the exact terminal partition **and its mark bits** after two slices equal those after one slice. By induction the same boundary state repeats at every subsequent concatenation. Therefore each additional slice contributes the same pair of counts. The verifier checks this stationarity and the following exact integers.

| Graph | Closed counts at \(h=1\) | Increment per further slice |
|---|---:|---:|
| \(c_1\) | (293,293) | (292,292) |
| \(c_3\) | (308,308) | (308,308) |
| \(f_1\) | (300,293) | (298,292) |
| \(f_3\) | (330,308) | (330,308) |
| Joint | (52,23) | (50,22) |
| Face | (112,83) | (110,82) |

Each full slice supplies 946 cut vertices, 660 edges and 638 ports. Thus Euler characteristic on side 1 equals \(2(292h+1)\) and on side 3 equals \(2(308h)\), twice the respective component counts. Every component is incident to a port, and the number of exposed faces on each side equals its number of components. For the joint port map,
\[
    (292h+1)+308h+(82h+1)-638h=2(22h+1).
\]
This proves every joint component planar. The usual common-completion criterion now gives the required full port order; it can be fixed once for each \(h\) on the identity reference. The theorem supplies \(h!\) labelled input choices on linearly many sites. Counting sphere triangulations still requires material relations and an inverse reading that distinguishes the input pairing in the retained triangulation.
