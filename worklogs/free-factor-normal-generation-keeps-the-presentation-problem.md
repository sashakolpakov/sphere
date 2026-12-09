# Free factors do not by themselves give a cheap sphere certificate

The planar three-colour cores in the fixed-group model give useful embedded free-factor systems. The following elementary construction shows why their free-factor property, even together with trivial conjugate intersections, cannot alone settle the normal-generation or counting problem.

Let Y=(y_1,...,y_r) and let r_1(Y),...,r_m(Y) be arbitrary nontrivial pairwise distinct words as ELEMENTS of the free group F(Y). In

```
F = F(x_1,...,x_m,y_1,...,y_r)
```

take

```
A = <x_1,...,x_m>,
B = <b_1,...,b_m>,  b_i = x_i r_i(Y).
```

Both A and B are rank-m free factors. Indeed the map fixing Y and sending x_i to x_i r_i(Y) is an automorphism, with inverse x_i -> x_i r_i(Y)^(-1). In particular every displayed b_i is primitive. But

```
F / normal_F(A union B) = <y_1,...,y_r | r_1,...,r_m>.
```

After killing A, the remaining relations are exactly the prescribed words. There is no simplification of their normal-generation problem hidden in the fact that B was a free factor before that quotient. Allowing repeated or trivial r_i gives the same quotient identity, though the disjointness statement below then need not hold.

## Even conjugate disjointness does not remove this issue

Under the nontriviality and distinctness assumptions,

```
A intersect g B g^(-1) = {1}  for every g in F.
```

To prove this, take a nonempty cyclically reduced word in the free B basis. Substitute b_i=x_i r_i and b_i^(-1)=r_i^(-1)x_i^(-1), and use the free-product normal form F=A*F(Y). At a positive-negative junction the intervening Y block is r_i r_j^(-1). It is nontrivial because cancellation of adjacent inverse B letters is excluded and distinct r_i are unequal. At a negative-positive junction the intervening A block is x_i^(-1)x_j, also nontrivial for the same reduced-word reason. Junctions of equal sign retain the alternating nontrivial A and Y blocks. These arguments apply across the cyclic junction as well. Hence the substituted word has cyclically reduced free-product length at least two, using both factors. It cannot be conjugate into A. Every nontrivial element of B is conjugate within B to such a word, proving the claim.

Each free factor can also be supplied abstractly with the usual peripheral system of a planar surface: its m basis elements and the inverse of their product. This adds a redundant normal relation and does not change the example. Thus abstract planar boundary lists, separate primitivity, and disjoint free-factor embeddings still do not price a joint normal-generation proof.

This construction does not assert that arbitrary choices of r_i admit the four simultaneous native planar Schreier residues or a sphere triangulation of linear size. Those incidence and geometric constraints are exactly what must be used in an upper certificate or a lower realization. In particular it is invalid to transfer a word's primitivity through a quotient by another free factor without checking its actual image.

The upper agent independently checked the quotient identity and the cyclic free-product argument for intersections with every conjugate, including a two-letter positive-negative cyclic word.
