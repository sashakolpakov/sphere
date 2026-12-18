# When local pins reveal the packet matching

Consider the [registered involution](reducing-a-registered-involution-to-one-cycle-test.md) with its two numerical slots 1 and 2. The following test applies when replacing its special slots by arbitrary private permutation tables, including extra sites used to pin a letter to one. It allows pins on any of the seven roles. It bounds the number of *packet matchings* that survive such a local repair.

On each packet keep the two slots 1 and 2 with their old transports, and use one further slot, called the port. For each pair $p,q=\pi p$, take a separate table containing its two $A$ ports, their two $B$ images, and any number of private sites. The permutation $H$ preserves this table and satisfies $H^3=1$. It sends the $A$ port of $p$ to the $B$ port of $q$ and vice versa. Pick **any** permutation $f$ inside this table. Put $w=f^{-1}$ and $h=HfH$ there. On the numerical slots use the old $w=h=f$ and $H$. The permutation $k$ advances each individual $A$ packet through its three slots and $P=Hk^{-1}H^{-1}$ retreats on the $B$ packets. These choices give the seven-block identity since
$$
               H w H^{-1} h H^2=H=PHk
$$
on the full material set.

Allow an arbitrary permutation $R$ on the seven roles over each private table, with each pair's seven-role table preserved. One may also add true singleton sites $Y=Z=D=1$ to any table and use them in $R$. Require the joins and the common clock of the [cube identification theorem](identifying-letters-by-the-cube-of-a-mother-generator.md). Finally allow the usual further pins of a spanning tree of the visible components. Assume each pair's two ports are connected within its private seven-role action when its $D$ arrows and its local $R$ moves are both used, discarding any unrelated components. Equivalently one may apply the argument below separately to each such connected component.

**Claim.** If the result passes, the two $A$ ports of each pair already belong to the same orbit of four **recoverable local permutations**. Consequently there are only exponentially many possibilities for the cyclically registered matching in the total number of sites. This conclusion also holds when the private tables and the local repairs depend on the matching. It does not bound the number of distinct sphere actions that could be stored *inside* the private tables themselves.

## The residual rank

Replace $k,P$ by identities, obtaining $Y_0,Z_0$. This leaves $D$ unchanged: all its seven transports are words in $H,w,h$ alone. The collapsed square $D^2=Y_0DZ_0$ still holds. Define
$$
 C_0=Y_0^{-1}D,\qquad Q_0=C_0 R C_0^{-1}.
$$
Inside private table $j$ let $b_j$ count the orbits of $Y_0,Z_0,R,Q_0$, and let $m_j$ count how many of these orbits contain its $A$ ports, read for instance in role 5.

After imposing the local pins the material group is a free product of the private square groups
$$
   G_j=\langle x_i\mid x_ix_{Di}=x_{Z_0i},\ x_i=x_{Ri}\rangle .
$$
Here is the elimination. The seven-block word substitutions reduce the unpinned square to $x_{ki}=x_i x_{Hi}x_{fi}^{-1}x_i$ since $J=H^{-1}hH^2=f$. Each of the original seven letters above a material site is a word using only its $H,w,h$ orbit. On a numerical $H$ triple write the three letters $a_i,b_i,c_i$ starting at $A_i$. If the numerical partner is $j=ui$, the unchanged $B,C$ equations give $c_j=b_i c_i$ and $b_j=c_i a_i$, with their versions at $j$. Solving gives $c_i=a_j^{-1}$ and $b_i=a_i^{-1}a_j$, and then $a_{ki}=a_i$. Thus both numerical advances preserve the packet's one $A$-port label. Substitute this label at the other $A$ slots. Each remaining $k$ advance is now the identity on labels, with no additional relation. The seven-block substitutions restricted to each private table reverse to its collapsed square equations. Every local pin stays in its respective factor, since its seven letter words use only the local $H,w,h$. Adjoined singleton letters are already trivial.

Each $G_j$ maps onto a free group of rank $b_j-1$. Indeed, assign free potentials $z_U$ to the local orbits, setting one of them to one, and put $x_i=z_{[i]}^{-1}z_{[Di]}$. The square gives the first relations. For the others, $i,Ri$ have the same orbit, as do $Di,DRi$, by $DR=(Y_0 Q_0 Y_0^{-1})D$. The graph of these differences is connected by the stated connectivity with $D$ allowed. Following its paths gives every potential.

Now let $o$ be the number of global visible components after the local pins, namely the orbits of $YQ,ZR$ for $Q=(Y^{-1}D)R(Y^{-1}D)^{-1}$. Prefix joins preserve all old cycles, so this orbit relation includes $Y,Z,R,Q$ individually. In the seven-block coordinates the orbits of $Y,Z$ are precisely the material orbits of $P,k,w,h$, since their untransported arrows contain a spanning tree of the seven roles. They contain the orbit relations of $Y_0,Z_0$ and of $Y_0^{-1}Y$. They therefore also contain, after adjoining $Q$, the relation of
$$
                  Q_0=(Y_0^{-1}Y) Q (Y_0^{-1}Y)^{-1}.
$$
All the $A$ ports lie in one global orbit by the numerical ring. Every numerical $B,C$ site joins the corresponding private $B$ port via $P,w$, and every numerical $A$ site joins an $A$ port. It follows that
$$
                     o\le 1+\sum_j (b_j-m_j).
$$
A spanning tree of the global components supplies at most $o-1$ further relations. The abelianization *after all these pins* thus has rank at least
$$
                         \sum_j(m_j-1).
$$
In particular even one separated pair prevents a pass.

## Reading the local orbits

For a common full clock $L$, the four permutations $Y,Z,YQ,ZR$ are prefixes of $L$. Up to simultaneous conjugacy they have at most $\mathrm{Cat}_n^4$ possibilities on $n$ indices. If fresh tree pins have already been attached, mark and delete their singleton sites in the two enlarged rotations to recover the intermediate pair. Equivalently the intermediate join is itself a prefix on the enlarged set before deletion. Marking roles, banks and numerical slot types uses a constant alphabet.

The seven role coordinates read $w,h$ and $Y_0$ by the prescribed identity transports on a spanning tree, so $Z_0$ follows as well. The four prefixes give $R,Q$, and the displayed formula gives $Q_0$ without knowing $D$. Thus the four local permutations, restricted to the marked private sites, are available from exponentially many readings. Once $m_j=1$ their orbits link exactly the two $A$ ports belonging to the same pair. The numerical $w$ on the two numerical slots and the packet rotation $k$ give their cyclic order. This establishes the count for the matching.

More quantitatively, allow $k$ further relations after the indicated local operations and the component tree. If the resulting group is trivial, at most $k$ pairs can have their two ports in separate local orbits. For each visible reading, mark the exceptional ports with one bit per site; every other mate is already read from its orbit. Pairing the exceptional ports costs at most $(2k-1)!!$ choices, interpreted as one at $k=0$. The resulting bound on the number of cyclically registered matchings is $K^n(2k-1)!!$. In particular a superexponential matching count under this repair requires the number of further relations to exceed order $n/\log n$ along the witnessing sequence.
