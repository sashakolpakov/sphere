# Independent audit of the second-bank separator composition

The proposed theorem is valid for the exact recurrence in
[the paired-block note](paired-block-dipoles-with-one-explicit-handlebody-bank.md).
If P and Q have successful second-bank schedules, each with one rank drop
per handle, then so does

    P star Q = P direct-sum 1 direct-sum Q.

The separator has label i=|P|+1. The child schedules may use unequal
starts and newly born auxiliary slots. Empty children are allowed.

## The actual two-return interface

Write the high and low ordinary strings as Q_u,Q_v and P_u,P_v. The
initial E cycles are

    u=(0,Q_u,b_i,a_i,P_u),
    v=(0,Q_v,a_i,b_i,P_v).

The cut (0,0,a_i) has U=1 and V=t_i^-1, so it kills t_i. Its new letter
z and the old 0,a_i,b_i now all have trivial words. The cycles become

    u: (0,Q_u,b_i,a_i),   (z,P_u),
    v: (0,Q_v,a_i),       (z,b_i,P_v).

The high child is rooted at a_i and the low child at z. Two specific
neutral operations, not arbitrary first-return deletion, justify this
interface.

First, 0 has the SAME predecessor in u and v. Consequently v u^-1 fixes
0. Erasing 0 from both lists removes precisely this singleton face and
does not change the face permutation on other slots. During every
lifted child cut, neither start is 0. The common predecessor stays put
unless it is the common endpoint d, in which case the fresh slot becomes
the common predecessor in both lists. Thus this smoothing remains valid.

Second, after that smoothing, b_i is a genuine bridge in the bipartite
return graph. Its u endpoint is in the high part and its v endpoint in
the low part. Child insertions only split vertices and add edges inside
their own part, so b_i remains the sole edge between the parts. It stays
a bridge even if either part becomes internally disconnected. Removing
it gives the two child return pairs. Reattaching a ribbon bridge merges
one face from each side and never separates two corners of a child face.
Thus every child cofaciality condition still holds in the full state.

Erasing the neutral slots commutes with inclusive-interval splitting
because they are never child endpoints. Their words are trivial, so it
also commutes with the literal update w_z=U and w_d=old(w_d) U^-1. The
two child free groups use disjoint handle generators after t_i is killed.
Hence their rank drops and their successful trivializations persist.

This proves the all-stage lifting, including auxiliary child corners.
It is not an assumption that independent first returns preserve the
anchor test in general.

## Reproducible exact and native verification

[verify_paired_block_separator.py](verify_paired_block_separator.py) builds
the schedules recursively, starting with the four-cut 2413 certificate.
It independently checks:

* literal free-word substitutions and one new generator kill per move;
* BOTH child return permutations and all their edge words after every move;
* the full cofacial implication for every pair of corners in each current
  child face, not only the next selected pair;
* the singleton-0 predecessor identity and an actual graph bridge test;
* independently constructed A,B,D rows, all three native cycle tests at
  every first- and second-bank insertion, and recovery of all original
  rows by separate first return.

Run the exact checks with

    python3 worklogs/verify_paired_block_separator.py

For the independent tetrahedral recognition run

    PYTHONPATH=/tmp/tetra-regina-runtime:worklogs \
      /Users/sasha/.venvs/global/bin/python \
      worklogs/verify_paired_block_separator.py --regina

The two nontrivial children give

    sigma=(2,4,1,3,5,7,9,6,8),

with nine second-bank rank drops. Its actual four-colour table has 112
tetrahedra. Regina verifies a valid closed orientable triangulation,
trivial first homology, simplification to one tetrahedron and S^3.

Two nested bracketings exercise CHILD AUXILIARY corners at genus 11;
both 136-tetrahedron tables also simplify to one and recognize as S^3.
An identity/nontrivial pair, either empty-child orientation, and the
two-empty-child case likewise pass all checks and sphere recognition.
The empty cases have respectively 64,64,16 tetrahedra. These tests
support the displayed parameter proof; they are not a completeness
search or an asymptotic inference from a census.

## A slightly larger exponential family, but no entropy amplification

The operation star is associative: all bracketings of the same ordered
seed list produce the same permutation word. Bracketings may change a
chosen history, but they supply no additional source words. More
generally a finite seed library gives at most exponentially many ordered
lists at each total size, even before accounting for collisions.

There is a modest improvement over repeating fixed four-handle blocks.
Let A denote the indecomposable permutation 2413. Take direct-sum words
in singleton atoms 1 and atoms A, with no two A atoms adjacent. Every
such word is certified: separate successive A atoms by a singleton
separator, and use the successful identity words and empty children
at its ends. The direct-sum indecomposable decomposition recovers all
the atoms uniquely.

If c_g counts these distinct words, including the empty word at g=0,
their generating function is

    sum_g c_g x^g = (1+x^4)/(1-x-x^5).

Indeed a word starts with 1 followed by another word, or with A followed
by either nothing or 1 and another word. Thus c_g has exponential rate
lambda^g, where lambda is the positive root of

    lambda^5=lambda^4+1,      lambda=1.324717957... .

This is a larger exponential constant than the original two-choice
four-block example. Every source still uses exactly g second-bank cuts
and 12g+4 tetrahedra. The composition theorem does not by itself give
superexponential growth: an unbounded source entropy per handle must
come from a growing seed library or a genuinely stronger composition.
These counts concern distinct recoverable source words with their old-slot
marking; an unspecified exponential marking-forgetfulness bound cannot
by itself preserve the displayed numerical growth constant for unmarked
sphere triangulations.
