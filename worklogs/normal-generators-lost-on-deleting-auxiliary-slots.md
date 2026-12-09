# Deleting an auxiliary slot costs at most one normal generator

For arbitrary A,B,D on q slots write G(A,B;D) for the positive
presentation whose three relator families are the forward cycle
words of D,A^(-1)D,B^(-1)D. Write R for first return to the same
retained set in each of A,B,D separately. With t deleted slots,

    weight G(R(A),R(B);R(D)) <= weight G(A,B;D) + t,

where weight is the minimum number of normal generators. The
complement assignments may depend on the desired retained pattern.
This differs from restricting the three products separately.

## Single-slot proof

Delete z. If D fixes it, the relator x_z kills that generator.
Deleting it from the other cycle words gives the new presentation,
since in this case the restrictions of c^(-1)D give R(c)^(-1)R(D).
Otherwise put b=D^(-1)(z) and replace the generator x_b by y_b=x_b x_z.
The D-family now consists of its restricted cycle words, with no z.
Denote the surviving generator x_z simply by z.

For c=A or B, if c fixes z then the old c^(-1)D word has b just
before z. The substitution cancels z and leaves the new family.
If c moves z, cut at the positive z letter and the negative letter
in x_b=y_b z^(-1). Reconnecting the cut strands across each other
gives precisely the cycles of R(c)^(-1)R(D): the arrows out of b
and the old predecessor of z switch successors after deleting z.
Equivalently, if p=c^(-1)D, the old arcs b to p(b) and
p^(-1)(z) to z to p(z) become b to p(z) and p^(-1)(z) to p(b)
when p(z) differs from z. If p(z)=z, the singleton z simply
removes the negative letter from the other word.

In cyclic word notation two different old words zu and z^(-1)v
are replaced by uv. One old word zuz^(-1)v is replaced by u and
v. Empty subwords are allowed. If both c-families have the
two-old-word type, name their old words zu,z^(-1)v,zs,z^(-1)r.
Eliminating z identifies the old group with the new one modulo
the single additional relator u^(-1)s. In all other cases the
new group is a quotient of the old: if a two-old-word family is
present, eliminate z using it; impose the separate words from
each splitting family. With neither such family present, kill z
and impose the split words. Unaffected relators pass through.
A quotient has at most the old normal weight, and a single
extra relator can reduce normal weight by at most one. Iterate.

## Sharpness at sphere endpoints

On slots 0 and (a_i,b_i,c_i,d_i), 1<=i<=t, take

    A=(a_1 b_1 ... a_t b_t 0) product_i (c_i d_i),
    B=product_i (a_i d_i c_i),
    D=product_i (a_i d_i)(b_i c_i).

The anchor is connected, and c(A),c(B),c(A^(-1)B) are t+1,2t+1,t+1,
giving a sphere anchor at q=4t+1. The full return group kills 0
and all a_i by singletons, then all d_i by D-pairs, all c_i by
the A^(-1)D cycles (a_i c_i), then all b_i. It is a genuine sphere.

Delete all d_i. Now D kills 0 and a_i and says b_i c_i=1. The
B-family adds only redundant a_i c_i b_i words and the 0 singleton.
The long A-family word visits each consecutive b_i,c_i,a_i block
in decreasing i order and 0. It too is redundant. The resulting
group is free of rank t, so the loss bound is attained.

## First-return patterns with a varying complement

If a sphere-producing matching induces pi on m retained slots,
the reduced group has first Betti number at most t over every
field. Its three cycle counts must sum to at least m+2-t. If
every pi in S_m occurs over this same retained anchor, averaging
makes that sum 3 H_m, where H_m is the harmonic number. Therefore

    q=m+t >= 2m+2-3 H_m.

This is a necessary cost even when the auxiliary assignments vary.
The conclusion concerns the separately restricted positive
presentation, which can have nontrivial free group even for an
original sphere. It does not assert that the reduced face table
is itself a sphere.
