# A ten-dart inverse for arbitrary single-letter mirror caps

Take the [single-letter construction on a mirror bouquet](single-letter-eliminations-and-four-step-cap-bridges.md), allowing any input permutation, elimination order, live copy, and simple zero return. Let \(L\) be the sum of the numbers of reduced bands used. The number of different input bank permutations permitting such a history with total cost at most \(L\) is
\[
                                \exp(O(m+L)).
\]
The estimate concerns this specified sequence of signed caps. Its scope includes routes through the cap disks created at earlier stages.

## The paired start

Let \(F\) give the successor of a dart in its disk and \(Q\) its band mate. At every as-yet-unused letter occurrence there are consecutive upper darts \(u,e,v\) and consecutive lower darts \(Qv,e',Qu\). The two rungs continue to be mates across the banks, even if one has been cut and a facing copy must be used. Indeed at a previously used rung immediately preceding a live dart its last copy still precedes the unchanged dart, and across the band that last copy pairs with the first copy at the other side. The argument with first and last interchanged applies to a following rung. Both live copies are avoided by every earlier cut. The statement is symmetric in the names of the banks.

Consider now the turn on a new curve whose arrival \(e\) is the chosen live dart. Let \(f\) and \(b\) be the corresponding inner spokes of the front and back caps. Perform the following word **from left to right** on the new darts:
\[
                 Q\,F^{-1}F^{-1}\,Q\,F^{-1}F^{-1}\,Q\,F^{-1}F^{-1}\,Q.
\]
Starting at \(f\), the first mate reaches the outer spoke. Its predecessor is the first copy of \(e\); its predecessor is the last copy of \(u\). The next mate reaches the first copy of \(Qu\). The two predecessors run through the untouched dart \(e'\) to the last copy of \(Qv\). Its mate is the first copy of \(v\), whose predecessor is the last copy of \(e\). The predecessor of this last copy is the outer back spoke at the same turn. The final mate reaches \(b\). A rung unused by this cut is its own first and last copy in this description. The calculation permits the other turns of the curve to pass through either facing rung. [Check on the full signed cut table](verify_mirror_pivot_dart_handshake.py)

## Reversing one cut with bounded connected edits

Represent each dart by a bounded-degree vertex carrying its rotation successor, predecessor and mate. Starting nondeterministically at the appropriate \(f\), follow the ten-step word and install one temporary pointer edge between \(f\) and \(b\). This is a connected bounded-size operation. Move its two ends around the cap cycles in opposite orders. At each pair of corresponding spokes their mates reach the two exterior sectors. On the front sector the predecessor and successor of that outer spoke are the first arrival and last departure, respectively. On the back they are the first departure and last arrival. Add temporary ties between the two copies of each of these old darts, marking the first and last roles. Using the pointer and its bounded neighbourhood one can advance it by one turn and add these ties in a constant number of bounded connected edits. A starting marker detects completion.

Remove the two fan lists and their outer spokes. The surviving successor out of every last copy points to the first copy of the old successor, and an uncut dart serves as both copies. Erase the temporary turn successors from first to last. Identify the two copies of each old dart along its marked tie. For an old used band the two surviving mates now give duplicate mate links between the same endpoints; retain one. This restores exactly \(F,Q\) before the cut. The marked ties keep each individual merge local. Singleton cap lists, loop bands and repeated vertices use the same edit with coincident roles, with only boundedly many local patterns. All temporary vertex degrees and all label alphabets are bounded independently of \(m\). The inverse uses \(O(1+\ell)\) connected edits for an \(\ell\)-band cut.

## Counting

The initial ribbon surface has genus \(m\). For example, each of its \(2m\) faces follows one live band, one facing rung, the opposite bank's live copy in reverse and the other facing rung. Its two disks and \(4m\) bands give Euler characteristic \(2-2m\). At each cut the word is still a free generator in homology, so the curve is nonseparating on the connected surface. The final ribbon is a connected sphere of \(O(m+L)\) darts. Rooted planar maps of this size with a fixed finite palette have an exponential inventory.

From any such final map all successful inverses lie among the endpoints of \(O(m+L)\) bounded connected edits in a fixed finite graph grammar. The [connected graph-grammar bound](../sphere-pachner-encoding.md) gives \(\exp(O(m+L))\) possibilities. This is the same counting mechanism as in the [planar router inverse](permutation-cost-of-a-split-path-with-two-cone-fans.md); the ten-dart word supplies the necessary local starting registration in the actual signed mirror chart. In the restored initial two-disk graph the live loops pair the occurrence slots. Choosing the upper disk, first opening and read direction recovers the named bank permutation at polynomial cost. This proves the estimate without recording the chronological order chosen by a successful history.
