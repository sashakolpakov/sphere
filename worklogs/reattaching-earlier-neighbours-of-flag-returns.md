# Reattaching earlier neighbours of flag returns

Use the [first-return cliques in the flag mother](selecting-cliques-of-first-returns-in-the-flag-mother.md), with $g=N+1$ and binary defect $b_H$. An earlier neighbour can be moved into the new bag if all its neighbours so far fit there too. This gives the following bound at the original size, with natural logarithms.

**Theorem.** For the unmarked generalized sphere count,
$$
                    \log S_N\le \frac6{35}N\log(N+1)+O(N).
$$
More generally, with $A=1/7+6\cdot7/250=272/875$,
$$
 \log\#\{[H]: b_H\le h\}\le
        \left(\frac6{35}N+\frac{4+A}{5}h\right)\log(N+1)+O(N)
$$
for the flag actions in the linked theorem. With rational defect the same coefficients hold with remainder $O(N\log\log(N+3))$.

## When an earlier vertex can be reattached

Take $g-b_H$ independent return circuits before choosing a spanning tree. Their lengths sum to at most $6N$. Leave aside those of length greater than eleven. In the graph $G$ on the others, join any two visiting a common vertex of the suppressed factor-orbit graph. Write $N(v)$ for the open neighbourhood in $G$ and $N[v]=N(v)\cup\{v\}$.

Give the circuits independent uniform priorities in $(0,1)$ and process them from lower to higher. For a circuit $v$ let $S$ consist of its neighbours of lower priority. In the case $|S|\le6$ we may keep $v$ if there exists $B\subseteq S$ satisfying both conditions below.

* $S\setminus B$ is a clique, possibly empty.
* For every $u\in B$, no vertex in $N(u)\setminus N[v]$ has lower priority than $v$.

Indeed, in the current tree decomposition of the kept graph remove the members of $B$ from every bag. The kept vertices in $S\setminus B$ lie in some common bag. This is the subtree intersection property for a clique. To see it, root the bag tree and take the deepest of the top vertices of the subtrees in question. Pairwise intersection places that vertex in all the subtrees. Attach a bag consisting of $v$ and every kept member of $S$ there. If the common clique is empty we may start a new tree. Every edge formerly incident to a removed member of $B$ has both ends in the new bag by the second condition. The running intersection property is preserved. Thus we add one bag per kept circuit, each of size at most seven.

## How many outside neighbours matter

Use the $3\ell$ positions of a length-$\ell$ circuit $v$ as in the [clique selection](selecting-cliques-of-first-returns-in-the-flag-mother.md#neighbours-of-a-first-return). A position is either one of the two other slots at a crossing or the opposite turn at a visit. Assign each neighbour to one of its positions. Give all remaining positions independent dummy priorities. The five positions of a visit cover a clique on the real neighbours they represent.

Index the position types by $j=5$ for opposite turns and $j=8$ for crossing slots. If a position of type $j$ carries an actual neighbour $u$ of length $h$, then
$$
                   |N(u)\setminus N[v]|\le\max(0,3h-j).           \tag{1}
$$
For an opposite turn, all five positions of the corresponding visit on $u$ can only represent circuits in $N[v]$. For a crossing slot, **both** visits of $u$ adjacent to that crossing are shared with $v$. Together their positions number $5+5-2=8$ when $h\ge3$. This counts positions on $u$ even if its chosen assignment of neighbours uses other positions. It works for self-paired ports and repeated visits. When $h=2$, a shared crossing accounts for both visits. For $h=1$ any shared visit accounts for the whole circuit. These observations also give (1) at the short lengths.

For $v$ of length $\ell$ put $d=3\ell$ and let $P$ be its set of positions earlier than $v$, including dummies. Each specified set of size $k$ has probability $1/((d+1)\binom dk)$. Conditional on that set, for any $x$ distinct additional neighbours outside $N[v]$ the probability that they are all later than $v$ is
$$
       F_{\ell,k}(x)=\prod_{i=0}^{k}\frac{d+1-k+i}{d+1-k+i+x}.   \tag{2}
$$
Indeed the probability of the specified order constraints after adding those names is $1/((d+x+1)\binom{d+x}k)$. Divide by the original probability. In particular (2) decreases in $x$. The outside neighbours can be chosen from the graph after fixing the identities of the earlier positions, without looking at any outside priorities.

## Three disjoint events for keeping a circuit

First use every $P$ contained in a visit set. The probability for $3\le\ell\le11$ is
$$
 p_\ell=\frac{1}{3\ell+1}
 \left(2+\frac{9\ell}{\binom{3\ell}2}+
 \frac{10\ell}{\binom{3\ell}3}+\frac{5\ell}{\binom{3\ell}4}+
 \frac{\ell}{\binom{3\ell}5}\right).
$$
Use only $p_\ell=2/(3\ell+1)$ at lengths one and two.

Second, for $3\le\ell\le11$ and $2\le k\le6$, take each $k$-set $P$ outside the first event for which deleting one position suffices to fit in a visit set. Split unit weight equally among the possible deleted positions. For position type $j$ let $a_{\ell,k,j}$ be the total weight at a **single** position of that type. It is the same at each such position by cyclic symmetry and the exchange of the two slots of any crossing. At length six the two lists for $k=2,\ldots,6$ are
$$
 \begin{array}{c|rrrrr}
 j=5&13/2&38&47&25&5\\
 j=8&5&29&37&20&4
 \end{array}
$$
The [exact check](verify_reattaching_flag_neighbours.py) generates the lists at all nine lengths by taking every $(k-1)$-subset of a visit set, adjoining one position and discarding sets in the first event. It counts each possible deletion just once even if the result lies in several visit sets.

If the deleted position carries $u$, take $B=\{u\}$. For a dummy take $B=\varnothing$. By (1) and (2) the contribution of one real position with neighbour length $h$ is at least
$$
 G_{\ell,j}(h)=\sum_{k=2}^6
      \frac{a_{\ell,k,j}}{(3\ell+1)\binom{3\ell}k}
               F_{\ell,k}(\max(0,3h-j)).
$$
A dummy contributes at least $G_{\ell,j}(6)$. The split into weights is valid because for any $P$ the probability of at least one successful deletion is at least the average of their individual probabilities.

Third, at length six only, take a triple $P$ with no two positions in a common visit set. There are
$$
          \binom{18}3-60-6(38+2\cdot29)=180
$$
such triples. For now require every real position of the triple to carry a neighbour of length at most seven. Delete any two positions, taking their real members for $B$. Their combined outside neighbourhood has size at most $2(3\cdot7-5)=32$. Thus each such triple contributes at least
$$
          w=\frac{F_{6,3}(32)}{19\binom{18}3}=\frac1{999600}.
$$
Together the three events only use sets of at most six positions.

## Charging for longer neighbours

Give the second event a provisional credit assuming all neighbours have length six. Give all 180 triples of the third event credit at length six. For a circuit of length $\ell$ this gives total provisional credit
$$
 C_\ell=p_\ell+\ell\big(G_{\ell,5}(6)+2G_{\ell,8}(6)\big)
                         +180w\,\mathbf1_{\ell=6},
$$
where $G$ is zero at lengths one and two. Put $C_\ell=0$ for $\ell>11$.

Charge any shortfall to the longer neighbour responsible for it. A neighbour of length $h\in\{7,\ldots,11\}$ costs at most
$$
 D_h=3h\left(
 \max_{\substack{3\le\ell\le11\\ j\in\{5,8\}}}
     \big(G_{\ell,j}(6)-G_{\ell,j}(h)\big)
       +\mathbf1_{h\ge8}\binom{17}2 w\right).
$$
Indeed it is assigned at only one position of each adjacent circuit and there are at most $3h$ such circuits. At most $\binom{17}2$ triples use any one position. An excluded triple can be charged several times without weakening the lower bound. Put $D_h=0$ at all other lengths. Circuits longer than eleven are absent from $G$.

The following entries are lower bounds rounded down in millionths for
$C_\ell-D_\ell-1/7+7(\ell-6)/250$. All use the finite sums above with exact rational arithmetic.

| $\ell$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Millionths | 217142 | 30857 | 103151 | 24382 | 1968 | 72 | 1162 | 6121 | 17974 | 32546 | 49079 |

For $\ell\ge12$ the affine lower bound is negative. Summing the credits and charges, the expected number kept is at least
$$
             A(g-b_H)-\frac7{250}\cdot6N
                   \ \ge\ \frac{N}{7}-A b_H .
$$

## Applying the port decoder

Take an order attaining this many kept circuits. As in the [support encoding](selecting-cliques-of-first-returns-in-the-flag-mother.md#paying-a-linear-cost-for-the-whole-support), replace each circuit in a bag by the vertices of its walk. This gives bags of size at most $7\cdot11=77$. The union of the walks, with its ports, slot maps and alignment to a spanning tree, therefore costs $O(N)$ bits. Its cycle rank is at least the number kept by independence. Thus at least $k\ge N/7-A b_H$ cotree pairs can be installed from this record.

The [binary one-fifth bound](linear-decoder-for-cubic-parity-pruning.md#binary-one-fifth-bound-with-linear-remainder) charges at most $(g-k+4b_H)\log(1+g)/5+O(g)$ for the remaining pairs. This proves the stated bound. The [field-independent decoder](one-fifth-by-propagating-two-entry-returns.md) gives the rational version. No order of priorities, local deletions or changes to the bags is transmitted.
