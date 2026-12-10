# Where the permutation length goes in the two-wall construction

The stationary permutations in the [paired construction](paired-four-cycle-banks-and-a-factorial-projective-sum-family.md) may be arbitrary elements \(\alpha,\beta\) of \(S_k\). Keep its two wall disks, take a full \(k\)-cycle \(Y\), and rotate the second disk by \(P=Y^a\). Write \(d=c(P)\) for the number of cycles of \(P\), \(\ell=k/d\) for their common length, and \(|u|=k-c(u)\) for transposition length. Define

\[
E=\frac{|\alpha|+|\alpha P|-|P|}{2}
  +\frac{|\beta|+|P^{-1}\beta|-|P|}{2}.
\]

Both summands are nonnegative integers by the triangle inequality and permutation sign. If the bottom page has \(h\) components and their genera sum to \(g\), then

\[
                      E=(d-h)+g.
\]

The same identity holds for the top page with its own component and genus counts. Moreover, killing the fundamental group of each bottom component by coning it **separately** leaves

\[
                     F_{d-h}*C_\ell .
\]

Thus in a componentwise planar cap every unit of excess becomes one free generator. This measures the topological cost of retaining permutations away from shortest transposition paths in this construction.

## Ribbon and group calculations

For \(i=\alpha,\beta\), the stationary sheet permutation satisfies \(C_i(E_x)=X_x,\ C_i(X_x)=E_{ix}\). Its cycles give \(c(i)\) end disks. The incoming \(f_x\) band joins the \(\alpha\)-block and the \(\beta\)-block of \(x\). The \(g_x\) band joins the \(\alpha\)-block of \(x\) to the \(\beta\)-block of \(Px\). Following these bands identifies exactly the orbits of \(\langle\alpha,\beta,P\rangle\). In particular \(h\le d\).

The page has \(c(\alpha)+c(\beta)\) disks and \(2k\) bands. Following the two wall permutations around a cuff gives \(P^{-1}\beta\) on \(X\) and \(\alpha P\) on \(E\), so

\[
2h-2g=c(\alpha)+c(\beta)-2k+c(P^{-1}\beta)+c(\alpha P).
\]

Substitution of \(c(u)=k-|u|\) gives the identity. On the top page the disk counts are unchanged by conjugation. The cuff permutations also agree literally because \(Y\) commutes with \(P\). In the top \(f\)-slot numbering the \(\alpha\)-blocks are transported by \(Y^{-1}\), so the component count there is the number of orbits of \(\langle Y^{-1}\alpha Y,\beta,P\rangle\). This proves the top identity without assuming that both ends have the same components.

For the coning calculation use the [shared disk and spoke spine](bottom-disk-wall-products-in-the-cheap-halves.md). In each half, cutting a minimal word along its co-cores gives one ball per stationary cycle. Each cut ball meets the bottom disks and the cut wall \(D_X\) in a single disk, irrespective of the stationary cycle lengths. After identifying \(D_X\), the resulting spine has one hub, a vertex per bottom end disk, and two spokes per tag. Identifying \(D_E\) adds one further loop \(t\) at the hub. The \(f\) relations at a coned page component identify the two spokes at \(x\). With \(u_x\) directed from that cone vertex to the hub, the \(g\) relations read \(u_{Px}=u_x t\). The presentation has a different cone vertex for each component. Set one spoke to the identity in each component by a spanning-tree choice. Following the relations around all \(d\) cycles leaves \(d-h\) independent spokes and the relation \(t^\ell=1\). A planar component can be capped by a ball along its whole chart. If each remaining top component is planar as well, capping the resulting sphere boundaries preserves this group.

## The finite-group specialization

For this direct cap to have finite group, \(h=d\) is necessary and sufficient, assuming a closed cap as above. Each \(P\)-orbit must then be preserved by \(\alpha\) and \(\beta\). If the bottom components are planar, \(E=0\). On each orbit both length inequalities must be equalities. Equivalently, \(\alpha^{-1}\) and \(\beta\) lie on shortest transposition paths from the identity to the full cycle \(P\) on that orbit. There are \({\rm Cat}_\ell\) possibilities for each: these are the noncrossing partitions in the circular order of \(P\), with the induced order on each cycle. [Biane's geodesic characterization](https://doi.org/10.1016/S0012-365X(96)00139-2)

Conversely, make any two such choices independently on each orbit. The bottom components are planar. Conjugation by \(Y\) permutes the \(P\)-orbits, so the top also has \(d\) components and the same identity forces them all to be planar. Both actual end charts admit the linear ball caps. For canonical labelled \(Y\) and a fixed power \(P\) the number of these stationary pairs is exactly \({\rm Cat}_\ell^{2d}\). Allowing all wall rotations and simultaneous sheet renaming gives at most \(k\,16^k\) different permutation records. The count concerns the recorded permutations. Arbitrary additional triangulation choices, a new boundary surface, or a different filling require their own analysis.

The independent check walks the corners on both ends for every pair of stationary permutations and every power of the canonical cycle through \(k=5\). Its 74,421 inputs give 148,842 end pages and 7,523 zero-excess inputs. It verifies the component and genus identities and the exact Catalan count. [Exact checks on the two end tables](verify_stationary_page_excess.py) · [Recorded output](stationary-page-excess-verification.json)
