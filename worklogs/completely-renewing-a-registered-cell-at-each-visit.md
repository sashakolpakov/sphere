# Completely renewing an anonymous register cell at each visit

For every partition of $gb$ times into $g$ blocks of size $b$, a closed sphere schedule recovers the blocks from its time clock and firing words. The active cell now has at most **three** sites for every $b$, and every firing replaces *all* its sites by fresh names. There are no persistent stack tails. The $d=gb+1$ visits, including one separate closing visit, use exactly $2(m-1)$ transpositions on $m=4d+1$ names. Whole-cell range compression gives $O(d\log(2g))$ physical columns. Information is registered even when consecutive visits select the same block.

## A firing

Add a closing singleton block $k$ after the $gb$ regular visits. Write $G=g+1$ for the total number of blocks. The initial cell of each $i$ is $(u_i,r_i)$, with two fresh letters. Place the regular cells in any fixed order followed by $k$, with the rotor cut just after $k$. The full starting circle consists of the time word $T$ followed by the initial register $A_1$. The clock $T$ starts at a marker $h$ and carries the following fresh packets in reverse chronological order.

* On a nonterminal visit set $H_t=(y_t)$ and $J_t=(x_t,q_t)$. The entire packet is $(H_t,w_t,J_t)$.
* On a block's last visit set $H_t$ empty and $J_t=(x_t)$. Its packet is $(w_t,x_t)$.

The count is $1+2G+4(d-G)+2G=4d+1$. A cell about to fire is split in its own orientation as $D_tR_t$. Initially take $D=(u_i)$, $R=(r_i)$. After a nonterminal firing its new whole cell is $J_tH_t=(x_t,q_t,y_t)$, with split $D=(x_t)$ and $R=(q_t,y_t)$ on its next visit.

The current full circle reads the unused packets, the linear register $A_t$, then the ledger (which contains $h$). Let $L_t$ be the prefix of the register just before the first letter of $R_t$. It is nonempty and proper. For a block different from the preceding one, the register cut is outside that block and $D_t$ is nonempty. For an immediate revisit, the old cut is between $q_t$ and $y_t$, whereas the newly requested cut is between $x_t$ and $q_t$. Let $U_t$ be the register circle with this entire cell omitted, starting just after it. There is at least one other cell.

First split off $A_t$ and restore it in its old gap rotated to $(R_t,U_t,D_t)$. Retain $A_t$, and at the initial split retain its clock complement $T$ as well. Next split off
$$
                         B_t=(w_t,J_t,R_t)
$$
and reinsert the rotation $(J_t,R_t,w_t)$ just before $D_t$. The suffix $H_t$ of the remaining packet side becomes the front of the next register, which reads $(H_t,U_t,J_t)$. The ledger gains $(R_t,w_t,D_t)$. Thus the next cut is exactly between the new $J_t$ and $H_t$, or immediately after the terminal singleton cell when $H_t$ is empty.

Return in reverse order, as in the [original complementary return](arbitrary-register-visits-with-a-complementary-return.md). For the short move the two disjoint right transpositions have pairs $(a,\operatorname{last}(R_t))$ and $(w_t,\operatorname{last}(U_t))$, with $a$ the predecessor of $w_t$ before that move. If $H_t$ is present, $a=y_t$; otherwise the time remainder or the marker supplies $a$. Undo the first transposition first. Its daughter is
$$
                            V_t=(U_t,J_t,R_t).
$$
For the long move undo using the split daughter $L_t$, put back before the old suffix, restoring $A_t$ with its old cut. The schedule closes after $8d$ transpositions. The retained group below implies transitivity by the full-circle component-potential argument, since the initial daughters $A_1,T$ imply the initial full relation.

## Each new cut gives a separate relation

In the group, compare the cyclic row $A_t=(R_t,U_t,D_t)$ with $V_t$ to obtain $J_t=D_t$. For every $t<d$, $A_{t+1}=(H_t,U_t,J_t)$ also gives $H_t=R_t$. In particular a regular block's complete product is constant under every update since its new cell has product $J_t H_t=D_tR_t$.

Use the original linear order of cells based just after $k$. For a regular block $i$, let $C_i$ be the product of complete cells strictly preceding it in that order. It is independent of the number of firings. The prefix value at the desired firing cut equals $C_iD_t$. At the end of the firing the new rotor starts at the gap after $J_t$. This gap has the same value $C_iJ_t=C_iD_t$. The initial full register product equals one, so prefix values are consistent when a cyclic interval wraps around the origin. In particular $L_t=1$ equates the preceding gap value to $C_iD_t$: the physical prefix begins exactly at the preceding cut and ends at the present cut. The initial cut has value one. Hence $C_iD_t=1$ at all regular visits.

Consider consecutive visits to the same regular block, allowing arbitrary other blocks between them. The earlier nonterminal visit has $x_t q_t=J_t=D_t=C_i^{-1}$, while the later one has $D=x_t=C_i^{-1}$. Thus $q_t=1$. The next consumed $R=q_ty_t$ equals $y_t$, which itself equals the preceding consumed $R$. On the terminal visit $H$ is empty, and this visit still precedes the distinguished closing time. Therefore its $R=1$, and going backward in that block gives $r_i=1$ and $y_t=1$ at all its visits.

Each initial regular cell product is now $u_i$. Its first visit gives $C_i u_i=1$. Reading the regular blocks in order from the initial cut shows that every $u_i=1$ and that all the $x_t$ from those blocks are one. The relation $A_1$ now gives $u_k r_k=1$. The last prefix starts at gap value one and ends just after $u_k$, following only complete trivial regular blocks or their trivial parts. Thus $u_k=r_k=1$. Its $J_d=D_d$ kills $x_d$. Each $B_t$ kills the remaining $w_t$ and $T$ kills $h$. This proves the full nonabelian assertion, including the last $R_d$ for which there is no $A_{d+1}$.

## Reading the partition

Mark $h$, the $w$ sites in $T$, and the firing words. Mark the outgoing $q_t$ in each nonterminal firing word. These are constant-alphabet site markings. The clock ranks every $w_t$ and consequently every firing. Besides its marked outgoing $q_t$ if present, its firing word contains an outgoing pointer of another firing exactly when the same block has fired before. The pointer then belongs to its immediate predecessor, since its old $R=(q_p,y_p)$. No pointer occurs in an initial $R$. The chains recover all blocks; deleting the final singleton leaves precisely the prescribed partition. In particular the decoder needs neither the address circle nor any $x_t,y_t,q_t$ occurrence in the clock. The count is $(gb)!/((b!)^g g!)$.

Every $A_t,V_t,L_t$ consists of a bounded number of complete-cell intervals and bounded-length fragments from at most two cells. The $B_t$ have length at most five and are preserved. The clock is protected and has length $O(d)$. All incarnations of each cell are disjoint from the names of other cells. Every cell has bounded word length and changes once per firing on each arm. The [aligned range construction](retaining-aligned-range-products-in-the-permutation-dispatch.md) on the $G$ cells consequently gives $O(d\log(2g))$ columns. The complete replacement of names and the two distinct cuts provide additional structure for compression; the stated bound on its own does not prove a divergent sphere-count rate.

In fact **all definitions for individual cell versions together cost only $O(d)$**. For each current version mark the uses of its letters in protected rows or in partial cells as exceptions. The entire clock contributes $O(d)$ exceptional sites, as do all firing rows, all ends of prefixes $L_t$, and the distinguished-site fragments of the $V_t$. The whole register rows can be cyclically cut at cell boundaries. At every other occurrence one reads exactly the same complete word of one to three letters. In chronological order between two exceptions to a given version, these complete copies form consecutive aligned runs at each of its names. Split at the exceptional rows, treating a possible whole copy in such a row separately. There are at most a constant times the total number of versions plus exceptional sites many runs across the entire schedule. This uses the fact that every version has entirely fresh names. Apply the aligned block substitution once per nonempty run. Every defining word has bounded length and the protected sites survive. The remaining long rows consist of intervals of these single-letter representatives and $O(d)$ exceptional literal letters in total. It is combining the representatives across *different* blocks on which the binary range construction spends the additional logarithmic factor.

## The setup may depend arbitrarily on the number of blocks

Put $n=gb$. For fixed $g$, the logarithm of the anonymous inventory divided by $n$ tends to $\log g$ as $b$ grows. Indeed, among words of length $n$ on $g$ symbols, the uniform count vector maximizes the multinomial coefficient. There are at most $(n+1)^g$ count vectors, so its coefficient lies between $g^n/(n+1)^g$ and $g^n$. Forgetting the names divides it by $g!$.

This gives an amortized sufficient condition with **no upper bound on the one-time setup** $F(g)$. Suppose a realization preserving this readout used at most $F(g)+n h(g)$ columns for all these inputs at arbitrarily large $b$ for each of an unbounded sequence of $g$. Assume the marking alphabet has fixed size independent of $g$ and the same polynomial reading multiplicity applies. Pigeonholing on the integer column count loses at most a factor $1+\lfloor F(g)+n h(g)\rfloor$. The marker and inverse loss at the chosen size $B$ is at most $\exp(C B+O(\log B))$ for an absolute $C$. Letting $b$ grow **first**, with $g$ fixed, yields

$$
  \limsup_{N\to\infty}\frac{\log S_N}{N}
      \ \ge\ \frac1{10}\left(\frac{\log g}{h(g)}-C\right).
$$

Here $B$ tends to infinity on the selected sequence since the marked clock retains the distinct firing times. Thus it would suffice to save any unbounded factor in the per-visit $O(\log g)$ charge for unbounded $g$, even with an arbitrarily expensive dictionary prepared once for each $g$. The proved range substitution pays $O(\log g)$ per visit.

The [permutation and inverse check](verify_renewed_register_cells.py) implements both return splits, tests each transposition and the closed schedule, and reads the partition from randomly renamed and rotated clocks and shuffled firing words. It includes immediate revisits and checks signed Tietze reduction directly when $gb\leq6$. Across the seven enumerated parameter choices it tests all 415 partitions. For 135 of them it additionally constructs the compressed occurrence permutations, tests the rotation criterion, expands the definitions and recovers the partition from the compressed rows. It repeats those checks on three longer cyclic visit orders.
