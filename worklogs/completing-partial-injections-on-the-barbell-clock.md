# Completing a partial injection on the barbell clock

Take the numerical successor \(t\) on \(n\) sites, a subset \(C\), and an injection \(u:C\to[n]\). In slot \(j\), first put the token \(i\) if \(u(i)=j\), then put token \(j\) if \(j\notin C\). Reading the slots in \(t\)-order gives a circular list \(W\) of all labels, with zero, one or two tokens per slot.

On these tokens draw the partial permutation
\[
                       u(i)\longrightarrow t(i),\qquad i\in C.
\]
Close each directed path back to its own start, including isolated tokens as singleton cycles, and retain every closed cycle. Call the resulting permutation \(P_0\). Two tests suffice.

1. \(P_0\) is reverse noncrossing on \(W\).
2. The group
   \[
   \langle h_i\ (i\in C)\mid a_{u(i)}h_i=a_{t(i)}\ (i\in C)\rangle,
   \qquad a_j=h_j\ (j\in C),\quad a_j=1\ (j\notin C)
   \]
   is trivial.

**Exact completion.** Functions compose rightmost first. Extend \(u\) to \(f=P_0^{-1}t\), put \(y=f^{-1}t,\ x=yf\). The permutation \(x=f^{-1}tf\) is a full clock. Insert one \(Y\)-fixed sheet before \(y(j)\) for each \(j\notin C\), and use \(Y=y\) elsewhere. The fixed-sheet calculation applies when some old sites are themselves fixed by \(y\), since the proof eliminates the inserted sites independently of any others. It gives exactly the group above. Relabel the old clock slots and the old page tokens by \(f\). In the resulting \(t\)-order a token \(i\in C\) is emitted first at \(f(i)\), and every other token \(i\) is emitted second at \(i\). The permutation on these tokens is \(fyf^{-1}=t f^{-1}=P_0\). [Fixed-sheet reduction](removing-fixed-sheets-from-a-full-cycle-barbell.md)

More generally a completion \(f\) of \(u\) gives a planar page exactly when \(P=t f^{-1}\) is a reverse noncrossing completion of the displayed arrows. In any such \(P\), each path occupies a consecutive segment of one \(P\)-cycle in its cyclic traversal. Cutting each cycle into these segments and closing the resulting paths preserves reverse noncrossing. Segments in a single block occupy consecutive runs of its polygon, and different original block polygons have disjoint interiors and vertex sets. Thus a planar completion exists exactly when the canonical one passes. The height test is independent of the completion.

Write \(A_n\) for the number of numbered inputs \((C,u)\) passing both tests. Each gives a sphere at \(12d\) tetrahedra with \(n\le d=2n-|C|\le2n\). To invert it up to exponential cost, record which of the \(d\) sites were old, even when \(y\) fixed some of them. The expanded action and these bits recover \(x,y,C\) up to relabelling, then \(t=f y,\ f=y^{-1}x\) and \(u=f|_C\). The numerical origin for \(t\) has at most \(n\) choices. With the 576 unmarked inverse this gives
\[
                A_n \le 576n\,2^{2n}\sum_{d=n}^{2n} S_{12d}.
\]
Conversely every full-cycle barbell sphere action with \(Y\ne1\) supplies such an input after deleting its fixed sheets. There are at most \(\operatorname{Cat}_n\) alternative planar completions on the same \(W\), and restoring positive gap lengths costs at most exponentially in \(d\). Hence superexponential growth of this full-cycle sphere family is equivalent to unbounded \((\log A_n)/n\).

The [completion checker](verify_canonical_partial_clock.py) compares the path closure to all extensions for every partial injection on up to six sites (15,125 inputs).
