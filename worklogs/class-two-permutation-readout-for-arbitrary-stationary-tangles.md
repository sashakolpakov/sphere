# The class-two decoder does not require a trivial stationary tangle

Let L consist of g disjoint properly embedded arcs in an actual ball B.
Allow arbitrary knotting and linking of these arcs. Give their components
oriented meridian names through actual ordered endpoint charts. In
particular each arc may join one top port to one bottom port, with any
endpoint matching. Let X be the complement of open tube neighbourhoods
of the arcs and put G=pi_1(X).

There is a CANONICAL isomorphism

    gamma_2(G)/gamma_3(G) = exterior_square(H_1(X;Z))
                        = exterior_square(Z^g),        (1)

carrying a meridian commutator to the wedge of its two homology classes.
Consequently the factorial cyclic-order decoder from
[the reference-and-variable loop construction](cyclic-order-from-class-two-tangle-words.md)
still applies. Neither marked interior bridge disks nor existence of an
unmarked bridge-disk system is needed.

## A direct homology proof of (1)

Take disjoint closed tube neighbourhoods N_i of the proper arcs, meeting
the ball boundary in their two end disks. Each N_i is a ball and its
intersection with X is its lateral annulus. Thus

    B = X union (disjoint union N_i),
    X intersect (union N_i) = disjoint union of g annuli.

The Mayer--Vietoris sequence, since B and the N_i are contractible, gives

    H_2(X;Z)=0,          H_1(X;Z)=Z^g,

with the annular meridians as basis. The Hopf exact sequence gives a
surjection H_2(X;Z) -> H_2(G;Z), so H_2(G;Z)=0 as well.

Now apply the five-term group-homology sequence to

    1 -> gamma_2(G) -> G -> A=H_1(G;Z) -> 1.

Its relevant portion is

    H_2(G) -> H_2(A) -> gamma_2(G)/gamma_3(G)
           -> H_1(G) -> H_1(A) -> 0.

The first term is zero and the penultimate map is an isomorphism.
Therefore the middle map is an isomorphism. Since A is free abelian,
H_2(A)=exterior_square(A), proving (1), with the usual commutator sign
convention. The construction is natural under homeomorphisms and group
homomorphisms. An automorphism fixing the oriented meridian homology
classes acts identically on (1).

## The loop invariant and its geometric consequence

Retain a reference loop gamma_0 and ordered variable loops gamma_i in X,
all with abelianization a=q(e_1+...+e_g), q!=0. Proper mobile arcs can be
closed using the [actual linear boundary strip](factorial-tangle-orders-with-boundary-closures-and-no-bridge-disks.md#1-one-fixed-linear-boundary-chart).
For each i, gamma_i gamma_0^{-1} belongs to gamma_2(G); (1) supplies its
antisymmetric coordinates K_jk without choosing interior meridian disks.

Independent conjugation of the two loops changes these coordinates by
u wedge a. Hence the triple sums

    K_jk + K_kl + K_lj

are independent of their basing choices. Prescribing the values 0 and
-q^2 from a permutation word records its cyclic order, giving (g-1)!
choices per variable. The same argument works in this possibly nonfree
G because it uses only (1), equal abelianizations and the natural action
on meridians.

Thus the relaxed sphere target may allow arbitrary stationary tangles
as well as arbitrary mobile knotting and higher-commutator errors. An
actual ball carrying the required triple invariants doubles to S^3 at
linear cost while preserving the marked half. There is no need to prove
that its stationary complement is a handlebody or that its full group
is free. The degree-three branched-cover sphere certificate remains a
separate assertion for the specifically constructed cubed braids.

The invariant is not unchanged under an arbitrary geometric reconnecting
of the stationary arcs. Such a reconnection can change the actual classes
of the mobile loops, rather than merely change a common meridian basis.
Any proposed cheap replacement must still preserve or establish the
specified triple values. In particular distinct visits must not silently
receive independently chosen conjugating words.

## Independent literature and audit

For genuine string links, the punctured-end inclusions induce isomorphisms
on ALL finite lower-central quotients, by Stallings' theorem. The end
meridians give H_1 isomorphisms and both spaces have H_2=0. This standard
statement and its meridian/longitude interpretation are recorded in
Conant--Schneiderman--Teichner,
[Higher-order intersections in low-dimensional topology, String Links and the Artin Representation](https://people.mpim-bonn.mpg.de/teichner/ewExternalFiles/PNAS-Preview.pdf#page=5),
and in
[de Campos, String links with the same closure and group diagrams](https://projecteuclid.org/journals/bulletin-of-the-belgian-mathematical-society-simon-stevin/volume-24/issue-2/String-links-with-the-same-closure-and-group-diagrams/10.36045/bbms/1503453703.pdf).
Only the elementary class-two consequence (1) is needed here.

The words agent independently derived the same Mayer--Vietoris,
Hopf/five-term and naturality proof, including the absence of a bottom
matching or triviality requirement.
