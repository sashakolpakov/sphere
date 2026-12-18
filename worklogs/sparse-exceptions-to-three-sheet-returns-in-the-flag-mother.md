# Sparse exceptional first-return blocks in the flag mother

For a passing [Nielsen action](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md) on $m$ indices, let $K$ count the indices belonging to joint first-return orbits on which the two returns are not both involutions on at most three sites. For any $K_0\le m$, the number of actions with $K\le K_0$ up to simultaneous conjugacy is at most
$$
                    C^m(K_0+1)^{O(K_0)}.
$$
In particular $K_0\log(2+K_0)=O(m)$ gives an exponential upper bound. With only involutive blocks of size at most four, $K$ is four times the number of four-site blocks. The mechanism also permits arbitrary permutations on the exceptional sites.

We give the cycle calculation. Mark the starts of the runs of each bank in $\rho$. Each mixed cycle matches a $t$-row and a $v$-column with the same number $l$ of marks. In $\alpha=\rho\rho_0^{-1}$, with $\rho_0=t_Uv_W$, this registration contributes one alternating cycle of length $2l$. Write $D=A\rho_0^{-1}$ and $q=c(\rho)=c(t)=c(v)$. One-mark registrations are transpositions.

## Splitting at the exceptional blocks

Start each exceptional block separately, and withhold every multi-mark registration touching one. There are at most $2K$ such registrations and their total transposition length is at most $4K$, since each has all $l$ marks on one exceptional bank and the two banks there have $2K$ marks available altogether. Perform the remaining multi-mark registrations. These all have two marks per bank, and their directed graph on ordinary blocks is a partial bijection. Use the [classification of the ordinary blocks and their returns](three-and-five-sheet-paths-for-the-first-returns-of-the-flag-mother.md#all-involutive-blocks-of-at-most-three-sheets).

For a present component $H$, with $h_H$ multi-mark registrations already applied, let $f_H$ be the number of current $D$ cycles there and put
$$
               e_H=m_H-q_{t,H}-q_{v,H}+h_H+2.
$$
Call an ordinary component clean if no withheld multi-mark match touches it. The group equations on that component are an independent free factor. Indeed the one-mark registrations only enforce constancy on their $w$ runs and the cyclic word on their $t$-rows. Hence they couple no group variables across components, even when matching to an exceptional row or column. On a multi-mark registration both the row-run products and the differences of the column-run endpoint values belong to its local component.

For a clean component the ordinary classification gives
$$
             f_H-e_H\le \#W_H-\#U_H,                         \tag{1}
$$
where $U$ is a two-site block having just a $t$ transposition, and $W$ one having just a $v$ transposition. To see the case where the counts of those block types do not balance locally, a path starting at $U$ must end at $W$ by the group test. The calculation for a $U$–$W$ path gives $f_H\le e_H$. On a path without either type, triviality forces all blocks to be three-site paths, and $f_H=e_H=1$. If a path ends at $W$ without starting at $U$, the right side of (1) is one. On every ordinary path $f_H\le2$ and $e_H=1+\#J_H\ge1$, where $J$ is the two-site block with both involutions equal to the swap. The formula follows by summing the site and port counts, and the bound follows by the same two-state calculation: a three-site block preserves the one- or two-cycle state and $J$ interchanges them. This includes isolated $W$. A clean cycle has one $J$ and $f_H=e_H=3$ by the group test. An isolated one-site block also has $f_H=e_H$.

Every touched ordinary component is a path, since an ordinary directed cycle already uses all its doublets. It still satisfies $f_H\le 2$ and $e_H\ge1$ without any group test, and has at most one $U$ and one $W$. Thus its failure of (1) is at most two. There are at most $4K$ such components. Over all ordinary blocks $\#W-\#U=O(K)$ because these are the only ordinary contributions to $c(t)-c(v)$ and the exceptional return cycles contribute at most $K$ in absolute value. The exceptional single blocks together also have $\sum(f_H-e_H)=O(K)$, by their total size. We conclude $\sum_H(f_H-e_H)\le O(K)$ at this stage.

Reinstate all withheld multi-mark factors. Their total length changes the cycle count by $O(K)$, their number changes the count of registrations by $O(K)$, and each such factor connects at most two previous components. Thus the same upper bound on the sum holds after reinstatement. Write $s$ for the final number of local components joined by multi-mark registrations, $F$ for the sum of the resulting cycle counts, and $h$ for the total number of multi-mark registrations. The resulting excess is
$$
                 E=F-(m-2q+h+2s)\le O(K).                    \tag{2}
$$

## Where the excess occurs and how to count it

Pair the $q-h$ remaining one-mark pairs in the $F$ cycle orders to make their permutation maps, retaining a cycle without a mark as one isolated vertex with one face. Their total number of faces is $c(A\rho^{-1})=m+2-q$. Indeed suppressing the unmarked darts preserves all cycles meeting the mark set, and any cycle not meeting it is precisely one of the retained isolated vertices. Let $c$ be the number of these maps and $g$ their total genus. The bipartite incidence graph has these $c$ maps on one side, the $s$ local components on the other and an edge for each of the $F$ cycles. It is connected because the original joint blocks and all of their paired rows and columns are connected. Its cycle rank is $\beta=F-c-s+1$. Euler's rotation identity gives exactly
$$
          2c-2g=F-(q-h)+(m+2-q),\qquad E=2g+2\beta.           \tag{3}
$$
In particular both $g$ and $\beta$ are $O(K)$.

The ordered paths and cycles of ordinary blocks cost $C^m$ including choices of marks and phases. In a local component that meets exceptional blocks, give its constituent exceptional block tables and its collection of ordinary path strings. Over all these components there are $O(K)$ strings, exceptional sites and terminal matches. Indexing them within their records, recording the arbitrary exceptional permutations and supplying the withheld registrations, including all cyclic phases, costs $(K+1)^{O(K)}$ in addition to the ordinary strings. Each other local component has at most three cycle slots. All cycle-slot orders and their darts are obtained from these records.

A collection of rooted maps with $O(m)$ edges and vertices and total genus $g$ costs $C^m(g+1)^{O(g)}$. Indeed contracting a rooted plane spanning tree leaves a cyclic list of paired ends. Its dual has one face, and a spanning tree in that dual leaves just twice the genus in extra edges. The plane trees and placements of all ends among their corners have exponential cost by weak composition. Only the pairing of the $4g$ surplus ends, summed over the maps, costs $(g+1)^{O(g)}$. Isolated vertices also have trivial records. This is the [cycle-order encoding](counting-nearly-commuting-first-returns-in-the-flag-mother.md#decoding-the-subgroup-data) with the surplus-end cost retained explicitly.

Finally root a spanning tree of the incidence graph. At a map node use a traversal of its rooted map to order its vertex slots, and at a local node order its slots from the supplied decoration. Indicate the parent and the tree-child, parent or surplus status of every slot, costing at most $C^m$ including choices of roots. Supply the ordered tree and pair the at most $2\beta$ surplus ends at cost $(\beta+1)^{O(\beta)}$. The cyclic-origin choices for aligning a map slot with its local cycle cost at most the product of positive vertex degrees, hence $2^{O(m)}$. These data recover every one-mark registration and therefore the whole $\rho$. Equations (2) and (3) give the stated counting bound.
