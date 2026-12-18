# Two full clocks for arbitrarily many cubic registrations

In the [two-transport action of the flag mother](two-cubic-transports-over-the-same-split-coefficients.md), let \(k=4t+1\) and \(m=91k\). There are at least \((7k-2)!!\) distinct named inputs satisfying both cube equations, both noncrossing tests, the full numerical second return, and the full relative group test. Their absolute groups have rational first Betti number at least \(7k\). Thus these particular registrations give no sphere lower bound. The calculation distinguishes where the factorial parameter survives the two clocks from where it is lost in the ordered first-transport relations.

Use right actions. Write \(D=rs\), \(A=D^{-1}B\), \(W=AD=D^{-1}BD\), \(\ell=DZ\), \(Y=A\ell=WZ\), \(I=A^{-1}J^{-1}A\), \(C=U^{-1}B\). We will have \(r,s,J\) involutive. All sites added to the [thirteen-site action](a-thirteen-site-triangular-chart-for-the-universal-twisted-square.md) have \(s=U=1\). Even with labels, a fixed \(U\) there must satisfy both its square and cube identities, forcing identity labels. Hence these additions preserve the relative group of the original chart. The seed uses the one-copy chart, whose relative presentation is \(\langle x\mid xx=x\rangle\).

## The single 91-site action

On the original thirteen names take \(B:i\mapsto3i\), \(U:i\mapsto9i+1\) modulo 13, and \(s=(0\;4)(1\;9)(10\;11)(2\;5)(6\;12)(3\;7)\). Put \(r=sB^{-1}sBs\). The two involutions give one alternating path, so \(D\) is full there and \(|r|+|s|=|D|\). Here \(W\) fixes 7, with genuine triples
\[
      (0\;6\;10),\quad(1\;9\;5),\quad(2\;11\;12),\quad(3\;8\;4).
\]
Call their twelve names active. Add dummy names 13, 14, 15 and put the new triple \((16\;17\;18)\) into \(B\). Give \(Z\) the connector cycle \((7\;13\;16\;18\;14\;15\;17)\). Its product with \(W\) on these seven sites has two triples and the fixed site 18. This fixed site can be taken as the marked origin after naming sites in \(\ell\)-order.

Each active name \(i\) gets seven phases \((i,h)\), \(h\in\mathbb F_7\), with \((i,0)=i\). On each of these sets \(Z\) adds 1 to the phase. Thus \(\ell=DZ\) is full and \(D\le\ell\): all these added cycles touch the large \(D\)-cycle in just one site. After an old site \(x\) whose \(D\)-image is active, the successive six physical sites are the nonzero phases of \(xD\). This defines a physical cyclic order on the active blocks.

Select \(S=\{0,1,3,6,11\}\) and let \(E\) be its cyclic successor in this physical order, fixing all other active names. The list after dummy 14 is \(1,3,11,6,0\). Let \(V\) be any involution on the unselected active names. At phase \(h\), use the following permutation of active names:
\[
 (w_0,w_1,w_2,w_3,w_4,w_5,w_6)=(W,E^{-1},V,EW^{-1},VE,E^{-1},W).
\]
On phase zero keep the original \(B\), and on nonzero phases put \((i,h)B=(iw_h,2h)\). Accordingly \(W\) has that same formula on all seven phases. The cube of \(B\) follows from the two triple products \(w_1w_2w_4=w_3w_6w_5=1\); \(V\) commutes with \(E\). For \(Y=WZ\), phases advance by \(2h+1\); its triple products are \(w_0w_1w_3=w_2w_5w_4=1\), and at phase 6, \(w_6^3=1\). The unchanged connector ensures a fixed site of \(Y\).

On each phase set let \(J\) be the reflection \(h\mapsto6-h\), except delete its \((0\;6)\) pair whenever \(iW\in S\). On the connector use just \((17\;18)\). Each local reflection is noncrossing in \(Z\). Under conjugation by \(A\), the surviving \((0\;6)\) pair gives slots 0 and 5 in a single physical block, the slot 0 being its predecessor old site. The \((1\;5)\) pair gives slots 2 and 3 in one block. The middle \((2\;4)\) pair joins slot 4 in a target block \(j\) to slot 1 in block \(jE\). These latter pairs go to the next selected block when \(j\in S\); their boundary intervals have disjoint interiors. The enclosing local pair on slots 0,5 was deleted at their endpoints. All internal chords of intervening blocks are inside those boundary intervals. The connector pair for \(I\) is \((16\;18)\), consecutive in the physical clock. Thus \(J\le Z\) and \(I\le\ell\).

## A connected lift across arbitrarily many copies

Duplicate the 91-site action on \(k=4t+1\) copies. On the copy set use
\[
 \alpha=\prod_{j<t}(4j\;4j+1\;4j+2),\qquad
 \beta=\prod_{j<t}(4j+2\;4j+3\;4j+4).
\]
Their supporting triples form a chain in alternating colours. Thus \(\omega=\alpha^{-1}\beta^{-1}\) is full and \(|\alpha|+|\beta|=k-1\). Insert the transports \(\alpha,\beta\) at dummy sites 13,14 of \(B\). Insert their inverses at the same dummies of \(Z\), keeping \(WZ\) unchanged there. No other connector transport changes. The connector \(Z\)-cycle and \(\ell\) now both return by \(\omega\); every other \(Z\)-cycle and all \(D\)-cycles return trivially. The original incidence tree equality therefore remains exact, \(|D|+|Z|=m-1\).

On the \(5k\) selected blocks take a **single** physical successor \(E\), and permit an arbitrary involution \(V\) of the complementary \(7k\) active names. Apply the same phase formulas. The surviving local chords of \(I\) and the consecutive connector chord obey the preceding interval proof in the full clock. For \(J\) the only new check is its connector chord. The marked slots on the one long \(Z\)-cycle alternate as \(L_i=17_i, R_i=18_{i\alpha^{-1}}\), in the \(\omega\)-order of copies. The physical matching pairs \(L_i\) with \(R_{i\alpha}\). The complement of this matching in the doubled cyclic order has \(c(\alpha)+c(\alpha\omega)=c(\alpha)+c(\beta)=k+1\) cycles, which proves noncrossing. Consequently \(\ell=rsJ(J^{-1}Z)\) is shortest and \(I\le\ell\) for all \(V\).

Here \(|J|=32k\). The \(C\) and \(Y\) actions have respectively \(29k+(k-1)/2\) and \(30k\) genuine triples. In particular the ordinary ternary character bound \(|J|\ge m-1-a_C-a_Y\) holds. The selected cycle contains at least one site from each active \(W\)-triple and two sites from \((0\;6\;10)\) on every copy.

## The second full return

The following finite word calculation uses traversal order. In a word, lowercase \(a,c,r,s,j,l\) denote \(A,C,r,s,J,\ell\); capitals invert letters. Choose the following cyclic conjugate of the induced second return on copies:
\[
       J F_1\ell J F_2 J\ell^{-1} A J A\ell ,
\]
where the words for \(F_1,F_2\) are
```
ArsACscaCscACscrsCscACscAsr
aCscsrcscsrsCsCscsrsCrsCscAsrA
```
They follow by reading the seven residues of the original second return in turn, using \(A^3=C^3=r^2=s^2=J^2=1\). Both words reduce to \(A^{-1}\) on the auxiliary sites, where \(s=r=1\) and \(C=A\). Set \(M=F_1 A\) and \(N=F_2 A\); both are supported on the original sites. The program is thus \(J M A^{-1}\ell J N A^{-1} J\ell^{-1} A J A\ell\).

For \(V=1\) this program has one cycle on the 91-site seed. Its full turn on copies cyclically reduces in \(C_3*C_3=\langle\alpha,\beta\mid\alpha^3=\beta^3=1\rangle\) to \(\alpha^{-1}\beta^{-1}\). Here is a reproducible certificate for the latter word. Give \(A,C\) transport \(\alpha,\beta\) at 13,14, and \(\ell\) transport \(\alpha^{-1},\beta^{-1}\) there. The wrap of \(E\) goes from base name 0 to 1. Thus \(A,C\) also carry \(\omega^{-1}\) at \((1,1),(1,5)\), and \(\omega\) at \((0,3),(0,4)\). All remaining letters and sites are pure. Starting at 0, read the displayed return 91 times, recording those transports; the verifier checks the single cycle, the original seven-residue derivation and free-product reduction. Hence its full turn is full for every \(k\) in the construction.

For arbitrary \(V\) the same program is conjugate to its value at \(V=1\), by applying \(V\) on phases 2 and 4 alone. The following table verifies the conjugation step by step. Before each indicated letter, change the name at the listed phases by \(V\) and leave all other sites fixed.
\[
\begin{array}{c|rrrrrrrrrrrrr}
\text{letter}&J&M&A^{-1}&\ell&J&N&A^{-1}&J&\ell^{-1}&A&J&A&\ell\\ \hline
\text{phases}&24&24&24&14&25&14&14&\varnothing&\varnothing&\varnothing&14&25&13
\end{array}
\]
For example, passage through \(A\) changes the phase by \(h\mapsto2h\) and inserts \(V\) precisely at phases 2 and 4; the other moves at those sites commute with \(V\). Wherever \(W\) or \(W^{-1}\) is applied to a block name, both changes across that application are identity. The table has no changes at phases 0 or 6, so the selectively deleted pairs do not affect it. At the last letter the changes return to phases 2,4. This proves full return simultaneously for every matching of all but one of the \(7k\) complementary names. Reading the named \(B\) at phase 2 recovers this matching. The two-transport table recovers \(B=rsA\), with \(\ell\) and its marked origin naming the copy sites.

## The ordered equations that fail

Write \(x_{i,h}\) for the label on \(A\) at \((i,h)\). In the [two-equation reduction](the-exact-quotient-by-the-first-copy-transport.md), the phase \(h\) row on these sites has left side
\[
         x_{iw_h,p}\,x_{iw_hw_p,,2p+1},\qquad p=2h+1 .
\]
When \(q=J_i^{-1}(h)\ne0\), the right side is \(x_{iw_q,2q}\,x_{iw_qw_{2q},4q}\). Indeed the two left factors are the next two \(Y\)-arrows. On auxiliary sites \(r=s=1\), the first equation makes \(U\) identity even with labels, so \(C=A\) there and the two right factors there are successive \(A\)-arrows from phase \(q\). The shortened origin is in the connector. With \(R=w_1=w_5=E^{-1}\) and \(w_3=R^{-1}W^{-1}\), the phase-1 rows give
\[
 x_{iR,3}x_{iW^{-1},0}=x_{iR,3}x_{iW^{-1},6}.
\]
The phase-3 rows then give
\[
 x_{iw_3,0}x_{iw_3W,1}=x_{iw_3,6}x_{iw_3W,5}.
\]
Therefore \(x_{i,0}=x_{i,6}\) and \(x_{i,1}=x_{i,5}\) for all active names. Whenever the \((0\;6)\) pair is retained, the phase-zero row reads
\[
              x_{iW,1}x_{iWR,3}=x_{iW,5}x_{iWR,3},
\]
and already follows. All \(7k\) such rows may be removed simultaneously. Since the complete native presentation is balanced, its rational first Betti number is at least \(7k\). A successful replacement must change these ordered equalities on the affected names; the two full numerical clocks alone accept every matching described above.

[Constructive and symbolic verification](verify_numeric_cubic_routes.py)
