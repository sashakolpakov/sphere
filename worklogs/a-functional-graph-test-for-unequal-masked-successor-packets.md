# A functional graph test for unequal masked successor packets

Use left composition in the [one-hub masked successor](nontrivial-packets-beside-one-masked-successor-hub.md). Take $m$ hub sites with full cyclic order $s$ and $m$ leaves $E$. Each packet of $K$ consists of a hub $i$ followed by the ordered list of children $c^{-1}(i)$. A parent may have no children. The numerical clock is $\lambda=Kf$, with $f=s$ on the hub and the identity on $E$. Mask exactly $E$. The coefficient $\psi$ fixes the hub and acts by $p$ on $E$, where $p^{-1}$ is a prefix of the induced numerical clock. Require the successor $v$ to interchange the two banks. This allows binary branches, empty packets and arbitrary higher arities with total $m$ children.

Choose a bijection $t$ from hubs to $E$, put $h=t^{-1}pt$, and let $I_t$ interchange $i,t i$. Form the directed graph on hubs with outgoing arrow
$$
                       i\longrightarrow c(t i).
$$
Each component has one directed cycle. A child of vertex $j$ means a hub $i$ with $c(t i)=j$, in the order of its slot $t i$ in the packet of $j$. Let $w$ be the first return of $KI_t$ on the hubs and set $b=h^{-1}w^{-1}h$.

**Exact criterion.** For the numerical and group tests to pass for some such $v$ with $v|_{\rm hub}=pt$, it is necessary and sufficient that

1. at each directed cycle vertex the preceding cycle vertex is its first child,
2. $b\le s$ in transposition length,
3. the following group is trivial:
   $$
     \langle d_i\ (i\text{ a hub})\mid
                 d_{c(p t i)}d_i=d_{c(t i)}\ (i\text{ a hub})\rangle .
   $$

Under these conditions the exact choices of $g=v^2|_{\rm hub}$ are the interval $b\le g\le s$, including the full clock $s$. Once $g$ is given, $v$ is determined. The final free prefix in the masked construction has at least one admissible choice. Thus a superexponential count of the successful $c,p,t$ in fixed clock names suffices directly, including when all packets have at most three sites.

## Proof

Write $H=pt$ for the hub-to-leaf leg of $v$ and $J=gH^{-1}$ for the leaf-to-hub leg. In the [two-potential presentation](recovering-the-masked-successor-from-two-restrictions.md#two-systems-of-potentials), pin the common hub potential to one. At a leaf $e$ its masked row gives $z_e=d_{c(p^{-1}e)}$. At hub $i$ its row gives $1=d_i z_{H i}^{-1}d_{c(H i)}$. Substitution gives the asserted relator in the indicated order. This is elimination with coefficient one, so the calculation gives the full nonabelian group.

For the masked numerical test, $X=v^{-1}\psi$ alternates the banks, and $Y=\psi^{-1}f^{-1}v^2$ preserves them. There are zero $X$-cycles only on leaves and $c(s^{-1}g)$ $Y$-cycles only on hubs, where $c(\cdot)$ on a permutation denotes its cycle count. The product of the two first returns on hubs and leaves respectively is
$$
                       Z=(H^{-1}pJ^{-1},\ p^{-1}HJ).
$$
Multiplying gives $vZ^{-1}=I_t(hgh^{-1},1)$. If $\mu$ cycles of $KI_t$ lie wholly on leaves, then $c(KvZ^{-1})=\mu+c(whgh^{-1})$. Thus the exact remaining comparison $|KvZ^{-1}|=c(s^{-1}g)-1$ is
$$
                         |whgh^{-1}|+|g^{-1}s|=\mu-1.          \tag{1}
$$

Suppose the outgoing graph has $a$ components. Treat each packet as a vertex with its listed cyclic order and each $I_t$ pair as an edge. This rotation on a connected unicyclic graph has two $KI_t$ cycles. Indeed deleting a pendant edge preserves the number of cycles, and a cycle of ordinary degree-two vertices, including a loop or parallel pair, has exactly its two directional circuits. Consequently $c(w)=2a-\mu$. On leaves $KI_t$ goes from child slot $t i$ to the first child slot at $i$ if one exists and otherwise to hub $i$. A leaf-only cycle therefore traces the unique directed cycle in reverse, taking a first child at every step. There is at most one per component, with equality exactly under condition 1.

The left side of (1) is at least $|whsh^{-1}|\ge c(w)-1$ since $s$ is full. Hence (1) forces $\mu\ge a$, so $\mu=a$ and $c(w)=a$. Now $\mu-1=m-1-|b|$, and (1) is precisely $|b|+|b^{-1}g|+|g^{-1}s|=m-1$. This proves all claims. Marking a numerical hub and the masks recovers the parameters with at most exponential loss by the [three-bank inverse](a-full-masked-successor-already-carries-the-universal-square.md#recovering-the-names-and-the-parameters). In particular a bitmap identifies the hub in the marked numerical $\lambda$ order, and $p,t,g$ follow from $\psi,v$.

### Making every packet have two or three sites

A packet with no active children can receive one additional masked leaf fixed by $f,\psi,v$. More generally any number of such fixed leaves may be inserted in the $K$-lists. Each new leaf contributes a single row $z_e=d_{c(e)}$ determining its new variable. In the numerical comparison it adds one $X$-cycle lying wholly in the mask, while $vZ^{-1}$ fixes the new leaf. Hence inserting it into a $K$ cycle preserves the number of $KvZ^{-1}$ cycles and increases $|KvZ^{-1}|$ by exactly one. Both sides of the comparison increase equally. Both prefix conditions survive insertion of fixed sites into the numerical clock. Marking the added sites costs a bitmap, so the incoming data are recoverable at exponential loss. In particular the exact positive test with $|c^{-1}(i)|\le 2$ embeds with linear overhead into the sector in which **every** packet has two or three sites.

## Registration of the nonempty packets

On equality, each $w$ cycle lists all the vertices of one directed component. Record the component in the $h^{-1}$ names with its ordered child lists. This costs exponentially overall given $b$: in each cycle choose a starting position, cut its component's cycle at one marked arrow and give the resulting plane tree with its root, detached child slot and endpoints marked. The number of phase and marking choices is polynomial in each component size. Together with the $w$ traversal from its start, the plane code identifies the vertices in the given $b^{-1}$ order. Denote the child in position $j$ at $i$ in this relabelled component by $F_j(i)$, and the ordinal of a numerical slot $e$ by $o(e)$. Set $G=h^{-1}$ and $\xi=t^{-1}p^{-1}$. Then
$$
       \xi(e)=F_{o(e)}(G(c(e))),\qquad
       G(\xi(p e))=\xi(e),\qquad
       d_{\xi(p e)}=d_{c(p e)}^{-1}d_{c(e)}.                 \tag{2}
$$
Indeed the relabelled child in slot $e$ is $h^{-1}t^{-1}e=\xi(e)$. The other identities follow by substitution. The restriction of $G$ to hubs with nonempty numerical child lists recovers all $\xi$, hence $t$ and $G$. Every $d_i$ outside these hubs appears only in its own left-hand side and can be deleted immediately.

A missing component has a direct test. Each directed component must contain some $c(pt i)$ with $i$ a nonempty parent. Otherwise set $d_i$ for nonempty parents to one common binary value per directed component. For rows with $i$ a nonempty parent, the two values at $i,c(t i)$ are already equal, so only the components hit by $c(pt i)$ are pinned. All empty-parent rows determine their own $d_i$. A missed component then gives a nontrivial character, since each component has a cycle and contains a nonempty parent.

The fixed chart data impose a stronger connectedness requirement. Let $F$ denote the relabelled parent function (forget the child ordinals). Form a graph $Q$ on the numerical hubs by adding all edges $x,Fx$ and $c(e),c(pe)$. These data are known before $G$. Write $[x]$ for the component of $x$. For an actual registration, denote the components after adding all edges $i,Gi$ by $\mathcal O$. The group in (2) has a free quotient of rank
$$
                      \#\operatorname{comp}(Q)-|\mathcal O|.
$$
In fact, give one free $a$ to each $Q$ component and pin one to the identity in each enlarged component. Write $d_i=a_{[i]}^{-1}a_{[Gi]}$. In a row $d_jd_i=d_k$ with $i=\xi(pe), j=c(pe), k=c(e)$ one has $[j]=[k]$ by a slot edge, $[i]=[Gj]$ and $[Gi]=[Gk]$ by the two parent edges. This proves the row in free words. Products along $G$ edges generate all free letters from the pins. Thus on a pass $G$ preserves every $Q$ component. All slot equations then split on these known components, so if their sizes are $q_1,\dots,q_a$, the remaining registrations number at most $\prod q_i!$. A registration cannot freely permute even isomorphic components.

There is also an exponential bound when arities are uniformly bounded and every group letter is killed by the following elementary procedure on the original rows. Seed with all units $d_i=1$ from $j=k$ and $d_j=1$ from $i=k$. Continue by pinning the third occurrence of a row once the other two are pinned. When $j=k$, the two child positions in (2) show that $Gi$ is a sibling of $i$ in the recorded chart. Mark such $i$ and specify its sibling at bounded cost. When $i=k$, $t i=e$ is the slot of a self-loop in the original directed graph. Condition 1 makes $e$ the first slot of the known packet of $i$. Mark $i$; then $j=c(pe)$ and $G j=F i$ are fixed. Given two known registrations, the third one can now be recovered at no further cost. From $Gj,Gk$ enumerate the incident $p$ edges joining $j,k$ and read both $i,Gi$ from the child slots. From $i,Gi,Gj$, the position of $i$ in the child list of $Gj$ identifies $pe$, hence $e,k$ and $Gk=F(Gi)$. The remaining case follows by starting with $Gi$ in the child list of $Gk$. Trying these operations on all already known pairs only makes forced assignments. Hence if this procedure exhausts the letters the seeds and rooted component charts yield an exponential record.

In particular, independent permutations of identical unbranched copies of a **passing** registered system cannot supply a new lift when both recorded child lists and $p$ act separately and identically on the copies. To see this, fix the projected registration $G$ and let $\gamma_i$ be the fibre permutation on its arrow from hub $i$. The first identity of (2) gives the fibre action $\gamma_{c(e)}$ on $\xi(e)$. The second identity forces
$$
                   \gamma_{\xi(pe)}\,\gamma_{c(pe)}=\gamma_{c(e)}.
$$
Indeed these are exactly the equations on the fibre permutations. Substituting $d_i=\gamma_i^{-1}$ into the last identity of (2) gives them in the indicated order. Triviality of the base group therefore forces every $\gamma_i=1$. This still allows arrangements with transports in the coefficient or the recorded component lists.

Even a base with nontrivial group cannot give a passing nonidentity lift in these pure-copy coordinates. Indeed its lifted return equations are
$$
 d_{\xi(pe),\,\gamma_{c(pe)}k}=d_{c(pe),\,k}^{-1}d_{c(e),\,k}.
$$
Put $d_{i,k}=a_k^{-1}a_{\gamma_i k}$, using free $a$'s with one $a_k$ pinned on each orbit of all the $\gamma_i$. These labels satisfy the equations by the fibre equality just proved. Their image generates all unpinned $a_k$, by following any path of $\gamma_i$ arrows from an orbit's pin. The lifted group therefore has a free quotient of rank equal to the number of copies minus the number of orbits.

[Direct comparison with the two original masked returns and the native binary presentation](verify_variable_arity_masked_successor.py)
