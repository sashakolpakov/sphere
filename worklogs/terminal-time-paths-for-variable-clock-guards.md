# A terminal chart for the two variable ordered partitions

Consider the [localized guard family](separating-clock-banks-at-several-selected-sites.md) of \((R!/\prod_t k_t!)^2\) distinct portal orders. Its \(m\) nonempty batches have sizes \(k_t\) summing to \(R\), and the identity host has \(H=2R+4m+2\) old generators. There is a terminal chart whose exact cost uses differences of temporal paths along the *initial* high path. This gives a sufficient condition independent of the sum of the successive cut prices.

Use the notation \(n=R+2m\). The natural bank occupies old slots \(1,\ldots,n\). Its selection run, clocks and parking slots have respective lengths \(R,m,m\). The outer bank starts at \(n+1\), with clocks of length \(m\) followed by the outer selection run of length \(R\). The original tail from \(n+m+R+1\) through \(H\) has no selected sites. Write \(T(g)\) for the use time of an old slot, including its clock or parking time as appropriate, and set \(T(g)=m+1\) throughout the unused tail.

Retain the raw basis until all insertions are complete. Use consecutive fresh letters \(y_{t,s}\), \(1\le s\le 2k_t+1\), for the prefix coordinates in batch \(t\), setting \(y_{t,0}=1\). For each old \(g\), let \(s_t(g)\) be the number of batch-\(t\) labels strictly preceding its gap on its own bank, including all labels at literal outer-first for the outer bank. Take the outer convention for the unused tail. Set

\[
 D_0=1,\qquad D_g=\prod_{t<T(g)} y_{t,s_t(g)}
 \quad\text{in increasing time},\qquad F_g=D_{g-1}^{-1}D_g.
\]

In particular \(D_H=\prod_{t=1}^m y_{t,2k_t+1}\). Each unused inverse outer prefix, or either endpoint of an unused natural gap, acquires precisely the current inverse low prefix on its right at each insertion. This follows from the two-bank prefix identity; all earlier suffixes and active words are preserved before any basis change. Hence at its own use time the raw coordinate of \(g\) is \(x_gD_g\). Apply \(x_g\mapsto x'_gD_g^{-1}\) at the end, fixing the low letters. This is a free-basis change, and the final baseline \(x_HD_H\) becomes \(x'_H\).

The explicit fresh words now have total weighted length \(16k+12\) in a batch of size \(k\). Omitting the batch index, the \(I_i\) actives are \(y_{i-1}y_i^{-1}\) and their natural neutral pairs are \(x'_{u_i},(x'_{u_i})^{-1}\). These contribute \(4k-2+2k\). The clock active is \(x'_b y_k y_{k+1}^{-1}(x'_b)^{-1}\) and its two neutrals are the two inverse differences of \(x'_a,x'_b\), contributing 12. The \(J_i\) actives have the analogous length four and contribute \(8k\); their \(k+1\) shared parking neutrals are the successive length-two differences on the cyclic list \(p,v_1,\ldots,v_k,p\), contributing \(2k+2\). These words all arise in previously empty natural gaps. Every original active retains its old high letters and acquires precisely its intervening \(F_g\), also for \(g=1\) with \(x_0=1\). Thus the exact inventory is

\[
                 W=4H-1+16R+12m+2\sum_{g=1}^H |F_g|.
\]

Within either length-\(R\) selection run, adjacent old sites have identical low prefix factors for every \(t<\min(T(g-1),T(g))\). No old site lies strictly between them and neither has been selected in those rounds. Consequently \(F_g\) is a path of increasing temporal letters or its inverse, of length at most \(|T(g)-T(g-1)|\); some temporal factors can be empty on the natural side. The remaining \(F_g\)'s have total length at most \(8m\). Indeed the successive three clock or parking chains have prefix coordinates formed by taking the first \(j-1\) entries of a single timeline in each chain. Within the chains the total is \(3(m-1)\). The end of the natural run and the ends of the first two chains each return to an empty initial prefix. The start of the outer selection run is a prefix of the same timeline as the outer clock chain. Its last site has an initial prefix of \(D_H\), followed by the constant tail. These five junction costs are each at most \(m\), and the first natural site has empty prefix. This description shows that even outside the runs each nonempty \(F_g\) is an increasing temporal path up to inversion.

## Cancelling successive temporal letters

Normalize paths by inverting each negative \(F_g\). For every consecutive letter pair \(a,b\) in their increasing orientations, add one to \(w(a,b)\). Every such link goes strictly forward in time. For each \(b\) that has incoming traffic choose \(P(b)\) maximizing \(w(a,b)\), and define

\[
 M=\sum_{b}\left(\sum_a w(a,b)-\max_a w(a,b)\right)
\]

with a zero contribution when all entries vanish. Send \(y_b\) to \(z_{P(b)}^{-1}z_b\), using just \(z_b\) at a root. This is an automorphism because the parents precede their children and the original letters can be recovered in time order. In either orientation of every temporal path its selected consecutive links telescope. The sum of the new path lengths is at most \(2\#\{g:F_g\ne1\}+2M\). The explicit low actives contain \(2(4k+1)\) weighted low occurrences per batch, each of which acquires at most one extra letter. Therefore the resulting certified chart has inventory at most

\[
                  4H-1+24R+14m+4\#\{g:F_g\ne1\}+4M.
\]

One may also apply the [unoriented maximum-weight forest chart](forest-bases-for-historical-matching-adjacencies.md) to these temporal links: assign the right end of the earlier letter to the left end of the later letter along each chosen link. Its selected forest gives the same length estimate with its own omitted weight. The parent choice above gives a directly computable instance. A stock with an unbounded logarithmic count divided by \(R+m+M\) would imply superexponential growth. No such estimate follows here for balanced or unequal batch sizes.

The [checker](verify_terminal_clock_guard_paths.py) independently constructs the unsheared two-bank cohorts, removes the old tails, verifies the literal prices and time paths, inverts the new basis generator by generator, decodes both ordered partitions and compiles both charts. It checks all nine three-site schedules with batch sizes one and two, as well as two schedules with unequal sizes over three and four rounds.

## What unequal sizes can certify before the temporal basis change

Let \(B\) be an upper bound on the sum of the original \(|F_g|\). Uniformly over the positive batch sizes at fixed \(R,m\), the number of pairs of ordered partitions at that budget is at most

\[
                    4^m\,m\,15^{R-1}\binom{B+2R}{2R}.
\]

To see this, read the successive batch times of the natural selection sites in their spatial order. For a change from \(\alpha\) to \(\beta\), let \(d\) count previously encountered distinct times strictly between them. Every one of those times already had at least one selected site strictly to the left of both current sites. Its prefix is therefore nontrivial and contributes a letter in the temporal difference at this adjacency. Thus \(d\le |F_g|\), including at the first occurrence of \(\beta\).

Give the shape of the binary search tree obtained by inserting times in order of first encounter on this run. Its inorder identifies each time in \(1,\ldots,m\), and its root gives the first time. Each transition has five possible types: repetition, or a choice of increasing or decreasing direction together with whether the next time is previously encountered. For a previously encountered target the direction and \(d\) name its position among the known times. For a new target they name its gap among the known times. The next insertion into that gap is the root of its as-yet-unvisited subtree in the given tree, identifying that time too. On the outer run all temporal factors are nontrivial, so the jump magnitude is exactly \(|F_g|\). Give the initial time, a direction or repetition flag, and this magnitude per transition. Across both runs the nonnegative integers sum to at most \(B\). Counting their choices by stars and bars, the tree shapes by \(4^m\), and the transition types gives the bound.

As \(m\le R\), the logarithm is \(O(R[1+\log(1+B/R)])\). Thus changing the batch-size distribution by itself cannot make log count grow faster than the cost of the raw time paths. The smaller cost after telescoping depends on omitted temporal traffic, which this encoding does not price.
