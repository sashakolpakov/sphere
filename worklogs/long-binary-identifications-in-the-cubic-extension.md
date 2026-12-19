# Long chains of binary identifications in the cubic extension

Fix $Y,Z$ on $[n]$ as in the [cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md), and count $K$ satisfying $K^2=YKZ$. We use the raw three occurrences of each row
$$
                            x_i x_{Ki} x_{Zi}^{-1}=1.                 \tag{1}
$$
A **binary identification** comes from deleting one already killed occurrence in a row. The other two occurrences then identify signed letters. An identification between $x_u^\alpha$ and $x_v^\beta$ includes the one between their inverses. One may follow arbitrary chains of identifications. Use a forest on the underlying letters, adding an identification only when it joins two different components. A component therefore has a consistent choice of signs, up to simultaneous reversal.

Start with no killed letters. Permit these deductions in arbitrary order.

* Kill a letter when the other two occurrences of a row are killed.
* Add a binary identification as above.
* Kill one occurrence of a row when the other two cancel by the identifications. This includes literal inverse occurrences, with a chain of length zero.

A kill always concerns a previously unkilled letter. It is also permissible to kill a whole identified class after killing one member. This follows by the first rule along its tree. The rules are sufficient for triviality when they kill all letters. Any redundant identification consistent with the existing signs can be discarded. In particular, there is no restriction on how many times an earlier identification may be used. We do not use a self-inversion $x=x^{-1}$ to deduce $x=1$.

**Bound.** For any $2\le d\le n$, the number of extensions admitting a complete deduction is
$$
                  \exp O\!\left(n\log d+\frac nd\log n\right).       \tag{2}
$$
Taking $d=\max(2,\lceil\log n\rceil)$ gives $\exp O(n\log\log(4n))$ for $n\ge 2$. Arbitrary initial assignments for $s$ more letters can be admitted at a factor $s!\exp O(n)$ in this count, in which case a deduction need only work after killing these letters. The bound does not require an estimate for the sum of chain lengths. In contrast, the [direct path estimate](recovering-the-cubic-extension-by-schreier-paths.md) is exponential when that sum is linear.

## Two copies of the forest

Use known sites $O_i,I_i$ with three ports each. The fixed links are
$$
                      O_i O_{Zi},\qquad I_j I_{Yj},\qquad O_j I_j .
$$
A loop has two different ports, and incoming and outgoing ports are distinguished even in a two-cycle. The missing matching is $M(O_i)=I_{Ki}$. Traversing this match forward reads $x_i$, backwards $x_i^{-1}$. At $O_i$ the outgoing $Z$, incoming $Z$ and vertical ports correspond, in order, to the vertical, outgoing $Y$ and incoming $Y$ ports at $I_{Ki}$. This correspondence is known even before the mate is known.

The alternating walk at row $i$ is
$$
 O_i\xrightarrow{M} I_{Ki}\longrightarrow O_{Ki}
 \xrightarrow{M} I_{K^2 i}\longrightarrow I_{KZi}
 \xrightarrow{M} O_{Zi}\longrightarrow O_i .
$$
Here $K^2 i=Y KZi$. Every fixed link occurs once over the rows, and each matching port correspondence occurs once. Reverse walks and cyclic shifts are allowed.

In a selected binary row, bypass its deleted occurrence by following the two adjacent fixed links through that matched pair of ports. This gives a link between two surviving sites. The other link between surviving sites is a single original fixed link. If the binary row is $x_u^\alpha x_v^{-\beta}=1$, its two links join the start sites of $x_u^\alpha,x_v^\beta$ to one another and the two end sites to one another. Their ports correspond across $M$. Thus the selected links on the sites give **two copies of each identification tree**, exchanged by $M$. This is true in the final forest, retaining the links even after their letters have been killed.

Record a constant amount per port to distinguish unused links, single links, and the outer and bypass ends of the two links through a deleted occurrence. A single link is visible immediately. A bypass is readable in either direction as soon as its deleted letter has been installed. Once both links are readable and one endpoint's mate is installed, the opposite port on this mate determines the other link and hence the other endpoint's mate. Retry this transfer whenever a new match is installed. It never requires knowing the list of rows or the forest in advance.

## Local addresses in small trees

Cut the forest on letters into pieces of at most $d$ vertices by removing $O(n/d)$ edges. Indeed its degree is at most three, since each occurrence supplies just one port on either site. Root each nontrivial tree at a leaf. Repeatedly take a deepest vertex whose remaining subtree has more than $d$ vertices. One of its at most two child subtrees has size at least $d/2$ and at most $d$. Cut off that subtree. The final small remainder needs no further cuts.

Mark both copies of every cut edge at their ports. Give the true matching for both endpoint letters of each cut edge as extra initial assignments. Their total cost is $O((n/d)\log n)$ bits. These assignments are only for decoding, with no change to the algebraic witness.

In each of the resulting site trees give the sites local numbers in a depth-first preorder. Record each site's number. On every uncut incident tree port record the set of numbers reached on its side of the edge, looking from this site across the edge. It is an interval or the complement of an interval in the local numbering. This costs $O(\log d)$ bits per site, including the tree size. The labels refer to the final trees. In particular, a path to a specified local number can be followed one port at a time, suspending at any unreadable bypass, even when other branches are still invisible.

## Recovery

For each noninitial letter $i$, mark at $O_i$ the port used by its killing occurrence. Traverse its row in the direction in which this occurrence ends at $O_i$. Give one of the following instructions.

* If the other occurrences are already killed in the witness or if the identification path crosses a cut, use an ordinary three-link read. Follow the fixed link at this port, the matching at the next occurrence, the next fixed link, the matching at the last occurrence and the final fixed link. The result is $I_{Ki}$. Suspend if either match is unavailable.
* Otherwise the row in this direction is $x_i^{-1}x_u^\alpha x_v^\beta=1$ and the identification gives $x_u^\alpha=x_v^{-\beta}$. The first fixed link from $O_i$ leads to the start site of $x_u^\alpha$. The end site of $x_v^\beta$ lies in the same uncut tree. Record its local number and the final fixed port there. Follow the tree to that number, then its specified fixed link to $I_{Ki}$. This also works if the path is empty.

Both instructions use $O(\log d)$ bits. All completed reads and transfers are correct by the fixed port correspondences and the true local addresses. For progress, consider the earliest uninstalled kill in the original deduction. Every bypass on its witnessing identification path is then available in both copies. In the cut case, the initial assignments on a crossed edge propagate along that path in both directions, so the ordinary read becomes available too. In the uncut case the indicated local path is readable. Thus repeated scans finish. No names of intermediate letters, deduction order or activation times are sent.

Summing the costs proves (2). If desired one can refine the $n\log d$ term by charging each site the logarithm of one plus its own piece size. In particular consistently small components cost only linearly. The estimate does not extend by this proof to arbitrary consequences of (1).

## Charging only additional cancellations

There is a sharper bound in the actual sign pattern of (1). Call a pin by a cancelling pair a **cancellation**, allowing a length-zero path. Count it against the identification tree containing that pair, which need not contain the letter being killed. If a tree $C$ is used $h_C$ times this way, put
$$
                         e=\sum_C\max(0,h_C-1).
$$
Over all witnesses with $e\le E$, the count is at most
$$
                    \exp O\big(n+E\log\log(4n)\big).                 \tag{3}
$$
To prove this, give one cancellation per nonempty list by an ordinary path word. Such a path has two fixed end links and uses at most three steps per tree edge, including a step across an earlier match at each bypass. The sum of these lengths is $O(n)$, since distinct trees have disjoint vertices. An ordinary kill with two previously killed occurrences also costs a bounded number of steps.

There remain $e$ extra cancellation paths. Mark their two endpoint sites and project the marks onto the letter trees. Cut by the previous rule with **number of marked vertices** in place of size. This needs $O(e/d)$ cuts. Indeed at a deepest vertex with more than $d$ marks in its subtree at most one mark is at the vertex itself, so one child carries at least $d/2$ marks. Seed the cuts as before and use ordinary reads for extra paths crossing a cut.

On each uncut site tree retain only the minimal subtree connecting the marked sites. Mark its ports with constant cost. Suppress all unmarked vertices of degree two in it. The remaining vertices are the marked sites and at most as many branch vertices, so there are $O(e)$ in all and $O(d)$ per piece. Use the local interval addresses only there. At an unmarked degree-two site simply continue along the other retained edge. Singleton subtrees allow a path starting and ending at the same site. This gives cost
$$
                       O(n+e\log d+(e/d)\log n).
$$
The previous progress proof applies unchanged, establishing (3).

To read (3) in terms of signs, use a witness which kills each identified class together and adds forest edges only between live classes. A new binary row touching a killed class can instead kill its other member immediately. In a binary row call the deleted occurrence the single occurrence, and in a cancellation row call the newly killed occurrence the single occurrence. Use the signs **as written in (1)** before any row reversal or letter inversion. Let $b$ count those binary or cancellation rows whose single occurrence is negative.

The forest rows and cancellation rows are distinct. A forest row always has its deleted occurrence already killed and can thereafter be used for propagation along that identification. A cancellation leaves its two other occurrences already identified, so the same row cannot subsequently merge two live classes. After a cancellation the single occurrence is killed, so it cannot serve in another cancellation between live letters. Use the ordinary rule whenever the other two occurrences are already killed.

In a tree $C$ on $p$ letters, its $p-1$ forest edges and $h_C$ cancellation pairs each use two occurrences in $C$. If the single occurrence is positive, this pair uses exactly one negative occurrence. In the full table there are only $p$ negative occurrences on these letters because $Z$ is a permutation. Hence
$$
                      p-1+h_C\le p+b_C,
$$
where $b_C$ counts the negative singles paired in $C$. Summing gives $e\le b$. In particular even arbitrarily long chains give an exponential bound when $b=O(n/\log\log(4n))$. For $b=0$ each tree supplies at most one cancellation, so the linear path bound alone suffices.
