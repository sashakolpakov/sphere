# Sparse Hamming reporters retain factorial entropy in a simple contact graph

Put $d=2^h$, $m=d/2$, and $B=2^d$, with $h\ge3$. The [alternating wheels](one-retirement-per-cube-face.md) admit a sparse set of reporters with the following property. The unlabelled simple graph on the reporters, joining two when they use a common opposite corner, has $\exp(\Omega(B\log d))$ possible values. The same bound holds if only opposite corners used by exactly two reporters produce edges. In the latter construction every graph has at most $B/4$ edges and maximum degree at most $d$. No cube, cyclic orders, or witness labels are required by this graph invariant.

## The reporters and their possible contacts

Index the coordinates of $\mathbb F_2^d$ by $i\in V=\mathbb F_2^h$. For $x\in\mathbb F_2^d$ let $s(x)$ be the XOR of all $i$ for which $x_i=1$. Choose a nonzero linear functional $\lambda$ on $V$ and divide the coordinates into its two level sets. Use the extended Hamming code
\[
 C=\{x:|x|\text{ is even},\quad s(x)=0\}.
\]
The parity and syndrome together have rank $h+1$, since the columns $(1,i)$ span $\mathbb F_2\oplus V$. Thus $n=|C|=B/(2d)$. Both bank parities vanish on $C$. Each mixed-parity vertex $v$ has a unique neighbour in $C$, obtained by toggling coordinate $s(v)$.

At every $r\in C$ choose an independent uniformly random unoriented Hamilton cycle $X_r$ alternating the two coordinate banks. Each consecutive pair $i,j$ selects the square based at $r$ in those directions. Its opposite corner is $u=r^{ij}$, where superscripts mean coordinate toggles. There are $L=m!(m-1)!/2$ choices at each reporter. A fixed cross-bank pair is used with probability $2/m$.

The syndrome $s=s(u)=i+j$ satisfies $\lambda(s)=1$. All possible reporting corners for this $u$ are $u^{k,k+s}$, indexed by the $m$ unordered pairs $\{k,k+s\}$. They are distinct, and each pair has one member in either bank. Conditional on the entire wheel at $r$ selecting $u$, its other $m-1$ possible reporters use $u$ independently with probability $2/m$. The chances of at least one further reporter and of exactly one further reporter are respectively
\[
 q=1-(1-2/m)^{m-1},\qquad
 q_2=(m-1)(2/m)(1-2/m)^{m-2}.
\]
Both are bounded below by an absolute positive constant as $d$ grows.

## Recovering enough of the wheels

Choose either contact rule. Let $E$ be the simple contact graph on the named reporters, merging parallel contacts. For each edge $rr'$ store as side information the set of opposite corners witnessing that edge under the chosen rule. Two distinct reporters at the same $u$ use disjoint pairs from the matching $k\leftrightarrow k+s$. Thus $r,r'$ differ on exactly four coordinates. Each possible witness $u$ is obtained by toggling two of these four at $r$. Six bits per simple edge suffice, using the known coordinate names. Knowledge of $E$ and these bits recovers the partial row $Y_r\subseteq X_r$ of all selected coordinate pairs witnessed at $r$.

Each selected pair has detection probability $q_*=q$ or $q_2$, respectively. Hence $\mathbb E\sum_r |Y_r|=ndq_*$. Given $Y_r$, each first-bank direction $i$ must still choose $2-\deg_{Y_r}(i)$ second-bank neighbours. Discarding the Hamiltonicity and consistency restrictions bounds the number of completions by $m^{d-|Y_r|}$. With natural logarithms this gives
\[
 H((Y_r)_r)\ \ge\ H((X_r)_r)-H((X_r)_r\mid(Y_r)_r)
 \ \ge\ ndq_*\log m-O(nd).
\]
The last inequality uses $\log L=d\log m-O(d)$. It makes no independence assumption about detections within one row.

For the all-contact rule the expected number of edges is at most
$nd(m-1)(2/m)/2=O(B)$, counting reporter contacts at each selected opposite corner before coalescing. For the exactly-two rule each of a reporter's $d$ chosen corners has at most one contributing neighbour, so the number of edges is at most $nd/2=B/4$ outright. For either rule $H((Y_r)_r\mid E)\le 6(\log2)\mathbb E|E|=O(B)$. Forgetting the reporter names costs at most $\log(n!)\le n\log n=O(B)$. The unlabelled simple graph therefore has entropy $\Omega(B\log d)$ and at least that exponential number of possible values. For the all-contact rule one can also restrict to $O(B)$ edges: Markov bounds the probability of more than $KB$ edges by $O(1/K)$, and the logarithm of the whole support is at most $n\log L=O(B\log d)$. Take a sufficiently large constant $K$.

For a fixed opposite syndrome $s$, toggling the pairs $\{k,k+s\}$ gives a disjoint union of ordinary $m$-cubes on $C\cup\{u: |u|\text{ even},\ s(u)=s\}$. Indeed the pair vectors have disjoint supports, and toggling one exchanges the two syndrome classes. This identifies the possible contacts before any wheel is chosen.

The [systematic cube construction](edge-disjoint-four-step-routes-for-sphere-contact-graphs.md) extracts subgraphs with this same order of logarithmic multiplicity and pairwise edge-disjoint routes of length at most four in a three-sphere of size $O(B)$.

In particular a realization of these simple graphs as finitely marked minors of $S^3$ triangulations of size $o(B\log d)$, for a subfamily with the displayed logarithmic multiplicity, would give a superexponential sphere lower bound. A finite palette specifying minor branch sets and edges costs $O(N)$ bits for $N$ tetrahedra. The contact count establishes the graph supply. It leaves the cost of such sphere realizations to be proved.
