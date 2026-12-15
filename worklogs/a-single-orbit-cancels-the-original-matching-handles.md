# A single orbit cancels the original matching handles

There is a linear-cost attachment that preserves a superexponential matching inventory and cancels every original tube except the one joining the two source balls. All the genus that remains is accounted for by new handles whose two mouths lie on the same source ball.

Take $t=km$ numbered tubes, with $k,m\ge2$. Number them by a pair $(i,j)$, where $i$ runs through $k$ consecutive blocks in the numerical row and $j\in\mathbb Z/m$. Choose any $k$-cycle $\sigma$ of the blocks and any $k$ phases with $\gcd(\sum_i p_i,m)=1$. Then
$$
                         T(i,j)=(\sigma(i),j+p_i)
$$
is a single $t$-cycle. Indeed $T^k$ translates each block by the sum of all the phases. There are exactly
$$
                         (k-1)!\,m^{k-1}\varphi(m)
$$
such $T$. Its action determines $\sigma$ and every phase in the fixed numbering.

Take the oriented ribbon dipole with $t$ bands, numerical rotation $a$ at its first vertex and rotation $T$ at its second. Begin with the product of this ribbon surface and an interval. Mark the middle ribbon surface, both vertex disks, the bands, its orientation and the origin of the first row. The marked rotations recover $T$. All these roles have a fixed palette. The compact product is two vertex balls joined by $t$ edge handles.

On each of the two ends, replace the first vertex disk of the **attaching patch** by $k$ disjoint smaller disks, each carrying the band slots of one consecutive block, in order. One can cut the original disk into these sectors by disjoint arcs in the gaps between blocks, leaving a small unused patch between them. Keep the second vertex disk whole. The two ends now have matching patches with $k+1$ vertex disks each. The correspondence sends the first-end block disk $i$ to the opposite-end block disk $\sigma(i)$ and sends the second vertex disk to its opposite-end copy. On bands it acts by $T$. At a block disk it preserves the band order by a rotation of $p_i$ slots. At the unsplit disk it preserves the rotation $T$ by advancing one slot. The two horizontal ends have opposite induced boundary orientations, so these maps define an orientable product attachment.

Omit any one band of this correspondence on both ends and attach the product over the rest. Its $k+1$ vertex disks add $k+1$ new 1-handles. Each of the $t-1$ band products adds a 2-handle going once over old tubes $u$ and $T(u)$ and missing every other old tube. These edges form one path on the old tubes. The leaf cancellation induction leaves two source balls joined by one old tube, together with the $k+1$ new handles. The old tube with the two balls is a ball. The resulting manifold is therefore a handlebody of genus $k+1$. Both mouths of each new handle were on the same original vertex ball. A filling using this fact must still control the attached band products at its mouths. [Geometric cancellation and mesh proof](square-roots-of-a-rotation-cancel-a-forest-of-handles.md)

All the boundary patches, middle marks and attachments have triangulations of total size $O(t)$, uniformly in $k,m$. Use disk fans with one sector per slot and constant-size prisms on the bands. The mesh realizes the attachment; cancellations only certify its homeomorphism type. Consequently the original marked middle remains available to the inverse. Forgetting finite marks costs $\exp(O(t))$, and there are only $O(t)$ possible sizes. As a concrete thin scale, take
$$
          m=\left\lfloor\frac{\log k}{\log^* k}\right\rfloor,
          \qquad t=km .
$$
Stirling's formula gives at least $\Omega(t\log^* t)$ in the logarithm of the unmarked count over these sizes, with genus $k+1$. This conclusion concerns handlebodies. A sphere count at the same scale requires a completion which retains enough of the block cycle $\sigma$ at comparable tetrahedron cost.
