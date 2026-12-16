# Detached bank switches and chronological gap rows

Let a length-$n$ word visit $k$ nonempty anonymous banks. This construction gives a transitive closed list of exactly twice the degree minus two transpositions. The selected positive cycles present the trivial group. The marked clock and firing cycles recover the partition. Each potentially long relation contains just one interval of the *time* clock, across the gap between consecutive visits to one bank.

## Names and the two arms

The original clock is $h(f_1U_1g_1)\cdots(f_nU_ng_n)$. Bank $i$ starts as a separate cycle $u_i r_i s_i$. Its live data are $D,R$ in the circle $D R s_i$, initially the one-letter words $u_i,r_i$. A nonlast visit $t$ supplies $H_t=y_t, J_t=x_t q_t, U_t=H_t w_t J_t$. A last visit supplies $H_t$ empty, $J_t=x_t, U_t=w_t x_t$. After the visit the same clock position reads $V_t=R_t w_t D_t$, and the bank becomes $J_t H_t s_i$. At the next visit its data are $D=x_t, R=q_t y_t$. All letters are distinct except for these transfers. There are $6n+k+1$ names.

A switch $(a,b)$ exchanges outgoing successors. Make an out-and-back switch $(r_i,s_i)$ in each initial bank and retain the singleton $s_i$ and original bank. In increasing order of $t$, cut off the complete word $f_t U_t g_t$ by $(h,g_t)$. Retain each daughter and the final singleton $h$. Undo the cuts in reverse order, retaining the restored time clock $T$.

Execute the visits forwards. Put $z=f_t$, $d=\operatorname{last}(D_t)$, $r=\operatorname{last}(R_t)$, $j=\operatorname{last}(J_t)$, $s=s_i$, and $w=w_t$. At a nonlast visit put $a=y_t$. The four switches are
$$
                  (z,j),\quad (a,r),\quad(w,s),\quad(z,d).
$$
At a last visit replace the second switch by $(j,r)$. The first detaches the old slot $U_t$. The middle pair first joins the bank and detached slot, then creates $V_t$ and $J_t H_t s_i$. The final switch inserts $V_t$ at the old position. Retain all three short rows.

A second sweep cuts off $f_1 V_1$, then $g_{t-1} f_t V_t$ for $t=2,\ldots,n$. The switches are $(h,d_t)$. The constant name $g_n$ stays on the main circle. Retain the short daughters and undo the cuts. Both sweeps together cost $4n$ switches.

Return by entire banks in an arbitrary order, undoing their visits in reverse time order. At a nonlast visit the four switches are
$$
                  (z,j),\quad(w,s),\quad(a,r),\quad(j,d).
$$
At a last visit replace the third by $(z,r)$. Immediately before the third switch the detached firing row is $B_t=w_t J_t R_t$. After the first switch the merged piece reads $H_t s J_t R_t w_t D_t$. The second switch detaches $J_t R_t w_t$. The third restores a single attached slot $H_t w_t J_t R_t s D_t$, and the fourth detaches the old bank.

For successive visits $u<v$ to a bank, the fourth return switch at $v$ is immediately followed by the first return switch at $u$. Exchange them. Their supports $\{j_v,x_u\}$ and $\{f_u,q_u\}$ are disjoint. The exchanged pairs for successive transitions are disjoint *in the schedule*. All other checkpoints survive. Between the exchanged switches retain the daughter starting at the former successor of $f_u$. It reads $V_u g_u$, then $f_j [\text{slot}_j]g_j$ for $u<j<v$, then $f_v U_v q_u$. Indeed before detaching at $v$, its outgoing $j_v$ leads to $R_v=q_u y_u$. Switching $(f_u,q_u)$ first closes exactly the indicated arc. Every interior slot is old precisely when its bank has already returned.

## Group, transitivity and inverse

The bank pins give $DR=JH=1$, using $s=1$. A bare slot gives $w=1$, and $B_t=1$ implies $J=D$ and $H=R$. The sweep pins give $f_tg_t=1, f_1=1, g_{t-1}f_t=1$ for $t>1$. This kills every stationary guard. The chronological gap gives $q_u=1$. Hence $x_u=D_u=D_v$ on consecutive visits, and the last visit has $J_t=1$. This kills all heads $x_t,u_i$. The initial bank kills $r_i$, and $H=R$ kills all $y_t$. The preliminary sweep supplied $h=1$.

There are $2k+4n+8n=2(6n+k)$ switches. Their transposition graph is connected. The sweeps connect every $g_t,d_t$ to $h$. The forward switches $f_t j_t$ and $f_t d_t$ include all $f_t,j_t$ in this component. The $d_t$'s include every initial head and every nonlast new head. The $j_t$'s include terminal heads and nonlast $q_t$'s. The forward second switches link each initial $r_i$ through its $y_t$'s to its terminal $j_t$. The initial singleton excursions attach $s_i$ to $r_i$, and the middle switches attach every $w_t$ to $s_i$. Reordering adjacent switches preserves the graph. The [native permutation criterion](realizing-selected-permutation-cycles-in-the-six-word-action.md) and its positive-row conversion now apply.

Read $T$ with an origin at $h$ and fixed site types for guards and packet positions. In each marked $B_t=w_t J_t R_t$, the first symbol of $R_t$ is $q_u$ of the preceding visit $u$, or the initial $r_i$ at a first visit. This recovers all predecessor chains with a fixed marking alphabet.

## Mixed guard boundaries

The preliminary pin $f_t U_t g_t$ precedes the marked clock in its slot-letter rotations. The later pin $g_{t-1}f_t V_t$ follows all forward slot operations. At an old/new boundary, the old block ending at $g_t$ and the new block beginning with $g_t f_{t+1}$ demand the same site. At a new/old boundary $g_t$ belongs to neither. For any fixed temporal boundary there is at most one gap straddling it per returning bank. A mixed phase can occur only between the return ranks of the two owners, allowing the endpoint banks as exceptions. These are incidence statements; equal abstract words alone do not certify native erasures.

The literal gap cost is $O(kn+n)$: gap interiors within each bank are disjoint. This estimate and the group proof alone give no superexponential sphere bound.

## Independent guard resets and paired terminal visits

There are two variants with the same bank moves. In the first, the postpass isolates $f_t V_t$ for *every* $t$. The cut is $(g_{t-1},d_t)$ with $g_0=h$. This gives $f_t=1$ independently and then $g_t=1$ from the preliminary pin. For transitivity the new edges link $d_t$ to $h$ via $g_{t-1}$.

For the second variant, put a fresh $\delta_t$ just before every $f_t$. The preliminary sweep uses $(\delta_t,g_t)$, so it cuts the same $f_tU_tg_t$ and leaves $h\delta_1\cdots\delta_n$. The postpass now cuts $\delta_t f_t V_t$ using the same switches as in the first variant. For each slot insert one extra out-and-back $(\delta_t,f_t)$ on the return. The original bank switches never touch $\delta_t$, whose successor there is always $f_t$. The extra excursion pins $f_t$ at any chosen return stage, including immediately before or after retaining an endpoint daughter. The two sweep pins then kill $g_t,\delta_t$ and the preliminary remainder kills $h$. There are $7n+k+1$ names and $14n+2k$ switches. Transitivity uses the path through the edges $h d_1$, $d_1 f_1$, $f_1\delta_1$, $\delta_1g_1$, $g_1d_2$ and their continuations. The other names attach as before.

For a two-visit bank let $u$ be its first and $v$ its last visit. Either daughter between the exchanged switches can be retained. The complementary daughter begins
$$
          f_u\, y_u\,s_i\,x_u\, g_v ,
$$
then runs through the complete guarded slots later than $v$, through $h$ and all slots earlier than $u$, and optionally through $\delta_u$ back to $f_u$. Indeed $q_u$ formerly led to $y_u$ and is now the final site on the other daughter. After imposing the short pins the original combined circle has value one: it consists of full clock slots, guards and the inserted complete bank, whose three factors $R_v,s_i,D_v$ occur between the terminal $J_v$ and $g_v$. Therefore the two daughter relations are equivalent in the presence of the short pins.

Let $n=2k$ with $k$ even, and take first-lap order $1,\ldots,k$. Return in this same bank order. Divide second-lap positions into successive pairs $v,v+1$. Keep the complementary daughter at the first position of each pair and the ordinary daughter at the second. Both contain $f_{v+1}$. The first contains $h$ and the second contains the midpoint guard $g_k$. The two anchor rotations therefore give the source and target rows in return order within the two classes. An extra interleaving word of $k$ bits orders their union by first-lap label. Equality of the marked $f_{v+1}$ at the two rows then recovers the unordered matching on these $k$ labels. All $(k-1)!!$ matchings are realized; the interleaving multiplicity is at most $2^k$. This conclusion concerns the raw selected rows. A shortening for this count has to preserve the marked pairs, or another inverse with at most exponential loss.

The [switch verifier](verify_detached_bank_switches.py) checks 3,477 closed schedules across the three versions, including the two return daughters, exact switch count and transitivity. It also checks the two-anchor inverse on all 746 permutations at $k=2,4,6$.

For a matching orient each neighbouring terminal pair so that its left member is earlier in return order. Every unordered matching admits this orientation. The two switches of the extra excursion for $t=v+1$ can be separated: park $f_t$ as a singleton just after completing the bank at $v$ and restore it before beginning the bank at $v+1$. The parked switches are $(\delta_t,f_t)$, disjoint from all intermediate switches and other parked pairs. No interval of an intervening bank then contains $f_t$; its guarded slot is simply $\delta_t[\mathrm{slot}_t]g_t$. Both marked daughters still see $f_t$. A parked singleton remains in its own cycle. The complete clock and switch budget are restored after the last bank. The verifier checks the adjusted literal arcs and endpoint readout in all 97 oriented terminal orders through six banks. Pricing the other stationary guards and preserving the two marked endpoints simultaneously remains a separate issue.

There is a separate way to suspend a target terminal visit $t=v+1$. Do its first two return switches immediately after the earlier source bank of $v$ has finished. Leave its firing circle $w_t J_t R_t$ detached until the target bank is reached, then execute its remaining two switches, including the usual exchange with its first visit. During the suspension the target's slot on the main clock contains just $s_i D_t=s_i x_u$, where $u$ is that target bank's first visit. This follows directly from cutting $J_t R_t w_t$ from $s_i J_t R_t w_t D_t$. Other banks work at different slots and with different names. The source's complementary daughter contains the original complete $V_t$ and the target's ordinary daughter contains $U_t$. Both still see $w_t$ and can be matched using it. All intermediate banks see the stated two-letter slot instead. This rearranges existing switches. In the original group the target $J_t$ is trivial, $D_t=J_t$ follows from its retained firing and bank rows, and $s_i=1$. Thus the suspended slot also evaluates to one in every other bank's gap and does not affect the group proof. The same 97 directed terminal orders pass the exact suspended-slot check. The argument does not supply a literal singleton for $x_u$ during the suspension.
