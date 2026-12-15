# Four exposed ports for an involutive partner order

Take an even number \(m\) of doubled packets and a fixed-point-free involution \(\mu\) on their indices. The [doubled partner presentation](halving-the-genus-of-every-doubled-partner-order.md) has a noncrossing row leaving one free generator per transposition of \(\mu\) and a connected boundary of genus \(m/2\). Four ports per packet remain available for further relations. The doubled order is \(\pi(2i+j)=2\mu(i)+j\), so the decorated inputs retain all \((m-1)!!\) choices with linearly many tetrahedra. Counting spheres in this family would require filling the remaining boundary at a cost permitting recovery of those choices.

## Three transpositions per packet

Use the sixteen slots and their incoming prefixes from the doubled partner presentation. Let \(s\) interchange
\[
 (i,3)\leftrightarrow(\mu i,8),\qquad (i,5)\leftrightarrow(i,6),\qquad (i,13)\leftrightarrow(i,14)
\]
for each \(i\). The first chords are nested between the first and third quarters: in the third quarter their ends occur in reverse order of their first-quarter ends. The other two chords join consecutive retained slots in their own quarters. Take the second missing-colour row \(L=sK\).

In the return \(s^{-1}\delta\), the cycle \((6,14)\) in each packet has word \(Y_i^{-1}X_i\). Thus \(a_i=b_i\), since \(Y_iX_i^{-1}=U_i a_i b_i^{-1}U_i^{-1}\). All prefixes \(U_i,V_i\) now disappear and \(X_i=Y_i=g_i\). The cycle \(((i,8),(\mu i,8))\) reads \(g_i^{-1}g_{\mu i}^{-1}\). These relations survive every subsequent change of the permutation on slots \(4,7,12,15\).

The remaining unexposed cycles have slots \((1,13,2,9,5,10)\) in each packet, with word \(Y_iX_i^{-1}\). For the exposed cycles the following table lists the first-return paths in physical order. Set
\[
 A_i=(\mu i,4),\qquad B_i=(\mu i,7),\qquad C_i=(i,12),\qquad D_i=(i,15).
\]
The \(A_i,B_i\) occur for increasing \(i\) in the second quarter and the \(C_i,D_i\) for decreasing \(i\) in the fourth. Multiplication takes place in the group with \(g_{\mu i}=g_i^{-1}\).

| Start | Next exposed port | Word |
|---|---|---|
| \(A_i\) | \(D_{\mu i}\) | \(g_i\) |
| \(B_i\) | \(C_i\) | \(1\) |
| \(C_i\) | \(B_{\mu i}\) | \(g_i\) |
| \(D_i\) | \(A_{\mu i}\) | \(g_i\) |

For example, in packet coordinates the path starting at slot 4 ends at slot 15 of its own packet with letter \(X^{-1}\). The path starting at 7 goes to its partner's slot 12 with empty word. Slots 12 and 15 go to slots 7 and 4 of their own packet with words \(Y\) and \(X\), respectively. This gives the four entries after reindexing. The closed table cycles are \((A_i,D_{\mu i})\) and \((B_i,C_i,B_{\mu i},C_{\mu i})\). All have trivial word after the partner relations. Thus the complete group is \(F_{m/2}\).

## The material boundary

The \(3m\) noncrossing transpositions increase the number of \(d=f_1K^{-1}\) cycles by \(3m\). For \(d_0=f_0K^{-1}\), there were four cycles meeting the retained slots per packet. After gating, the retained cycles number \(m+m+m/2\) off the exposed ports and \(m+m/2\) on them. Their total remains \(4m\), with the omitted cycles fixed. The new link Euler characteristic is therefore \(2-4m+3m=2-m\).

For connectivity, cut the long face along the nested chords between quarters one and three. Its regions comprise the exteriors of the successive first-quarter packets and one region containing the whole second quarter. Cutting the two local chords per packet also produces two pockets. All the retained slots 15 in the fourth quarter belong to one outer region. The return arcs \(15\to0\) of \(\delta s^{-1}\) connect that region to the region at each first-quarter packet, while \(12\to7\) connects it to the second-quarter region. Each local pocket meets slot 14 or 6, which has an arc to slot 2 or 10 outside that pocket. Thus every transposed site lies in one joint orbit of \(f_0L^{-1},f_1L^{-1}\). Every joint orbit is consequently preserved by \(s\), and hence also by the two original permutations, whose action is transitive. This gives a connected orientable link of genus \(m/2\). The calculated group has the same first Betti number, so the boundary genus bound excludes other positive-genus links.

## Further registered transitions

For an extra permutation \(u\) on the four exposed ports whose combination with \(s\) is noncrossing, postcompose the next-port map in the table by \(u^{-1}\) and add the resulting cycle words to \(F_{m/2}\). For instance, the formal register exchanges \(A_i\leftrightarrow D_{h(i)}\), \(B_i\leftrightarrow C_{k(i)}\) yield products of the \(g_i\) around the cycles of \(h^{-1}\mu,h\mu,k\mu\). The first two systems are inverse readings of each other because conjugation by \(\mu\) interchanges \(h^{-1}\mu\) and \((h\mu)^{-1}\), and reverses the sign of each letter. Thus a synchronized register \(h=k\) gives one independent family of face words. Register exchanges crossing the original transpositions require a different geometric realization before their formal cycle words can be used as filling relations.

The [verifier](verify_involution_packet_frontier.py) checks the four signed returns for every matching through eight packets. It independently builds the material rows for every matching through six packets and three eight-packet matchings, checks their link genus and connectivity, and simplifies the full prefix presentation in Regina to a free presentation of rank \(m/2\).
