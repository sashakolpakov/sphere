# Alternating leaves in four positive permutation returns

For a permutation $P$, write $W(P)$ for its cycle words, each site giving one positive letter. Start with old permutations $U,V,T_0$. Extend $U$ by inserting new letters from $A$ into its cycles, fixing $B$ pointwise. Extend $V$ by inserting letters from $B$ into its cycles, fixing $A$ pointwise. Denote the extensions by $U',V'$. Take $T'=T_0\sqcup h$, where $h$ is a permutation of the new sites. The four systems are $W(T'),W(U'T'),W(V'T'),W(U'V'T')$.

Killing the old letters gives a necessary quotient on new letters only,
$$
                          W(h),\quad W(uh),\quad W(vh),\quad W(wh).
$$
Here $u,v,w$ are the first returns on $A\cup B$ of $U'(T_0\sqcup1), V'(T_0\sqcup1), U'V'(T_0\sqcup1)$ respectively. The operation $h$ is encountered exactly once between returns to this subset. In particular $u$ fixes $B$ and $v$ fixes $A$. The conclusions below apply for any $T_0$, including when the new letters are attached at vertices left unmatched in a bipartite tree.

## Matching one run of each kind

Fix an ordered collection of nonempty $A$-runs and $B$-runs. Vary their pairing, each mixed cycle of $h$ consisting of one run of each kind, with the end of each run followed by the start of its partner. Kill all letters except the last of each run. The $h$ words make the two retained letters in each paired cycle inverse. A step out of an $A$-end in $uh$ still traverses its entire $B$-run since $u$ fixes $B$. The two surviving occurrences cancel. The analogous cancellation works in $vh$ with the types exchanged.

Write $h=g f$, where $g$ closes every run separately and $f$ pairs the two terminal sites of matched runs. Upon projecting away run interiors the final words are the cycles of $w'f$, with $w'$ the first return of $wg$ on the run ends. This permutation is independent of $f$. Orient each $f$-pair with its two letters inverse. Then the last words are the face words of the ordinary oriented ribbon map with vertex rotation $w'$ and edge reversal $f$. Its vertices have all been identified in the presentation on the paired letters. The group is the free product of its component surface groups with a free group of rank $c(w')-o(w',f)$. Indeed identifying vertices in a connected cell complex adds one free factor for each identification, and identifying one vertex across different components forms their free product. Thus a pass requires one vertex and zero genus in every component. Its possible pairings are just noncrossing matchings within the fixed $w'$-cycles, an exponential inventory even when run lengths vary.

## Two turns of each kind with a matching at the last return

Use new leaves $A_i,B_i$ with
$$
              h(A_i)=B_{fi},\qquad h(B_{fi})=A_{pi}.
$$
Assume $p$ is a perfect matching of the $A$-indices. Suppose $u$ on $A$ and $v$ on $B$ are full, $p$ is noncrossing in the $u$ order and $p'=fpf^{-1}$ is noncrossing in the $v$ order. Suppose $w$ matches the two types, identifying their index sets via this fixed matching. At fixed full $u,v$ the number of possible $p,f$ in this sector for which the four systems give a trivial group is exponential in the number of new sites.

Put $z_i=x_{A_i}x_{B_{fi}}$. The first two word families become $W(p),W(up)$ on $z_i$. For a noncrossing matching below the full $u$ these kill all $z_i$: the pair words identify inverse darts, and the $up$ cycles are the faces of the one-vertex sphere map. The first and third families in $B$ coordinates likewise kill all products $x_{B_{fi}}x_{A_{pi}}$. Conversely these two sets of adjacent products imply all three families. The surviving group is free on one letter $Z$ per $p$-edge, read positively on $A_i$ and negatively on $B_{fi}$ for the same $i$. The fourth permutation restricts to $f$ on $A$ and, in the $f$-coordinates on $B$, to $f^{-1}p$. Its two systems therefore read the $Z$'s around each $f$-cycle positively and around each $f^{-1}p$-cycle negatively.

For each connected component of the ordinary map $(p,f)$ with $e$ edges, vertex and face counts give $c(f)+c(f^{-1}p)= e+2-2g$. Absent at least $e$ rows the group has positive rational rank, so $g\le1$ on every component of a pass. A separate condition over $\mathbb F_2$ determines which numerical sites form that component. Any potential $\lambda$ constant on the joint $(p,p')$-orbits gives a character
$$
                     Z_{[i]}\longmapsto \lambda(i)+\lambda(fi).
$$
Its value is unchanged at $pi$ since $fp=p'f$. It telescopes around an $f$-cycle and also around $f^{-1}p$, because $f$ carries the next site there to $pi$. The kernel of this construction consists of the potentials constant on $(p,f)$-components. Thus for a pass each $(p,f)$-component is exactly one $(p,p')$-orbit.

Both $p,p'$ have Catalan inventory on their fixed circles. Once they are given, each of their joint orbits is an alternating circuit of prescribed names. Record, for that circuit, the rooted genus-at-most-one map $(p,f)$. Rooted maps of either genus admit exponential codes via a plane spanning tree and a dual spanning tree with at most two remaining handle edges. In the recorded map recover $p'=fpf^{-1}$ and trace the $(p,p')$-circuit. The image of one dart now aligns every numerical name and recovers $f$ there. The product of the circuit sizes is at most exponential in their total. This proves the count without assuming a single alternating circuit in advance.
