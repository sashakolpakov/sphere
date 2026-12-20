# Fixed offsets in the Klein mother

Use the connected [binary addition tables](binary-addition-tables-in-the-klein-mother.md)
on $H=\mathbb F_2^k$, with $m$ cells and $s$ circuits. Put
$r=s-m/2-1$. For any nonzero $a\in H$ let $b$ be the number of
black tiles with offset **different** from $a$.

For a pass on more than four cells,
$$
                          7b\ \ge\ 3(r+1).
$$
The same holds after interchanging black and white. In particular,
fixing the offset on one whole side allows only the single common
tile. That tile passes since its digons identify all four edge labels.

## Four coordinates

Write $K=\mathbb F_2^2$, identifying the move indices with their
directions in the binary table. Thus $i h$ denotes $(i_1h,i_2h)$.
Use the global edge colours $i\in K$ supplied by the Klein quotient
for a pass. At tile $v$ the incident cell of colour $i$ is
$u_v+i h_v$, where $h_v$ is its offset. For each $i,j$ circuit,
$$
                            \sum_v h_v=0
$$
over its visited vertices. Indeed the two cell positions at each turn
sum to $(i+j)h_v$, all edge positions occur twice, and $i\ne j$.

Let $E_i h\in H^4$ place $h$ in slot $i$ and zero elsewhere. On an
edge of colour $i$ joining $v,w$ place $E_i(h_v+h_w)$. This additive
labelling sums to zero on every circuit by the preceding identity.
The group test implies that the labelling is a difference of vertex
potentials $A_v\in H^4$. One can see this by normalizing the labels
on a tree and then applying the test in the additive group $H^4$.

Write $\sigma X=\sum_i X_i$ and $\rho X=\sum_i i X_i$. Choose the
common additive constant so that
$$
                    \sigma A_v=h_v,\qquad \rho A_v=u_v.
$$
These conditions can be set at one vertex since $(\sigma,\rho)$
is onto. They propagate along each edge by the formula for its label
and the equality $u_v+u_w=i(h_v+h_w)$. Hence every cell has a lift
$$
            X_e=A_v+E_i h_v=A_w+E_i h_w,\qquad
            \sigma X_e=0,\qquad \rho X_e=\text{cell position}.
$$
The joint kernel of $\sigma,\rho$ consists of the diagonal vectors
$(h,h,h,h)$. These formulas commute with quotienting $H$.

## Counting short circuits

Two distinct cells of one tile determine its offset and the entire
tile. Thus a repeated edge between a pair of vertices would give a
common tile, isolated by the two partitions. For $m>4$ every circuit
has length at least four. Let $L$ count circuits of length four.
Each cell occurs in three circuits, so
$$
           3m\ge 4L+6(s-L),\qquad L\ge 3(r+1).
$$

Call a black tile good if its offset is $a$. Reduce all coordinates
modulo $\langle a\rangle$, denoting reduction by a bar. The four
cells at a good tile have the same $\bar X$. Moreover they fill
their whole fibre under reduction of cell positions in $H^2$.

Consider a four-circuit of colours $i,j$ with both black tiles good.
The two white tiles $w,w'$ have the same offset $h$, by the
circuit sum. Necessarily $h\ne a$, since a white tile sharing a
cell and offset with a black tile would coincide with it. At one
good tile $v$, take $w$ on colour $i$ and $w'$ on colour $j$. Write
$k,l$ for the remaining two colours. Compare the colour-$k$ cell
at $w$ and the colour-$l$ cell at $w'$. Their reduced lifts are
$$
          \bar A_v+(E_i+E_k)\bar h,\qquad
          \bar A_v+(E_j+E_l)\bar h .
$$
Their difference is the nonzero diagonal vector with entry $\bar h$.
They therefore have the same reduced cell position and distinct
reduced lifts. Neither can lie at a good black tile, since that tile
would contain both cells and give them equal reduced lifts. Swapping
$k,l$ gives the same conclusion for the other two cells.

Consequently each such white tile has exactly two incidences with
good black tiles. These specify the unique possible four-circuit
of this kind through it, by the two colours. Every such circuit
therefore uses four distinct incidences with bad black tiles for
this count, disjoint across the circuits. There are at most $4b/4=b$
of these circuits. Each other four-circuit uses a pair at a bad
black tile, with at most six pairs per tile. Hence $L\le 7b$,
proving the claim.
