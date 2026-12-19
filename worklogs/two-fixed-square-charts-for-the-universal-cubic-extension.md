# Two fixed square charts for the universal cubic extension

Let $Y,Z$ act transitively together on $n$ sheets with
$$
                   c(Y)+c(Z)+c(ZY^{-1})=n+2.
$$
For these prescribed permutations consider all $K$ with
$$
 K^2=YKZ,\qquad
 Q_K=\langle x_i\mid x_i x_{Ki}=x_{Zi}\ \text{for all }i\rangle=1.       \tag{1}
$$
This includes the [universal symmetric actions in the cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) $\Lambda=S_3*_{C_2}S_3$. Products of permutations apply the rightmost factor first.

**Two fixed charts suffice.** The construction uses just two base squares. At every degree and for every prescribed pair above, fix a red chart and a blue chart, each with a common vertex rotation $\sigma$ on $8n$ sites. The relative identification from red coordinates to blue coordinates uses just
$$
            1\text{ on the root},\qquad K\text{ at }v,\qquad
            K^2\text{ at }w .
$$
It makes commuting red and blue matchings precisely under the numerical equation in (1). Their square presentation is exactly $Q_K$ after elimination. If $T(Y,Z)$ counts the passing permutations in (1), then
$$
                            T(Y,Z)\le384n S_{16n}.                    \tag{2}
$$
The cited cubic construction already gives a smaller tetrahedron cost. By its reverse inequality, unbounded normalized log counts for these identifications and for unmarked spheres are equivalent, even with $\langle Y,Z\rangle=S_n$ and the restrictions there on generator cycles.

## The two squares

Before joining the root copies use the following rotation and red matching on every sheet separately.
$$
 \sigma_0=(0\,2\,6)(1\,5)(3\,4\,7),\qquad
 R=(0\,1)(2\,3)(4\,5)(6\,7).
$$
The vertex types of the three cycles are $v,w,r$ in order. Start with a blue matching in red coordinates whose positive arrows carry these transports and whose reverse arrows carry their inverses.
$$
\begin{array}{c|cccc}
 \text{arrow}&0\to3&1\to2&4\to7&5\to6\\\hline
 B_K&K&K&Z&Z\\
 B_*&1&1&Z&Y^{-1}
\end{array}
$$
The last row specifies the **fixed** blue matching in blue coordinates. For $D$ acting as $K,K^2,1$ on sheets of types $v,w,r$, the first two transports of $D^{-1}B_*D$ are $K$, the third is $Z$ and the fourth is $K^{-1}Y^{-1}K^2$. Thus $D^{-1}B_*D$ commutes with $R$ exactly when it is $B_K$, equivalently $K^2=YKZ$. The orbits of the two matchings are then $2n$ squares.

## Joining the root without choosing K

On one sheet $\sigma_0 R$ has three cycles and the red pair is connected. With the fixed blue chart, ignoring sheet names for a moment, the three cycles of $\sigma_0 B_*$ and their actual sheet returns are
$$
\begin{array}{c|c}
 (3\,2\,5\,0\,4)& ZY^{-1}\\
 (1\,6)&Y\\
 (7)&Z^{-1}
\end{array}
$$
The blue pair is connected before any join. The root at port 3 allows $ZY^{-1}$ and, by moving to port 7 at the same vertex, also $Z^{-1}$. Together they generate $\langle Y,Z\rangle$. The number of blue product cycles is $n+2$.

Choose a spanning tree of the sheet graph of $ZY^{-1},Z^{-1}$, retaining the generating arrow on each edge. For each selected arrow $s\to t$ of the first permutation, left multiply the vertex rotation by the swap of sites $(3,s),(3,t)$. For the second permutation use $(7,s),(7,t)$. In any cycle of either permutation the selected edges form directed paths. Apply the swaps in order along each path. This gives $\sigma$.

Each swap joins two distinct root cycles and two red components, since the selected edges form a tree and originally the sheets were separate on the red side. It therefore joins two red product cycles. On the blue side it **splits** one product cycle. Indeed, in the first return to the specified port the arrow $s\to t$ is still present. Left multiplication splits off $s$, preserving the successive arrows on the rest of the path. The two ports lie on different base product cycles, so the two lists do not interfere. At the end there is one root cycle, and the counts are
$$
      c(\sigma)=2n+1,\qquad c(\sigma R)=2n+1,\qquad
      c(\sigma B_*)=2n+1.
$$
Both pairs are connected. For the blue pair, the single root cycle contains all copies of the root, and every other type connects to it by a path avoiding the root until the last step. These counts give the two permutation Euler equalities. As $D$ commutes with $\sigma$ the same blue test holds in red coordinates. All swaps were chosen from $Y,Z$ alone.

## Native group and recovery

Use the [square criterion](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md), with the single root letter set to one. Denote the other letters by $v_i,w_i$. The two rows of four letters at sheet $i$ are
$$
            (v_i,w_i,v_{Ki},1),\qquad(1,w_i,v_{Zi},1).
$$
On $(a,b,c,d)$ use the relator $c^{-1}ba^{-1}d$. The equations give $w_i=v_{Ki}v_i=v_{Zi}$. Eliminating the $w_i$ and putting $x_i=v_i^{-1}$ gives precisely the presentation in (1), even when the group is nontrivial.

The root cycle has length $3n$, and the other vertex cycles have length two or three. This is exactly the allowed degree profile for the cited square criterion. Each unmarked triangulation yields at most 48 coloured readings. In one such reading the connected red pair $(\sigma,R)$ can be identified with the prescribed red chart in at most $8n$ ways, since one site image determines the identification. Now the arrows $0\to3$ of the blue matching read back $K$ on the given sheet names. This proves (2).

## The fixed subgroup in the two-square graph

Use path order in the free group $F=\langle k,z\rangle$ acting by $K,Z$. The directed graph before the root join has edges
$$
    w\xrightarrow{k}v\xrightarrow{k}r,\qquad
    w\xrightarrow{z}v,\qquad r\xrightarrow{z}r.
$$
The subgroup read at $r$ is $L=\langle z,k^{-1}z^{-1}k^2\rangle$, by taking the two $k$ edges as a spanning tree. Its two generators act by $Z,Y$. This is exactly the index-six subgroup calculation in the cubic mother, with $z=c^{-1}$ in its notation. The graph is already folded. It has infinite index since it omits an outgoing $k$ arrow at $r$.

For $B$ the stabilizer of one sheet in $F$, the original $Q_K$ is $B/\langle\!\langle B\cap L\rangle\!\rangle_B$. Indeed, the connected graph lifted over the sheets using $K,Z$ reads exactly $B\cap L$ at a chosen root. Assign arbitrary group labels to the Schreier arrows of $F$ and normalize on a spanning tree of the sheet graph. Killing words from $B\cap L$ is equivalent to making the pulled-back labels differences of vertex potentials on this connected lifted graph. The potentials exist and are unique after fixing one value, by integrating along a tree. One can instead normalize the potentials at *all* root copies by sheet changes of coordinates, once the initial value is fixed. Each sheet has exactly one such root copy. Now the $z$ loop forces every $z$ arrow to have trivial label. The two occurrences of each generator must have the same increment, giving exactly the two square equations above. All changes have inverses by the same tree paths.

Thus the [relative stabilizer condition](the-relative-stabilizer-of-the-two-registration-graphs.md) is sufficient here as well as necessary. This direct argument uses the two squares themselves. The additional exterior words of the three-cycle transfer can change the answer.

## A six-sheet warning about adding exterior words

Take
$$
 K=(0\,4\,2)(1\,3),\qquad Z=(1\,2)(3\,4\,5),\qquad
 Y=(0\,1\,5)(2\,3\,4).
$$
These satisfy the prescribed numerical tests. The original group is trivial. In order, rows $0,3,1,4,5,2$ give $x_4=1$, $x_3x_1=1$, $x_2=1$, $x_5=1$, $x_3=1$, $x_0=1$.

In contrast, on this same passing square table the [three-cycle transfer](three-cycle-transfer-of-square-words.md) has a quotient $A_6$. Here are images in one-line notation on $0,\ldots,5$. Let $t_i$ be the extra square-root letter on the second square at $i$.
$$
\begin{array}{c|cccccc}
i&0&1&2&3&4&5\\\hline
v_i&523410&135402&420351&501432&251043&410253\\
t_i&450312&201345&012345&025341&213045&023145
\end{array}
$$
Use $w_i=v_{Zi}t_i^2$ and the first square-root letter $s_i=v_i t_i^{-1}v_i^{-1}$. These values satisfy both square-root equations. The reverse exterior products at $w_i,v_i$ amount respectively to $t_i=v_i^{-1}s_i^{-1}v_i$ and $t_i=s_{K^{-1}i}t_{Z^{-1}i}$. The verifier also multiplies the entire joined root word for the specified spanning-tree rule and checks that the even images generate a group of order 360. This shows why a lower bound proved in the original chart need not survive a second transfer with extra equations.

[Verifier of the two charts, the group reduction and the explicit quotient](verify_two_fixed_square_charts.py)
