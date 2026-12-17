# A numerical-order cap and a finite gate on the interval-root actions

Let $k\ge3$, $L\ge2$ and $n=kL$. Fix $D(b,t)=(b,t+1\bmod L)$ on $k$ consecutive numerical intervals. Read an arbitrary cyclic order of the blocks once at phase zero, then once at phase one, and continue through phase $L-1$. The resulting full cycle $P$ satisfies $P^k=D$. Even with this fixed choice of phases there are $(k-1)!$ choices of $P$. They can all be retained in a marked chart of size $O(kL)$ with a single extra gate of order $L$ and $k-1$ free block heights. The chart also retains a new disk with a separate marked interval for every consecutive pair of numerical blocks, in their original numerical order.

## The raw states

Use the three clocks $(1,D,P)$ in the [width-three construction](simultaneous-half-turn-returns-in-ordered-chunks.md), on the [product donor](the-interval-product-donor-for-the-signed-mirror.md). The fixed address in every chunk kills its wrap generator. Keep every upper matching row. Keep every lower return except the duplicate odd $D$ returns. After the original simultaneous rows there is a state $a_x$ at each site of the first moving clock, normalized to one at the initial site of each $D$-cycle. There is a state $p_x$ for the full clock, with $p_0=1$. These are free letters: on each clock cycle solve its single product-of-increments equation by taking successive states from its chosen root. The retained duplicate equations agree after killing the wraps.

The upper two-band rows of the width-three construction give $a_{x-1}^{-1}a_x$ for every noninitial site. They use two private upper octagons per site. We give independent lower rows and the long cap before applying these upper relations.

## The shifted gate and the lower comparisons

Let $P_+$ be the side-zero cap of the even $P$ return and $P_-$ the side-zero cap of the odd $P$ return. Number their $2n$ turns by the return indexing, starting at the address of site zero. The actual four-band counterpart rungs go from $t$ on $P_+$ to $1-t$ on $P_-$ with constant voltage in their root gauges. Add an orientable wide handle between these two disk interiors, with parallel lanes from $t$ to $1-t+2k$. Its rooted letter is $h$. More explicitly, replace each touched cap disk by its cyclic list of four-valent sectors, with external dart, next ring port, gate port, previous ring port. The ring bands carry the identity. The two external cap coordinates are opposite in this registration, so the lanes of the annulus are disjoint. Write $j(x)$ for the position of $x$ along $P$ starting at zero.

At $x=bL+t$ with $0<t<L$, put $y=x-1$. The outside path between the gate endpoints uses the following two old pieces, where a raw address has the form $6x+s$. The turn is the first or second turn at the stated address, numbered zero and one. The cap side is displayed separately.

| Piece | From (address, side, turn) | To (address, side, turn) | Old bands between the two cap spokes | Gauge-normalized word |
|---|---|---|---|---|
| First | $(6y+1,0,0)$ | $(6y+2,1,1)$ | $N_{6y+1}$ | $p_y a_y^{-1}$ |
| Second | $(6x+2,1,0)$ | $(6x+4,0,1)$ | two vertical rungs, then $P_{6x+5},N_{6x+4}$ | $a_xp_x^{-1}$ |

Join the two pieces on the adjacent turns of the retained $D$-cap side. Return across the gate at $2j(x)+1$. The odd gate endpoint on the opposite side is exactly the start of the first path because $P^k(y)=x$. These ten-band curves impose $p_y a_y^{-1}a_xp_x^{-1}h=1$. They occupy separate adjacent turns of the small caps, separate ports of the large caps and the indicated distinct connector lanes. Neither of their two upper rung endpoints lies in a private octagon of a two-band upper row. Thus all upper and lower rows can be installed together. They leave exactly $p_{bL+t}=h^t t_b$, with $t_0=1$.

## One chronological disk

For $i=0,\ldots,k-2$ let $s_i=2j((i+1)L)+1$ and $t_i'=2j(iL+L-1)$. Between these two turns of $P_+$, the two spokes and the original fixed dummy band at lower address $6(i+1)L$ form a three-band path $J_i$. Take these seams in **decreasing numerical order**. From the end of $J_i$ reach $P_-$ by the ordinary counterpart rung at $t_i'$. The last spoke of $J_i$ retraces the first spoke of the rung. Erase this immediate backtrack. One ring edge takes $1-t_i'$ to $-t_i'$ on $P_-$, where the reverse gate lane leads to $s_{i-1}$ on $P_+$. These steps apply at $i>0$. At the last seam keep its terminal spoke, and close the resulting arc by a private one-handle. This handle occurs once in the new row, so eliminates its own generator.

In particular the numerical row uses only first-phase gate lanes. The other gate curves use only noninitial-phase lanes. The joins through the parallel rung bank leave the even $P_+$ seam immediately after its dummy band, leaving the large cap disks through their separate sectors. This is a simple simultaneous normal system of total numerical-row length $7k-10$. The interval along its cap between the consecutive joins of one seam is now a genuine accessible disk interval.

On the back of this cap, for $0\le j\le k-3$, take the spokes at turns $7j+1$ and $7j+7$. Their two outer sectors are joined by one remaining positive lower edge at address $6(k-1-j)L-1$. In particular the resulting three-band closed curves are disjoint for distinct $j$. The positive edge has word one after the $a$-rows. The two chronological prefixes differ over this seam by a conjugate of $h^L$: reading from the last to first phase uses $p_{bL+L-1}=h^{L-1}t_b$, and the intervening reverse registered gate contributes the remaining inverse $h$. With the back direction and the preceding shared prefix removed, this segment reads $t_{k-2-j}^{-1}h^{-L}t_{k-2-j}$. One such row therefore leaves exactly
$$
                       C_L * F_{k-1}.
$$
The [checker](verify_chronological_cap_for_interval_roots.py) constructs the wide gate annulus, the single private tube, all original cap spokes, their unreduced free words and the actual simultaneous cuts. It checks every cyclic block order through $k=5$ for widths two and three, and four further orders through 15 blocks. No independence of the $k-1$ heights is assumed in the incidence tests. For a sphere lower bound at fixed $L$, the remaining task in this construction is to eliminate those heights, or to make the resulting group finite of bounded order, in $o(k\log k)$ further incidences.
