# Two permutations of order dividing three in the opposite conjugation equation

Use [the four-residue action](opposite-conjugations-on-four-quartic-residues.md) in $\Gamma=A_4*_{C_3}S_3$, with right actions on $k$ copies. Let $T$ be the ordinary successor and $o=k-1$. Choose $P,Q$ with
$$
                    P^3=Q^3=1,\qquad Q^{-1}P=T .
$$
Thus $k$ is odd. Choose a permutation $K$ such that both $K$ and $H=Q^{-1}K^{-1}Q$ are prefixes of $T$ in transposition length. Put
$$
  U=T^{-1}H,\quad V=T^{-1}K,\quad B=P V P^{-1},\quad D=P^{-1} U P .
$$
The opposite conjugation equation $BD=T$ holds automatically. Indeed in general it rearranges to $P^3=P U P T^{-1} P V=Q H Q^2 K$ with $Q=P T^{-1}$. The two prefix tests give exactly the required noncrossing of $U,V$ in inverse order.

Require $U D V D^{-1}$ full, and $o,oQ$ on the same $K$-cycle. The latter is exposure since $VT=T^{-1}KT$ and $oP T^{-1}=oQ$. Write $i_*=oQK$. The complete remaining test on the $k$ letters is
$$
   z_o=1,\qquad
   z_{iP}z_{iP^2}=z_{iK^{-1}Q}z_{iK^{-1}Q^2}
                               \quad(i\ne i_*).                  \tag{1}
$$
Indeed at index $r$ the old row is $z_{rBP^{-1}}z_{rB}=z_{rTP^{-1}}z_r$. Put $i=r B P=r Q K$ and use the cube identities. This also tracks the omitted row $r=o$.

Every passing $(P,Q,K)$ is recovered from its numerical inputs. Thus their number divided by $1728$ bounds $S_{72(16k+1)}$ from below.

## A positive example with a nontrivial remaining test

In one-line notation take
$$
  P=[1,3,6,0,4,2,5],\quad Q=[0,2,5,6,3,1,4],\quad K=(4\,5\,6).
$$
We have $H=(1\,3\,4)$, $UDVD^{-1}=(0\,4\,2\,6\,3\,5\,1)$ and $i_*=5$. Here $U,V$ each have three cycles, so the reduced group in the four-residue calculation still has two generators. In (1), $z_6=1$ and the rows at $2,6$ give $z_1=1$ and then $z_5=1$ by cancellation. The rows at $3,0,4,1$ give
$$
        z_0 z_1=z_4,\quad z_1 z_3=z_0^2,\quad
        z_4=z_3,\quad z_3 z_0=z_2 z_5 .
$$
Thus $z_0=z_4=z_3=z_0^2$, killing all three. The final equation kills $z_2$.

## The range in which the marked cycles can vary

Let $a,b$ be the numbers of genuine three-cycles of $P,Q$ respectively, and $r=k-c(K)$. Every pass satisfies
$$
                   k-1-a-b\ \le\ r\ \le\ (k-1)/2 .                \tag{2}
$$
For the right inequality, $|U|=|V|=k-1-r$ and $|T|\le|B|+|D|$. For the left, give letters additive values over $\mathbb F_3$ constant on $K$-cycles, with zero sum at every triple of either permutation. At fixed points three times the value already vanishes. Both sides of an ordinary row of (1) now read $-z_i$, even on the previously omitted row. The space has dimension at least $k-r-a-b$. Pinning $z_o$ removes at most one dimension. This gives (2). Also $a+b\ge(k-1)/2$ since $2a+2b\ge|T|$.

Make a bipartite graph of cycles of $P$ and $Q$, with an edge for each letter joining its two cycles. This graph is connected by $T$. Call a letter marked if moved by $K$. **The unmarked edges form a forest.** Otherwise place alternating $+1,-1$ around an even circuit of unmarked edges, zero elsewhere. Parallel edges count as a circuit. Every incident vertex has degree three, since a fixed-point vertex has degree one. This assignment has zero triple sums and is constant on $K$-cycles. Over $\mathbb F_3$ it is nonconstant. Subtract its value at $o$ everywhere. It still satisfies the rows, now including the pin, contradicting triviality.

Consequently the named permutations $H,K$, the two fixed-point sets and the images under $Q$ of **one representative of each nontrivial $K$-cycle** suffice to recover every pass. The correspondence $KQ=Q H^{-1}$ supplies all marked images. Fixed points give the necessary arrows on their incident edges since $P=QT$. Whenever two consecutive arrows of a triple are known, close that triple, updating both permutations. To see that this suffices without knowing the forest, suppose some outgoing arrows have yet to be recovered. Their edge set is a nonempty subforest, so at a leaf there is just one unknown edge in a triple. The two other known outgoing arrows there are consecutive in the triple. This contradicts termination of the rule.

In particular if $m_j$ counts the $j$-cycles of $K$, the passing inventory for that profile is at most
$$
                          64^k\prod_{j\ge2} j^{m_j}m_j! .
$$
Indeed the two prefixes and fixed sets have at most $4^{2k}2^{2k}$ choices together. Mapping the cycles to the matching length classes of $H$ and choosing their phases costs the displayed product. For a superexponential stock, the number of nontrivial cycles of $K$ divided by $k/\log k$ must be unbounded. Motion inside a few large cycles does not suffice.


[Direct verification of the seven-copy example and the free-word reduction](verify_opposite_cubic_rows.py)
