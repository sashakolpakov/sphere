# Two cubic input actions and two ordered eliminations

The [thirteen-residue relative construction](a-thirteen-site-triangular-chart-for-the-universal-twisted-square.md) admits a superexponential family in which **both input permutations have cube 1**. Independently, the two lists of old labels can be killed by two specific ordered comparisons. We give their exact noncrossing cost, and a seven-phase realization killing both lists over repeated trivial inputs. These statements concern the relative action and the [free-input quotient](the-free-input-group-inside-the-cubic-quotient.md). No absolute group test is inferred.

## A factorial rigid stock with two extra cube identities

In this paragraph use function composition, as in the original square \(d^2=H^{-1}dP\). On three banks of size \(k\) let
\[
 d:I_i\longmapsto J_i\longmapsto K_i\longmapsto I_{t i},\qquad
 P(I_i)=I_i,\quad P(J_i)=J_{u i},\quad P(K_i)=K_{v i},
 \qquad t=u v .
\]
Take \(u^3=v^3=1\), and set \(H=d P d^{-2}\). Direct substitution gives
\[
 H(K_i)=J_i,\qquad H(J_i)=I_{t v t^{-1} i},\qquad
 H(I_i)=K_{u t^{-1} i}.
\]
Thus \(H^3(K_i)=K_{u v t^{-1}i}=K_i\). All three banks form one orbit under bank rotation by \(H\), proving \(H^3=P^3=1\) on the whole input. The ordered relations \(x_i x_{di}=x_{Pi}\) kill \(J\) at the \(I\)-rows, then \(K\) at the \(J\)-rows, then \(I\) at the \(K\)-rows. If \(\langle u,v\rangle\) is transitive, so is \(\langle P,d\rangle\) by its action through the three banks. The [orbit-potential argument](factorially-many-inequivalent-rigid-second-cubic-transports.md) then gives transitivity of the pure pair on the thirteen-site action.

For \(k=3h\), choose \(u,v\) independently with cycle type \(3^h\). The chance of intransitivity is at most
\[
 \sum_{j=1}^{\lfloor h/2\rfloor}
       \binom hj^2/\binom{3h}{3j} = O(1/h).
\]
A common proper orbit of size at most \(k/2\) is a union of \(j\) triples of each permutation. The estimate follows from \(\binom{3h}{3j}\ge\binom hj^3\), counting choices within three disjoint \(h\)-sets. With bank masks named, the pair \((u,v)\) is recovered from \(P,d\) up to a single simultaneous relabelling of \(k\) indices: use the first two \(d\)-arrows to register the other banks. Forgetting the three masks costs at most \(3^{3k}\), and forgetting the thirteen-residue projection costs at most 13 by transitivity. There are consequently at least
\[
 \frac{1-O(1/h)}{13\,3^{3k} k!}\left(\frac{k!}{3^h h!}\right)^2
     =\exp\bigl((k/3)\log k-O(k)\bigr)
\]
unmarked relative actions on \(39k\) sites. For small \(h\) the asymptotic estimate is understood only as \(h\to\infty\).

## Words at the old sites

Return to **right actions**. Denote the numerical product of the two pure involutions by \(D=rs\), distinct from the input square solution \(d\). The old equations in the free-input quotient require \(x_i=x_{iT}\), the cube on each \(W=D^{-1}BD\)-orbit, and the trivial letter at each fixed point of \(W\). Write \(y_j=x_{jD}\) in physical copy coordinates, so that \(y_j=y_{js}\) and the products on \(B\)-triples are 1. Choose \(a_i=y_{1,i}\) and \(b_i=y_{2,i}\), where the first subscript is the old residue. The two input transpositions carry \(P,H\) from types 1,2 to types 9,5, respectively. The four \(B\)-triples give
\[
 y_{3,i}=a_i^{-1}a_{iP^{-1}}^{-1},\qquad
 y_{6,i}=b_i^{-1}b_{iH^{-1}}^{-1},\qquad
 y_{10,i}=y_{6,i}^{-1},\qquad y_{8,i}=y_{3,i}^{-1}y_{6,i}.
\]
All other letters follow by \(s\)-invariance and \(y_{0,i}=1\). There is no remaining imposed relation on \(a,b\).

Index each \(D\)-packet by the index of its residue 0. On active target names the physical order of residues is \(1,8,9,3,4,12,2,10,11,5,6,0\). The values needed below are
\[
\begin{array}{c|c|c}
 t & x_{t,i} & (t,i)W \\ \hline
 3 & a_{iP} & (8,iP)\\
 8 & a_{iP} & (4,iP)\\
 9 & a_{iP}a_{iP^2}b_{iP^2}^{-1}b_{iP^2H^{-1}}^{-1} & (5,iP^2H^{-2})\\
 10 & b_{iH} & (0,iH)\\
 11 & b_{iH}b_{iH^2} & (12,iH^2)\\
 12 & 1 & (2,i)
\end{array}
\]
To check the change of names, follow \(D=sB^{-1}sB\) from type 0. The physical copy offsets along the residue orbit \((0,7,1,8,9,3,4,12,2,10,11,5,6)\) are \(1,1,P,P^2,P^2,1,1,1,H,H^2,H^2,H^2,1\).

## An ordered comparison and its visible edges

Use seven phases as in the [two-clock construction](two-full-clocks-for-arbitrarily-many-cubic-registrations.md). On active names set \(w_0=w_6=W\), \(w_1=w_5=R\), \(w_2=L\), \(w_3=R^{-1}W^{-1}\), \(w_4=L^{-1}R^{-1}\), where \(R,L\) commute. The phase cycles for \(W\) and \(Y=WZ\) are valid with these choices, irrespective of the orders of \(R,L\). To request \(x_a=x_b\), put \(j=aW^{-1}\) and prescribe \(jR=b\). Put the pair \((0,1)\) into \(J_j\) and the pair \((0,3)\) into \(J_b\). The \(Y\)-triple starting at the old site \(jW^{-1}\) has its next letters at \((j,1)\) and \((jR,3)\). By \(J\)-invariance these are the letters at the old sites \(j,b\). The \(W\)-triple has those same first two letters and last letter at \(jW=a\). Cancellation gives the desired comparison over every group.

The two transported pairs of \(I=A^{-1}J^{-1}A\) join
\[
  (a,0)\longleftrightarrow (b,2),\qquad
  (bW,0)\longleftrightarrow(aW,6)
\]
in target block coordinates, where slot 0 denotes the physical predecessor of the target root. Thus both physical edges must be checked. The four source roles in the constructions below are distinct wherever two comparisons are requested.

For every \(P,H\), order the \(D\)-packets consecutively along the cycles of \(P\), using the connector to choose that order. Request \(x_{3,i}=x_{12,i}\) for every \(i\). This kills **all** \(a_i\). The internal physical edge runs between positions 4 and 6 in each packet; its companion runs from position 7 of \(i\) to position 2 of \(iP\). Along a nontrivial \(P\)-cycle the latter short edges across consecutive packet boundaries are disjoint, and its closing edge encloses the intervening edges within the range of that cycle. For a fixed point, positions 2 and 7 enclose the interval from 4 to 6. Hence all edges are simultaneously noncrossing. Prescribe \(R\) by disjoint transpositions between the type-4 sources and type-12 destinations, and take \(L=1\), for example.

## Two comparisons suffice for both free lists

Put \(S=PH^{-2}\), \(M=PH^{-1}\). The two comparisons at each index are
\[
                 x_{8,i}=x_{11,iS},\qquad x_{9,i}=x_{10,iM}.
\]
The first gives \(a_j=b_{jH^{-1}}b_j\). Substituting for \(a_{iP^2}\) in the second cancels its two inverse factors in order, giving \(a_j=b_j\). Hence all \(b_{jH^{-1}}=1\), and both lists vanish. The four physical edge families have residue pairs and indices
\[
 (8_i,11_{iS}),\quad (12_{iP},4_{iP}),\quad
 (9_i,10_{iM}),\quad (0_j,5_{jS}).
\]
The first and last families alone require \(S\) to be a noncrossing involution in packet order. Indeed after deleting the other sites each is a matching on alternating slots. Since 8 precedes 11 but 0 follows 5, the two matching tests give \(S^{-1}\) and \(S\) respectively as noncrossing prefixes of the successor. On a block of size greater than two only one orientation can be a prefix. The third family likewise gives a noncrossing code for \(M\). As \(H=S^{-1}M\), \(P=MH\), the general algebraic prescription does not establish a factorial count of inequivalent old input pairs.

The prescription is fully noncrossing when \(P=H=1\) on every copy. In each packet the first three intervals have position ranges \([2,9],[5,6],[3,8]\), which are nested, and the last has range \([10,12]\). The two raw equations are then \(a_i=b_i^2\) and \(a_i^2 b_i^{-2}=b_i\); no commutativity is required. Put \(R=(3\;11)(1\;10)\) in each packet. Every permutation \(L\) on the eight complementary active names per packet combined, including permutations that mix packets, commutes with \(R\). The physical edges above do not change with \(L\). Different \(L\) are read directly from phase 2. In this repeated-input sector both free lists therefore vanish with factorially many named auxiliary routings and the indicated prefix and cube tests. The comparisons alone leave many auxiliary labels; neither the absolute group nor a sphere count follows.

[Verification of the two cubic actions, physical indices and free substitutions](verify_ordered_input_comparisons.py)
