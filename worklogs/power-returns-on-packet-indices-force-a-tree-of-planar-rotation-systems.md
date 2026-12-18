# Power returns on packet indices force a tree of planar rotation systems

Let \(E\) be a fixed full cycle on \(n\) packet indices, take any permutation \(A\), and set \(X=EA\). Fix an integer \(m\ge2\). Assume

\[
          H=A X^{m-1}\preceq E^{-1},\qquad E H=X^m.
\]

No order bound on \(A\) is needed. Consider the group on \(y_i\) with one positive cycle word per \(A\)-cycle, and the \(n\) words

\[
                 y_i\,y_{Xi}\cdots y_{X^{m-1}i}.
\]

At most \(n\exp(O(n))\) permutations \(A\) give zero rational first Betti number. The absolute exponential constant can be taken independent of \(m\). This also bounds any larger stabilizer surjecting onto this group and having zero rational first Betti number, including after removal of order-two factors. Below, an actual three-track power word in the interval-exchange tables realizes \(m=3\) as the fixed-cube equation \(X^3=EH\).

## The rational dependence on each orbit

Write \(J=X^{m-1}\). Subtracting two successive length-\(m\) rows in the abelianization identifies \(y_i=y_{X^m i}\). On an \(X\)-cycle of length \(L\) this leaves \(d=\gcd(m,L)\) variables, with the sum of one period zero over \(\mathbb Q\). Hence the dimension before imposing the \(A\)-rows is \(c(X^m)-c(X)\). On each \(J\)-cycle the sum of the variables also vanishes: the step \(m-1\) is coprime to \(d\) and traverses all residues modulo \(d\) equally often. On every joint orbit of \(A,J\), summing the \(A\)-rows therefore gives zero. The coefficient vectors of these dependences have disjoint nonempty supports among the \(A\)-rows. If \(o\) is the number of joint orbits and the final rational rank vanishes, then

\[
                       c(X^m)-c(X)\le c(A)-o.
\]

The absolute-order condition gives \(c(H)+c(X^m)=n+1\). Let \(g\) be the sum of genera of the permutation maps of \((A,J)\) on their separate orbits, and \(D=c(J)-c(X)\). Euler now gives

\[
   2o-2g=c(A)+c(J)+c(H)-n
         =1+c(A)-\big(c(X^m)-c(X)\big)+D\ge1+o+D.
\]

Build a bipartite multigraph with the \(o\) joint orbits on one shore, the \(c(X)\) cycles of \(X\) on the other, and one edge per \(J\)-cycle, joining the two parts containing it. This graph is connected: adjoining the old \(X\)-cycles to the joint orbits gives the transitive group containing \(E=X A^{-1}\). It follows that \(D\ge o-1\). Equality holds, \(g=0\), and the incidence multigraph is a tree. This argument allows arbitrary splitting of an \(X\)-cycle by the \((m-1)\)-st power.

More quantitatively, drop both the prefix condition and the zero-rank assumption. Put \(2t=n+1-c(H)-c(X^m)\), the transposition-length excess over the geodesic to \(E^{-1}\). The rank bound from the same \(o\) dependences becomes

\[
       b_1\ \ge\ c(X^m)-c(X)-c(A)+o
            =2g+\big(D-o+1\big)-2t .
\]

The parenthesized term is exactly the cycle rank of the incidence multigraph.

## Counting from the tree

Root the incidence tree at one map vertex, recording a root dart for that map. At each map vertex the local rotations \(A,J\) form a connected planar bipartite map. Encode these rooted maps with their two vertex colours; the total number of darts up to the usual pair-per-edge convention is linear in \(n\). Rooted plane maps take exponentially many choices in their edge count, for instance by cutting along a spanning tree and matching the remaining ends in the disk. At a nonroot map record which \(J\)-cycle leads to its parent. Order the other incident tree edges by the first appearance of their \(J\)-cycles in a rooted traversal of the map. Thus no ordering of named input components is an extra datum.

At an \(X\)-vertex, its \(J\)-cycles all have the same length \(l\). Their number is \(d=\gcd(m-1,dl)\), since the original length is \(dl\). Order the children cyclically starting from the parent as prescribed by the old \(X\)-action on these \(d\) cycles; this is the child order of the plane incidence tree. Give one initial dart per \(J\)-cycle. On each cycle the permutation \(X^d\) is known since its \((m-1)/d\)-th power is \(J\) and \(\gcd((m-1)/d,l)=1\). An old \(X\)-cycle is then recovered by visiting the initial darts in the recorded order, repeating with their first \(X^d\)-successors, and continuing to exhaustion. The old action admits these initial darts by taking any orbit segment of length \(d\). For \(d=1\) this is the same inverse-power rule. All initial dart and parent marks cost \(\exp(O(n))\) together, since the total local size is linear. The ordered tree itself also takes only \(\exp(O(n))\) choices. The reconstructed full clock \(X A^{-1}=E\) assigns the prescribed numerical labels given one of \(n\) origins. This proves the count.

## Unequal lengths and backwards runs

More generally let \(J\) be *any* permutation preserving every \(X\)-orbit, with \(E=X A^{-1}\) full, \(H=A J\preceq E^{-1}\), and \(K=EH=XJ\). Keep the \(A\)-cycle words. For each \(i\), use a relator following \(t_i\) signed steps on the directed \(X\)-cycle from \(i\) to \(K i\). A backwards step from \(v\) reads \(y_{X^{-1}v}^{-1}\), and extra whole laps are allowed. At zero rational rank the same planar components and incidence tree are forced, and the entire input has a binary description of length

\[
                    O\!\left(n+\sum_i\log(1+|t_i|)\right).
\]

Assign a potential \(V_i\) constant on each \(K\)-cycle and normalize one per \(X\)-cycle. Set \(y_i=V_i^{-1}V_{Xi}\). Every run relation telescopes to one. The \(X\)-edges generate all these free potentials, of rank \(c(K)-c(X)\). Moreover \(V_{Xi}=V_{J^{-1}i}\), since \(K=XJ\). In this image the exponent sum of the \(y_i\) on each \(J\)-cycle vanishes in abelianization. The \(A\)-rows impose at most \(c(A)-o\) additional independent conditions, by summing once on each joint component. Thus the rational and Euler inequalities above apply with \(K\) in place of \(X^m\); the joint maps are planar and their cycle incidence is a tree.

The planar pieces encode \(A,J\) as before, with a plane incidence tree. At each \(X\)-vertex choose coordinate zero at a dart of its parent \(J\)-cycle, and mark on every incident \(J\)-cycle its first dart encountered from zero in the old \(X\)-order. Order the children by these first positions. Record the subset of occupied first positions on the local circle; the cost is at most its length. Give each dart its signed \(t_i\) in a self-delimiting integer code. In each \(J\)-cycle the recorded first position fixes the coordinate of its marked dart. Following \(J\) advances \(t_i-1\) in the cyclic coordinate because \(J i=X^{-1}K i\). This determines all positions and reconstructs \(X\) by advancing one. Marking a dart on each \(J\)-cycle and choosing a numerical clock origin have the same linear cost as above. In particular, if each letter occurrence in each varying run is paid for, exponential multiplicity in that cost is an upper bound. The earlier homogeneous bound is independent of the common run length.

Variable runs actually give \((n-1)!\) **trivial abstract presentations** with the same full \(E\). Take any full \(X\), set \(A=E^{-1}X\), \(J=A^{-1}\), so \(H=1\) and \(K=E\). Break \(X\) at one edge, giving a line through all indices. Let the run from \(i\) to \(E i\) use the signed path in the line. If \(P_i\) is the product from the first index to \(i\), the run word is exactly \(P_i^{-1}P_{E i}\) after free reduction. All \(P_i\) become the identity since \(E\) is full and one prefix is empty. This kills every edge letter on the line. The one remaining letter occurs once in its \(A\)-cycle word and also dies. The \((n-1)!\) choices are distinct registered pairs \((E,X)\) with a fixed numerical origin; forgetting that origin costs at most \(n\). All prefixes have a common description using \(n-1\) successive product definitions, and there are only two prefix references per run. This is an algebraic description counted in named references. A mother-group construction realizing these shared references in the tetrahedron budget does not follow from this abstract elimination or from the explicit interval template below.

## A cube word in a uniform interval exchange

Use \(n\) numerical columns of fifteen sites each, with source track widths \((3,4,4,4)\) in order \(0,1,2,3\). Their column transports are \((E,1,a,a^2)\), where \(E\) is reverse numerical and \(a^3=1\). The target order is \(3,2,1,0\), with the same respective widths, and every packet maps by an ordinary interval translation. In increasing order of target start phase, the four first-return arcs read the following source track indices:

\[
            (0),\quad (1,2,1,3),\quad(2,1,2,2),\quad(3,0,3,0,3,1).
\]

On the four phases the return takes each phase to its predecessor. The column transports of these arcs are respectively \(E,1,1,H\), where \(A=a^2\) and \(H=A E A E A\). With \(e\) the forward cycle on all \(4n\) target starts, the full return \(\mu\) satisfies

\[
                   c(\mu)=c(EH),\qquad c(e\mu)=3n+c(H).
\]

Thus the first-return prefix \(\mu\preceq e^{-1}\) is *equivalent* to \(H\preceq E^{-1}\). To see the promised quotient of the filled flag stabilizer, give both the \(E\)-track and the identity track weight one and assign old moves the difference of column potentials, based at one root per \(A\)-cycle. Denote the differences on \(i\to Ai\) by \(y_i\); their cycle words give exactly the presentation of these free potentials. The pure old arcs telescope. After the two clock letters are dropped, the last arc gives \(y_i y_{Xi} y_{X^2i}\) with \(X=EA\). The track with column transport \(A\) supplies every \(y_i\). The [marked-return presentation](normal-generation-on-the-marked-orbits-of-an-interval-exchange.md) now supplies the surjection, also when one imposes all individual arc relations to get a quotient. A native group with finite rational homology forces the prefix in the first place. The powers theorem bounds every zero-rank input in this template, even if its cube-root matching is spread across many odd or even orbits.

## A wider clock visited at most once per marked arc

In the [uniform column template](column-orbits-read-from-noncrossing-first-returns.md), keep \(a^3=1\), use any powers of \(a\) on the old tracks, and use either numerical full clock \(E\) on a single track of arbitrary width. Suppose each marked phase arc contains at most one visit to this track. At fixed phase data there are only exponentially many zero-rank tables in the number of target starts, with no clock-width bound. This includes the earlier one- and two-site clock cases with separate visits.

To verify the phase restriction used here, take any two distinct phases \(r,t\) and suppose the first return on their selected phase set sends \((i,r)\) to \((\beta i,t)\). Its arrows form a noncrossing matching between two alternating copies of the column circle, since restriction by first return preserves noncrossing. Let \(Z\) be forward numerical on columns. When \(r<t\), the matching has \(c(\beta)+c(Z\beta)=n+1\): its \(n\) chords create \(n+1\) disk regions, whose alternate boundary intervals give those two cycle families. Hence \(\beta\preceq Z^{-1}\). When \(r>t\) exchange the two shores to get \(\beta\preceq Z\).

In the marked arcs, every pure old column word is \(a^u\); a nonzero exponent modulo three reads \(a\) from \(\mu\). The visit to the first source site of the clock is terminal, giving \(E a^v\). Once again this reads \(a\) unless \(3\mid v\); in the latter case the arc acts as \(E\). Every other clock visit has column word \(a^u E a^t\). Exactly one nonzero residue reads \(a\) directly. Opposite nonzero residues prescribe a conjugate of \(E\), with at most \(n\) solutions. If both same-sign words \(H=a E a\) and \(H'=a^{-1} E a^{-1}\) occur, then \(HH'=a E^2 a^{-1}\). Its fixed conjugacy constraint has at most \(2n^2\) solutions, since \(E^2\) has at most two cycles. In all these cases \(\mu\) costs at most one Catalan number in the target starts. If only \(E\) and identity occur, the old potential quotient survives, so zero rank forces \(a=1\) whenever the original tracks distinguish it.

It remains to treat any number of occurrences of \(H=A E A\) of one sign, alongside \(E\) and identities. Discard identity phase arrows by first return on the remaining phases. If some phase cycle contains both \(E,H\), then \(H\preceq E^{-1}\). Otherwise, if this prefix failed, the alternating matching test would force every \(E\) or \(H\) arrow to move strictly in the same phase direction on this cycle, which is impossible. Here \(n\ge3\), so the full \(E\) is not a prefix of its inverse. If the two types occur only on separate cycles, an \(E\)-only cycle has just one surviving phase by the same strict direction argument. Its one block separates the other sites into one-column gaps. Every \(H\)-arrow between specified phases must use the unique copy of its target phase in the same gap as the source. Thus \(H\) is one of \(1,E,E^{-1}\), according to the two phase positions relative to the separating phase. If \(H=1\) or \(E\), the equation \((EA)^2=EH\) leaves at most \(2n^2\) possibilities by the centralizer of that square. In all other cases \(H\preceq E^{-1}\). Killing the clock letters leaves the old potential quotient with \(A\)-cycle words and \(y_i y_{EA i}\) as in the domino calculation. The power theorem with \(m=2\) bounds these inputs by \(n\exp(O(n))\).

The [direct check](verify_power_return_component_trees.py) computes rational rank on the original word matrix, verifies the local Euler equalities and tree edge count, and recovers each complete \(X\)-cycle from its ordered subcycles. It also traces every start of the fifteen-site template directly.
