# Fusing the orbits of paired letters

In the [paired-letter criterion](one-connected-permutation-on-paired-letters-in-the-mother.md),
the transitivity test on the two return permutations can be dropped at
a factor of five in size, with injective recovery and no additional
marks. This simplifies the lower-bound search to a single connected
permutation, its circuit count and its group.

Use rightmost-first products. Let \(U\) act on \(m\) pairs \(A_i,B_i\),
let \(J\) exchange the letters of each pair, and suppose every \(U\)-cycle
contains both types of letter. Write \(\alpha,\beta\) for the first returns
of \(U\) on the \(A\)'s and the \(B\)'s respectively, both on packet
indices. Let \(a\) be the first return of \(JU\) on the \(A\)'s. Set
\[
 n=\alpha\beta,\quad q=a^{-1}n,\quad k=c(JU)-c(a),\quad v=c(U).
\]
Thus \(k\) counts the cycles of \(JU\) consisting entirely of \(B\)'s.
The group is
\[
 G(U)=\langle x_i,y_i\mid
 x_i=z(UA_i),\quad y_i x_i=z(UB_i)\rangle,\qquad
 z(A_i)=x_i,\quad z(B_i)=y_i .
\]
Let \(E_m\) count such \(U\)'s up to simultaneous index renaming with
\[
 o(U,J)=1,\qquad c(q)+k=m-v+2,\qquad G(U)=1.
\]
Here \(o\) counts joint orbits. The count \(D_m\) also requires
\(o(a,q)=1\). We prove
\[
                 D_m\le E_m\le D_{5m}\le 960m\,S_{120m}.           \tag{1}
\]
The final inequality uses the paired-letter criterion at size \(5m\).

## Inserting an A just before a B

Choose any \(B_i\). Insert \(A_j\) immediately before it in its current
cycle, and add the disjoint cycle
\[
                           (A_k\,B_j\,B_k)
\]
with \(j,k\) fresh indices. In this paragraph the subscript \(k\)
is a new index, distinct from the count \(k\) above. The four new
equations are
\[
 x_j=y_i,\qquad x_k=y_j,\qquad y_j x_j=y_k,\qquad y_k x_k=x_k.
\]
They determine \(y_k=1,\ x_j=y_i,\ y_j=x_k=y_i^{-1}\). The old
arrow into \(B_i\) now sees \(x_j=y_i\). Thus the substitution is
reversible in the presented group.

Let \(l\) index the first \(A\) reached after \(B_i\) around its old
cycle. Extend the old permutations by fixing fresh indices in formulas
for the new ones. Then
\[
                a'=(i\,k\,j)a,\qquad n'=(l\,j\,k)n.                \tag{2}
\]
Indeed the old \(JU\)-arrow reaching \(A_i\) now goes through
\(B_j,A_k,A_j\) before reaching \(A_i\), while \(B_k\) becomes a new
fixed point of \(JU\). Thus the return inserts \(k,j\) in that order
just before \(i\). In \(\alpha'\) the index \(j\) enters just before
\(l\), and \(k\) is fixed. In \(\beta'\) the new pair is the
transposition \((j\,k)\). Their product inserts \(j,k\) before \(l\).

The middle factor in
\[
                q'=a^{-1}(i\,j\,k)(l\,j\,k)n
\]
is \((i\,j)(k\,l)\) when \(i\ne l\), and a three-cycle when \(i=l\).
In either case the two new singleton cycles of the extended \(q\)
are joined to old cycles at a cost of two in cycle count. For example
one can conjugate the middle factor by \(a\) to move it to the left
of \(q\). Hence \(c(q')=c(q)\). The hidden cycle count increases by
one, the number of \(U\)-cycles by one and the number of indices by
two. This preserves the circuit test.

The new joint orbits of \(a',n'\) are obtained by merging the old
orbits containing \(i,l\), if different, and including both fresh
indices in the resulting orbit. This follows directly by deleting the
inserted letters in (2). Joint orbits of \(a,q\) are the same as those
of \(a,n\).

## Inserting a B just after an A

Choose any \(A_i\). Insert \(B_j\) immediately after it, and add
the private cycle with fresh \(j,k\) in the order
\[
                           (A_j\,B_k\,A_k).
\]
If \(s\) was the former successor of \(A_i\), the new equations read
\[
 x_j=y_k,\qquad y_k x_k=x_k,\qquad x_k=x_j,\qquad y_j x_j=z(s).
\]
These give \(y_k=x_j=x_k=1,\ y_j=z(s)\), so the old row at \(A_i\)
again has its original meaning.

Let \(w\) index the last \(B\) preceding \(A_i\) around its old cycle.
This time the formulas are
\[
               a'=a(i\,j\,k),\qquad n'=n(w\,k\,j).                 \tag{3}
\]
The old arrow out of \(A_i\) for \(JU\) now visits \(A_j,A_k,B_j\)
before reaching its old target. Again \(B_k\) becomes a new fixed
point. The \(A\)-order adds the transposition \((j\,k)\) and the
\(B\)-order inserts \(j\) after \(w\), fixing \(k\). This gives (3).

Now \(q'=(i\,k\,j)q(w\,k\,j)\). Move the right three-cycle across
\(q\), replacing \(w\) by \(q(w)\). As above the product of the
three-cycles joins both fresh singletons to old cycles, including
when \(i=q(w)\). The count \(c(q)\) is unchanged and the other counts
change as in (2). The joint orbits merge those containing \(i,w\)
and acquire the two new indices. In both operations all new cycles
are mixed, and the new pair connections attach the private cycle to
the old one, preserving connectedness.

## The combined substitution

Apply the first operation once at each **original** \(B_i\), following
it immediately by the second operation at the \(A_j\) just inserted.
With fresh names \(j,k,l,s\) for this block, the effect is
\[
 B_i\longmapsto A_j\, B_l\, B_i,\qquad
 \text{additional cycles }(A_k\,B_j\,B_k),\ (A_l\,B_s\,A_s).         \tag{4}
\]
There are \(5m\) indices at the end, \(v+2m\) cycles of the new
permutation and \(2m\) additional hidden cycles. The group and \(c(q)\)
are unchanged.

To check the global orbit condition, at every step the old joint
orbit equivalence is preserved or enlarged. In (4) the preceding
\(B\) before the inserted \(A_j\) is the original \(B_{\beta^{-1}i}\).
No earlier operation inserted a letter immediately before this
as-yet unprocessed \(B_i\). The first operation attaches \(j\) to
\(i\), and the second therefore connects \(i\) to \(\beta^{-1}i\).
Thus the final equivalence on the original indices contains the
cycles of \(\beta\), as well as the old cycles of \(n\). It contains
those of \(\alpha=n\beta^{-1}\) too.

In each original cycle take a \(B_i\) followed immediately by an
\(A_l\). The latter is still the next \(A\) when \(B_i\) is processed.
The first operation therefore joins the two letter orders of that
original cycle. All indices seen in each original cycle are now
equivalent. These generate exactly the joint orbit equivalence of
\(U,J\) on the indices. Every fresh index has been attached to an
old one. In particular the final number of joint return orbits
equals the original \(o(U,J)\), even if the initial action had
several components.

Recovery uses only the cyclic words. Every expanded original cycle
has length at least four because it contained both types. The private
cycles all have length three. Discard those cycles and in each remaining
word observe that every maximal run of \(B\)'s has length two. Delete
the \(A\) immediately before each such run and its first \(B\).
The remaining letters are precisely the original pairs in their
original orders. This rule commutes with index renaming, proving
injectivity and (1).

[Verifier for the equations, both insertion orders, orbit counts and readback](verify_paired_letter_fusions.py)
