# A four-phase length bound for nonuniform cubic routings

In the [seven-phase extension](two-full-clocks-for-arbitrarily-many-cubic-registrations.md), take commuting name permutations \(R,L\) so that
\[
 w_0=w_6=W,\quad w_1=w_5=R,\quad w_2=L,\quad
 w_3=R^{-1}W^{-1},\quad w_4=L^{-1}R^{-1}.
\]
Let \(m\) be the number of active names. Allow each local \(J_i\) to be any permutation fixing phase 3 and preserving \(\{0,6\}\) as a set. The choices may differ at every site. If both prefix tests hold, the number of phase-zero rows that can be dropped simultaneously is at least
\[
                   |J_{\rm sleeves}|-2m .
\]

On the \(4m\) sites in phases \(1,2,4,5\), let \(F\) rotate these four in this order within each source block, and write \(j\) for the restriction of \(J\). Pull back the physical successor on their target slots along \(A\), giving one cycle \(H\). Deleting all other marks in the two prefix tests gives \(j\le F\) and \(j^{-1}\le H\). The target slot order in a block reads phases \(4,1,5,2\). Consequently \(FH\) fixes every \((i,5)\), and its other phase orbit is \(1\to4\to2\to1\). Writing \(e\) for the physical successor of active blocks, the three copy transports around that orbit are
\[
         L e R L,\qquad R L^{-1},\qquad L^{-1}R^{-2}.
\]
Their product is \(L e L^{-1}\), so this phase orbit lifts to one full cycle of length \(3m\). Thus \(|F^{-1}H^{-1}|=|FH|=3m-1\). The excess length of the route from \(F\) through \(j\) to \(H^{-1}\) is exactly
\[
 |F^{-1}j|+|j^{-1}H^{-1}|-|F^{-1}H^{-1}|=4m-2|j|.
\]

Call a source \(i\) bad if \((i,5)j\ne(i,1)\). Put \(P=F^{-1}j\) and \(T=F^{-1}H^{-1}\). The fixed site of \(T\) in each input block is \((i,1)\), and it is moved by \(P\) precisely at the bad sources. Delete all these bad fixed sites from the cycle notation of \(P,P^{-1}T,T\). Deletion commutes with this product because \(T\) fixes those sites. To trace a first return of \(P^{-1}T\), each intermediate deleted site is unchanged by \(T\); the remaining edge applies \(T\) only after exiting the deleted set. Each bad site lies in a cycle of \(P\) meeting a surviving site, as \(P\) preserves input blocks and each contains at most one bad fixed site. The same holds for \(P^{-1}T\), since a cycle entirely on deleted sites would be an inverse \(P\)-cycle there. Hence deleting \(b\) bad sites drops both \(|P|\) and \(|P^{-1}T|\) by \(b\) and leaves \(|T|\) unchanged. The triangle inequality after deletion gives \(b\le 2m-|j|\).

Suppose \(J_i\) retains \((0\;6)\) and \(iW\) is good. The [phase-1 row](two-full-clocks-for-arbitrarily-many-cubic-registrations.md#the-ordered-equations-that-fail) at \(iW\) equates \(x_{i,0}\) and \(x_{i,6}\); the phase-3 row with \(kw_3=i\) then equates \(x_{iW,1}\) and \(x_{iW,5}\). These imply the phase-zero row at \(i\). Thus if \(a\) outer pairs are retained, at least \(a-b\ge |J_{\rm sleeves}|-2m\) rows can be removed together. In the \(91k\)-site family even taking a maximal \(J\) on the connector adds at most \(7k-1\) to its length. Avoiding the redundant rows would give \(|J|\le 31k-1\), already below the required \((63k-1)/2\). A repair in this model must change the restrictions on the three exceptional phases or change the routing formulas.

## The detour on all sites, for arbitrary sleeve widths

Consider now the [general extension](necessary-mixing-of-the-triples-in-a-cubic-extension.md) of \(n\) thirteen-site charts. Let \(P\) be the union of the \(Z\)-cycles, one per active name, retained there. There are \(m=12n\) such names. Each such cycle contains precisely its own active old site, called its root. Write \(N=|P|\), \(F=Z|_P\), \(G=W|_P\), and let \(e_0\) move only the old roots, by their full cyclic order among the target intervals in \(\ell\). On the abstract interval for a root \(i\), identify its first physical site \(iD^{-1}\) with \(i\), keeping its remaining satellite names unchanged. Then the physical successor after deleting the other intervals becomes \(F e_0\). In these coordinates the action of \(A=WD^{-1}\) from sources to physical targets is exactly \(G\). Consequently \(j=J|_P\) obeys
\[
                j\le F,\qquad j^{-1}\le H=G F e_0 G^{-1}.
\]
The products \(G\) and \(GF=Y|_P\) both cube to 1. From \(FGF=G^{-1}F^{-1}G^{-1}\) we see that \(FH\) is conjugate to \(F^{-1}(G^{-1}e_0 G)\). The latter is full: \(G\) preserves the old roots, so its second factor cycles a transversal of the \(F\)-cycles. Therefore the detour inequality gives
\[
                    2|j|\le N-m .
\]
Equivalently the excess length through \(j\) is exactly \(N-m-2|j|\). Unlike the four-phase product above, this all-phase product has no marked fixed sites to charge when \(N>1\).

There is a second bound for the connector \(C\), the complement of \(P\). Put \(F_C=Z|_C\), \(G_C=W|_C\). There is one old connector root in each old \(D\)-cycle, and every added connector site is fixed by \(D\). Again replace each old connector root \(i\) by its physical representative \(iD^{-1}\). The first return of the full physical clock on these representatives and the remaining connector sites is \(F_C\) itself. Indeed from such a representative the first \(\ell=DZ\) step ends at the numerical name \(iZ\). If it is an added connector site it already is its own representative. If it is an old connector root, traversal through the active intervals in that old \(D\)-cycle reaches its own physical representative before seeing any other connector representative. The same discussion starts at an added connector site because \(D\) fixes it. Thus \(F_C\) is full, and the pulled-back clock on connector sources is \(G_C F_C G_C^{-1}\). Applying the preceding cubing calculation with \(e_0=1\) shows their product is conjugate to \(F_C^{-1}\), which is full. Writing \(j_C=J|_C\), the connector detour gives \(2|j_C|\le |C|-1\).

Since \(J\le Z\) preserves every \(Z\)-cycle, the two inequalities add. For \(M=N+|C|\) total names, every numerically admissible extension of this type obeys
\[
                         2|J|\le M-12n-1 .
\]
This holds for every choice of phase lengths and routings. In the \(91k\)-site example it sharpens the connector capacity to \((7k-1)/2\). The all-phase detour by itself still permits the character-count threshold; its four-phase specialization excludes an entire class of ways of attempting to attain it.

## How frequently a seven-phase permutation must use the other three sites

Now allow every \(J_i\) to be arbitrary, keeping the seven-phase routings with commuting \(R,L\). Let \(e'\) count sleeves that move phase 3 or fail to preserve \(\{0,6\}\) as a set. In every sleeve replace \(J_i\) by its first return on the four phases \(1,2,4,5\); write \(j_4\) for their union. Deletion commutes with conjugation along the bijection \(A\) between these selected source sites and target slots. Thus the first four-phase detour proof still applies, giving at most \(2m-|j_4|\) bad sites for this reduced permutation.

Let \(a\) count retained outer pairs in the clean sleeves. Then \(|J_{\rm sleeves}|\le |j_4|+a+3e'\), because deleting three sites from the cycles of a permutation drops its transposition length by at most three. A clean retained pair at \(i\) gives the earlier redundant row unless at least one of the following happens: the reduced source \(iW\) is bad, the actual sleeve at \(iW\) is exceptional, or the sleeve at \(iw_3^{-1}\) is exceptional. Indeed good, clean \(iW\) gives the required phase-1 equality, and clean \(iw_3^{-1}\) has phase 3 fixed where the phase-3 row is used. Since \(W,w_3\) are permutations, the last two exceptions remove at most \(2e'\) possible witnesses. Hence for unrestricted local \(J_i\) at least
\[
                  |J_{\rm sleeves}|-2m-5e'
\]
phase-zero rows can be dropped together. For the \(91k\)-site parameters the connector length is at most \((7k-1)/2\), whereas the ternary count requires total length at least \((63k-1)/2\). Passing therefore needs \(e'\ge 4k/5\), with \(m=12k\).
