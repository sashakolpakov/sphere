# Oppositely oriented coset banks with two seam returns

Write the $k=2b$ numerical sites as two consecutive banks of length $b\ge3$. Let $\pi$ preserve each bank and reserve its first and last sites as fixed guards. In degree $222k+44$ there is a three-involution mother action whose filled stabilizer is $F(A_0,\ldots,A_{k-1})$. Between every corresponding pair of unreserved sites $i,b+i$ it has two oppositely directed neutral Schreier edges incident at the old charged junctions. More generally the bulk edges can realize any partial matching noncrossing in first-bank-forward, second-bank-backward order together with the fixed guard pair below.

When the bulk permutations agree after translation by $b$, each pair of corresponding owner names can be individually identified by a bounded-length first return. The comparisons coexist with the direct negative returns on each bulk and the independently chosen geodesic-displaced negative returns on each bulk. Thus if their common permutation is $p\in S_{b-2}$, the bulk presentation is exactly
$$
  \langle A_1,\ldots,A_{b-2}\mid W(p), W(\lambda_+^{-1}p), W(\lambda_-^{-1}p)\rangle ,
$$
after four additional bounded guard returns described below. The parameters $\lambda_+,\lambda_-$ are independently geodesic from the identity to the reverse numerical cycle on the bulk. The equality at owner $i$ reads $A_i^+(A_i^-)^{-1}$ regardless of the location of $p(i)$. Additional families require their own simultaneous-turn checks. [Coset arrays, guards, group and return verifier](verify_opposite_bank_transports.py)

## Reversing a bank

Start from the [degree-182k free action](geodesic-transports-on-the-packed-cosets.md). Set $m=b-1$. The packed permutation $\lambda$ exchanges guards $0,m$, fixes guards $b,2b-1$, and acts by the two chosen geodesics in the open banks. Its blocks are noncrossing and inherit decreasing cyclic order. Keep $e,t$ and replace $r$ by its inverse at every physical visit in bank two. Since $\pi,\lambda$ preserve both banks, matched rotations are reversed at both ends or at neither. The identity $trt=r^{-1}$ persists and the signed $te$-rows are untouched.

Each pivot visit has 54 darts and two external $e$-ends, and each packed visit has 128 darts and two external ends. Temporarily fix these ends under $e$. At an ordinary pivot the ends lie in distinct $re$-cycles of lengths 8 and 2. At pivot zero they lie in separate native components with exposed cycles of lengths 1 and 2. Each packed visit has one exposed 20-cycle containing both ends. These finite tables are read on the original rotations with the two external ends fixed; re-registration of the packed pairings changes only $t$. The visit components form a path opened by the split at pivot zero. All are planar by restriction of the original native diagram. Restoring an external pair joins two components and their exposed cycles. Reversing rotations on entire visits preserves their counts and connectivity, hence the connected preserved anchor has sphere Euler characteristic.

Move each corner $d$ at a reversed rotation to its former successor $r(d)$, and leave the other corners in place. The new edge reversal transports the old $rt$ through this bijection. Within each reversed visit all private incidences keep their signed path words with opposite cyclic order. On an ordinary junction the packed visit supplies the charged incoming port and both pairs of packed-lane ports, while the adjacent pivot faces each supply a single stem or back port. The restricted junction order is consequently reversed exactly in bank two. The two-end tables describe the exceptional guard and end visits as well.

## A single seam with two calibrations

Use all $S,N$ paths as the neutral numerical tree. At each junction the sector containing the incoming charged arrow is on its forward contour through bank one and its backward contour through bank two. Designate its preceding tree dart as a station. Designate also the other sector of the seam junction $m$, writing $B$ for this second station. The cyclic list is
$$
               0,1,\ldots,m,\quad 2b-1,2b-2,\ldots,b,\quad B .
$$
The far-end leaf has only one tree corner. The words on contour segments between stations are all trivial: the segments traverse complete neutral stems and back paths in either direction.

Prefix the matching transpositions by the requirement that $0,b$ form another matched pair. Complete the resulting list to a shortest factorization of the reverse cycle on the $k+1$ stations. Before its $k$ factors insert $(m,B),(m,B)$, preserving the product. Use the [serial bivalent units](a-transposition-tree-of-neutral-schreier-transports.md) for every factor. Call the positive names at $m$ of the two extra factors $U,V$. The zero-arm rows make their partner names at $B$ their inverses.

On the inner side, both turns of the seam are on one auxiliary vertex: its outgoing contour slots follow the full restricted rotation of the original tree at that vertex. Take the inner positive dart of factor one at $m$, followed by the inner positive dart of factor two at $B$. The two turns each use consecutive factor units in the same station interval, hence do not alternate. This two-edge return reads $UV^{-1}$. After imposing it the first two factors contribute $UV^{-1}$ or $U^{-1}V$ at the affected starts of the one-arm words and nothing elsewhere. They disappear. The remaining shortest factorization kills every ordinary new name by its transposition tree. Exactly one additional free letter $U=V$ remains at this stage.

On the exposed side, take the surviving second packed lane of the reserved transposition $(m,0)$ from $m$ to zero, the neutral guard spoke from zero to $b$, then the stem and back path of guard owner $b$ to $B$. These paths have lengths 2, 1 and 8 and total trivial word. They reach the backward side at $B$ because guard branch $b$ is in the reflected bank. Close the circuit across the seam spoke from the first factor. Its sole nontrivial letter is $U^{\pm1}$. There is one turn at each vertex on this guard circuit and it uses the opposite side of the units from the inner calibration. It therefore kills $U$ without any old relation. All exterior turns along this circuit occur at reserved junctions or within the guard paths.

The tree costs $32k$ contour darts, the factors $8(k+2)$, and the two additional returns $2(2+12)$. Together with the free source this gives degree $222k+44$. Marking the finite insertion roles, the guards and the old darts, then suppressing the additions and reflecting the second bank again, recovers the original registration with at most exponential ambiguity.

## Comparing the owner names

Use the translation pairing on all interior sites. With $a,b'$ the outgoing and incoming packed negative ends and $A,B'$ the outgoing and incoming matching ends, the first bank has cyclic order
$$
                      (S,a,b',X,N,B',A).
$$
In bank two, reversing the local orientation for comparison yields $(S,a,b',X,N,A,B')$. Both are read from the two original tree sectors and the consecutive negative and positive ends of the active bivalent unit. Thus the matching ends nearest to $S$ are opposite on the two banks. The two paths across them can join stem to stem and charged end to charged end.

For an interior first-bank owner $i$, follow $S_i,X_i$ to its matched junction, reverse the outgoing spoke at its second-bank counterpart, reverse $X_{b+i},S_{b+i}$, and finally reverse the outgoing first-bank spoke at $i$. This gives a separate word $A_iA_{b+i}^{-1}$. The two numerical matches occur at $i$ and at $\pi(i)$; the target disappears from the word.

Use tags $m,0,1$ for comparison, direct negative and displaced negative. On first-bank oriented stems and charged edges put $(m,0,1)$, using its reverse in bank two and on mates. The displaced negative uses $a,b'$, the direct negative joins $S,X$, and the comparison uses the sector on the opposite side in each bank. These turns nest at each junction. At the private branches the three pairs of copies join in opposite orders. They therefore give simultaneous actual first-return circuits, accounting for exactly the claimed relations after identifying the names. The signed equality uses eight path steps per pair; the two negative families cost at most three and five steps per bulk site, respectively. The final degree including all these returns is at most $222k+44+48(b-2)$.

## Closing the four guards

The four free guard names before the final step can all be killed without dropping any bulk return. Here is a native dart certificate, using the zero-based numbering of the [array verifier](verify_opposite_bank_transports.py). Let $I(d)$ be the incoming contour slot at tree dart $d$. Let $U(t,h)$ be offset $h$ within factor unit $t$, numbering factors and offsets from zero, with the four darts at the first endpoint followed by the four at the other. Let $C(a)$ be slot $a$ of the two seam pin insertions considered as one consecutive list of darts. Write $S_i^j,N_i^j$ for the zero-based $j$th old reflected path dart, and $D_i$ for the original positive role-6 colour-0 dart numbered $3\,\mathrm{site}(6,i,\pi)$ before any reflections.

| Guard | Oriented darts after installing the bulk systems |
|---|---|
| $0$ | $I(S_0^0),I(S_0^1),I(N_0^0),C(26),C(4),U(b+1,7),U(2,7)$ |
| $m=b-1$ | $I(S_m^0),I(S_m^1),X_m,U(1,3),U(0,7)$ |
| $i=b,2b-1$ | $S_i^0,S_i^1,D_i$ |

Use the matching prefix ordered by increasing first-bank site, followed by sorting the remaining station values from the first station onward as in the checker. In particular unit 2 is the guard pair $(0,b)$, and the first completion factor $b+1$ pairs $b,B$. Before that completion starts, the image of the first station is $b$ while the reverse cycle requires the last station $B$. These unit addresses and the cyclic orders at all four reserved sites are consequently independent of the bulk permutation and of both bulk geodesics. None of the bulk paths enters a guard site. For each displayed path the mate of a dart and the next listed dart lie on the same refined vertex, and its reduced word after the seam substitutions is precisely the positive guard letter. The only common edge belongs to the first and second walks. At its dart used in the second walk place the second-walk copy first, and reverse the copy order at its mate. The returns then nest at all their turns. This is a check on the four fixed visit templates and the two named serial units, with the complete incoming, outgoing and mate checks given in the verifier. They add 36 darts. Thus the total size for the stated presentation, including guard closure, is at most $222k+80+48(b-2)$.
