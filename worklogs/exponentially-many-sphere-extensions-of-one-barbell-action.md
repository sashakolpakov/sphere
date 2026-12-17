# Exponentially many imprimitive extensions of the same restricted action

In the [six-edge barbell](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md) fix \(F=\langle x,y\rangle\) and \(L=\langle x,z\rangle\), where \(z=(yx^{-1})y(yx^{-1})^{-1}\). For every \(b\ge1\) one fixed transitive action of \(L\) on \(18b\) sheets has at least \(2^b/b\) inequivalent imprimitive extensions to \(F\) that give spheres. Both permutations of the restricted planar action are prescribed. The resulting inventory from this fibre is at least \(2^b/(576b)\) unmarked spheres on \(216b\) tetrahedra.

Use right actions and \(X(i)=i+1\pmod{18b}\). The two image lists allowed for \(Y\) on an interval of nine consecutive sites, relative to its initial site, are
\[
             (0,7,4,6,5,3,2,1,8),\qquad
             (0,7,5,4,6,3,2,1,8).
\]
Choose independently on the first \(b\) intervals, then repeat the binary word on the next \(b\). Both \(X\) and \(Y\) preserve the blocks \(\{i,i+9b\}\), and \(X\) is transitive. With \(T(i)=Y(i)-1\) and ordinary function composition, the permutation of \(z\) is \(Z=T^{-1}\circ Y\circ T\). On every interval its relative image list is \((0,5,1,2,3,4,8,7,6)\) for either choice. For the initial site \(T\) goes to the preceding interval's last site, which is fixed by \(Y\). Elsewhere the calculation stays in the interval. The cycles of \(Z\) are reverse noncrossing for \(X\), so the lifted source is a connected plane map.

After gauging the \(x\)-circle the [stabilizer presentation](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md) has heights \(h_i\) and rows \(h_{Z(i)}=h_i h_{T(i)}\). Each \(Y\)-fixed site \(j\) has height one: take \(i=T^{-1}j\), so \(Z(i)=i\). The first and last heights of each interval therefore vanish and the remaining equations separate by intervals.

Let \(a,b',c,d,e,f,g\) be the heights at relative sites 1 through 7. Both lists give
\[
                  af=e,\qquad fa=1,\qquad g=f,\qquad eb'=d .
\]
Thus \(e=1,\ d=b'\). For the first list the other nonempty equations are \(b'c=a,\ ce=b',\ d^2=c\). For the second they are \(b'd=a,\ c^2=b',\ de=c\). In each case \(c=b'\) and \((b')^2=b'\), hence \(b'=1\), followed by all the other heights. This proves normal generation for every binary word.

A relabelling between two extensions commutes with \(X\) and hence is a rotation. To preserve \(Z\) it must preserve the runs of five consecutive positions on its 5-cycles, so it rotates by a multiple of nine. This only shifts the binary word cyclically, giving at least \(2^b/b\) conjugacy classes. The [constant-fibre inverse](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md) loses at most \(12\cdot48\) on passing to unmarked spheres. The connected rotation-cover projection to the fixed source is determined by one dart image, and the four-colour table has at most 48 readings.

The [checker](verify_fixed_barbell_action.py) recovers the same \(Z\) from each extended action, verifies the imprimitive blocks and actual rotations, and performs group eliminations on every binary word through length four. The two alternatives came from a search for collisions at fixed \(X,Z\). They supply one independent bit per interval. An unbounded exponential rate requires growing choice per unit cost.
