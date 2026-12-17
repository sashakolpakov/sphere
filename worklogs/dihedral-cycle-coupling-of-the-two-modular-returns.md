# The two modular returns on a dihedral cycle

In the [two-puncture torus test](two-puncture-torus-returns-in-the-four-involution-cubic-action.md), take the two images \(X,Y\) involutive. Use \(p=xy,\ s=pz,\ h=p^2\), and impose the finite-order conditions \(s^2=(sh)^3=1\) on the permutations. The two puncture words are \(s\) and \(psp\), the latter conjugate to \(sh\). This gives the amalgam
\[
 (\langle s,h\mid s^2=(sh)^3=1\rangle)
   *_{\langle h\rangle=\langle p^2\rangle}
 (\langle x,y\mid x^2=y^2=1\rangle).
\]
Filling the first returns of the four finite-order words in the degree-\(m\) action removes their elliptic stabilizers at each local piece. Assume throughout that the modular permutations \(s,h\) give one connected planar dessin. Its compactified surface is a sphere, and before capping its \(h\)-cusps it has one boundary circle per \(h\)-cycle. Each dihedral orbit gives the graph of its \(x,y\) matchings, an alternating path or cycle. Each \(h\)-cusp attaches to that graph along its closed \(p^2\)-return. These pieces present the stabilizer after the four finite-order fillings, by the graph-of-groups subgroup construction or directly by gluing the corresponding Schreier presentations along lifts of the common \(h\)-circle.

Here are the two possibilities when a dihedral orbit is a **cycle**, so \(x\) exchanges the two \(p\)-cycles of length \(k\). In the resulting alternating \(2k\)-gon each \(p\)-cycle goes once around the core, with opposite orientations on the two shores.

* For odd \(k\), there is one \(h\)-cusp on each shore. Its boundary goes **twice** around the core. The \(x\)- and \(y\)-edges each exchange the same two cusps; their reversals differ by \(p\), a cyclic shift by \((k+1)/2\) in \(h\)-coordinates.
* For even \(k=2L\), there are two \(h\)-cusps on each shore. Their boundary maps have degree **one** around the core. Label these cusps \(A_0,A_1\) and \(B_0,B_1\) so \(x\) pairs \(A_i\) with \(B_i\). Then \(y=xp\) pairs \(A_i\) with \(B_{1-i}\). This gives a square on four cusps with alternating \(x\)- and \(y\)-edges. All its cusps have length \(L\).

## A quotient retaining both registrations

Add the relations filling each entire modular cusp. The modular surface caps to a sphere and contributes no group generators. Use paths in it to identify all basepoints. A lift of either commutator is then read using just the two named matchings: for \(v=x,y\) its free conjugacy class is
\[
                     [v,z]\ \sim\ (pvp^{-1})svs=(hv)svs.
\]
The \(s,h\) steps now carry no letters. Crossing a named \(v\)-edge between two cusps writes its oriented letter; reversing the crossing writes its inverse. Unchanged sheets and movements entirely inside a cusp contribute no letter. The starting cusp is updated at every permutation step, including the steps with empty labels.

In the odd dihedral cycle, the two signed families use respectively one \(x\)- and one \(y\)-crossing letter, say \(A,B\) oriented toward the same shore. There is the additional relation \((AB^{-1})^2=1\). In the even cycle they use the two \(x\)- and two \(y\)-edge letters of the square, with its single square boundary relation. To verify the formulas, collapse the modular paths in the groupoid of the cusps. The \(h\)-steps are identities, so crossing any of the translates of a named gate gives the same letter by \(hvh=v\). Each \(p^2=xyxy\) path then gives the same square relation, up to conjugacy and inversion, on its orbit of cusps. In the odd case this path crosses the two parallel gates twice. In the even case it uses the four distinct edges. The orbit of a dihedral path is handled in the same way, already having contractible dihedral graph. There are no additional modular generators after the cusp fillings. Before the additional cusp fillings one must retain the core generator: the formulas here give a quotient of the requested group.

In particular, when **all** dihedral cycles have odd \(k\), this quotient already computes the native first homology over \(\mathbf F_2\). Indeed the boundary loops all map to doubled cores or contractible path circuits even before the added fillings, so the first homology is unchanged by adding them over this field. The square-power relation becomes zero. The mod-two homology of the last two families therefore splits as the direct sum of the two signed systems on their own letters. Even dihedral cycles differ here: their cusps carry the single core class over \(\mathbf F_2\), and even the cusp-filled quotient has a square relation linking the two banks.

One exact finite registration uses a modular map with four monogon cusps, a 17-cycle cusp, and one four-cusp dihedral orbit. On its 21-site block the four finite-order fillings leave mod-two first Betti number four. Adding either commutator alone leaves rank two; with both the original six-word presentation simplifies to \(C_3\). The [checker](verify_dihedral_cycle_modular_returns.py) builds the tree of modular triangles, checks the cusp and dihedral types, verifies all three ranks and simplifies the unreduced presentation. This supplies a finite-group sphere transfer for the example. Counting dihedral-cycle actions satisfying the full normal closures is a separate step.
