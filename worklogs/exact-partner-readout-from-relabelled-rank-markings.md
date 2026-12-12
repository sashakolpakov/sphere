# Recovering every contact from repeated sphere rankings

A sphere marking can supply a weak order of the target sites at each source. A contact can rank well even if its route shares a hub with many other routes. There is a way to turn a sufficiently informative family of these markings into a sphere from which **every original partner** can be read. This uses repetitions on relabelled copies of the input and a correction recorded in the sphere. The construction specifies the size of that correction as well as the cost of the copies.

Use natural logarithms. At each sufficiently large power of two \(m\), suppose a set \(A_m\) of at least \(m!\exp(-Bm)\) permutations admits marked sphere records of size \(Dm\), where \(B,D\) are absolute constants. A record determines the two indexed banks and its rankings. For a target \(t\) let \(r(i,t)\) be its rank at source \(i\), placing ties at their last position. Choose one record per member \(\rho\) of \(A_m\). The hypothesis on those records is
\[
 \frac{1}{|A_m|m}\sum_{\rho\in A_m}\sum_{i=1}^m
             \log\frac{m}{r_\rho(i,\rho(i))}\ \ge\ \mu_m .
\]
The estimate is averaged over both inputs and sites. Finite simplex roles are allowed. Auxiliary index data of at most \(O(m)\) bits can also be recorded physically on each sphere. For example, naming \(O(m/\log m)\) anonymous packet hubs costs \(O(m)\) bits. The chosen rules and finite codebooks are fixed for each size before encoding any input.

For \(\mu_m\ge16\), one can read at least half the partners of **any** permutation of \(m\) from marked sphere letters and a binary correction of total size
\[
                       O_{B,D}\!\left(m\left\lceil
                                \frac{\log m}{\mu_m}\right\rceil\right).
\]
If \(\mu_m\ge c\log^*m\) at all sufficiently large powers of two, the complete permutation on \(j=2^h\) is recoverable in an uncoloured sphere with \(O(j\log j/\log^*j)\) tetrahedra. In particular the ranks need only give this small mean saving for an \(\exp(-O(m))\) fraction of the inputs. The [one-sphere counting estimate](partner-ranks-from-overlapping-sphere-markings.md) gives the corresponding counting implication directly. Here the extra markings give an exact decoder for each specified permutation.

## A correction for half the rows

Fix the input \(\pi\). Choose independent uniform permutations \(\alpha,\beta\) of the two sets of names and submit \(\rho=\beta\pi\alpha^{-1}\). Conditional on \(\rho\in A_m\), the permutation \(\rho\) is uniform in \(A_m\), and \(\alpha\) is still independent and uniform. Read the ranks at \((\alpha(i),\beta(t))\). For the true partner \(t=\pi(i)\) the log score \(X=\log(m/r)\) has mean at least \(\mu_m\), the same for every fixed row \(i\). Since \(0\le X\le\log m\), its variance is at most \((\log m)\mathbb E X\).

For a false partner \(t\ne\pi(i)\), conditional on \(\rho\) and \(\alpha(i)\), the column \(\beta(t)=\rho(\alpha(\pi^{-1}(t)))\) is uniform on the remaining \(m-1\) columns. In every row \(\sum_t(m/r(i,t))^{1/2}\le 2m\), by summing the inverse square roots of the sorted positions. Hence \(\mathbb E e^{X/2}\le4\) for every false partner when \(m\ge2\).

Take \(L=\lceil128\log m/\mu_m\rceil\) independent copies, conditioning each on a successful submission. Give every candidate the sum of its log scores. For each row the probability that its true score is below \(L\mu_m/2\) is at most \(4\log m/(L\mu_m)\le1/32\), by the variance bound and independence between copies. For each false partner the probability of reaching that threshold is at most
\[
                4^L e^{-L\mu_m/4}\ \le\ e^{-L\mu_m/8}
                    \ \le\ m^{-16}.
\]
The first inequality uses \(\mu_m\ge16\). The expected fraction of rows on which the highest score, with a fixed tie rule, gives a wrong target is at most \(1/32+m^{-15}\). Thus with conditional probability at least one half the choices give correct answers on at least \(m/2\) rows. The encoder marks exactly \(m/2\) correct rows with an \(m\)-bit mask. Their partners are distinct and the two ordered complements give the next input. Only the encoder needs to know where the decisions were correct.

## How to store the relabellings

A menu entry consists of the \(L\) pairs of relabellings. For the fixed input \(\pi\), an independent random entry both submits successfully in every copy and recovers at least \(m/2\) correct rows with probability at least \(u=e^{-BmL}/2\). Using \(\lceil(\log(m!)+1)/u\rceil\) independent entries and a union bound gives a menu that contains a successful entry for every input. Its index costs \(O(BmL+\log(m+1))\) bits. One fixed menu suffices for the entire family at size \(m\). For explicit finite input libraries the lexicographically first successful menu is found by finite search. This is a size bound and the search can be very large. There are no input-specific relabellings outside the archive.

The encoder records the menu index, the \(L\) individual sphere records, and the mask. During decoding the index specifies all relabellings. The recovered records determine every score by integer rank products, so comparing scores needs no numerical tolerance. Repeat on the remaining \(m/2\) rows and columns in their inherited orders. Bounded sizes use a fixed literal code.

Make the bits into flagged sphere letters using two distinct fixed sphere types, with a fixed separator or length convention. Each bit costs an absolute number of tetrahedra. Flag each raw rank sphere and enumerate its cells by traversal from its ordered tetrahedron, exploring the numbered faces in order and transporting the corner order at first discovery. This indexes local incidences even on a generalized face table. Its bounded palette now costs \(O(m)\) literal bits alongside the raw sphere. A naming of selected hubs can specify their indices in this same traversal. The recoverable word of flagged spheres combines every letter in a single sphere at four additional tetrahedra per letter. Encode its one distinguished flag by fixed-role subdivision if an exact inverse on unflagged spheres is wanted. In the generalized case take two derived subdivisions first and mark the ranks and the original distinguished flag chamber. On the first subdivision the open simplices represent flags of original cell occurrences. Their individual closures are embedded because the ranks in each flag are all distinct, so the second subdivision is simplicial. The rank marks recover the first subdivision and its flag adjacencies, hence the original face table and its ordered tetrahedron. The subdivision and its fixed-palette encoding have absolute linear cost. [Word construction](two-pillows-for-flagged-sphere-words.md) · [Encoding the palette](expanding-matchings-and-recoverable-sphere-surgery.md#recovering-the-action-after-surgery)

For \(m\ge\sqrt j\), \(\log^*m\ge\log^*j-O(1)\), and the sizes \(m=j,j/2,\ldots\) have sum at most \(2j\). The smaller sizes contribute \(O(\sqrt j\log j)\), using the same estimate above the fixed threshold and literal codes below it. This proves the claimed total size. It would retain \(\log(j!)\) distinguishable information for every \(j=2^h\), hence \(\Omega(N\log^*N)\) at all large tetrahedron counts by [sphere-word padding](marking-budget-for-iterated-log-sphere-growth.md). The readout recovers the original bijection combinatorially. A disjoint strand joining each prescribed original pair is a stronger geometric requirement. The geometric estimate still needed for this construction is the mean rank saving \(\mu_m\) at linear sphere size.
