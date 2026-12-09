# Exact one-track exchanges in the primitive cyclic seed

Use the twenty-tetrahedron seed and integer voltages of [the cyclic-cover certificate](twenty-tetrahedron-unknot-seed-for-primitive-cyclic-spheres.md). Write i_s for black base chamber i at sheet s in Z/d, and let D be colour 1. The other colours are fixed. The new normalized voltage gauge in that certificate changes white sheet names only, so the black coordinates below agree with the earlier seed data.

This gives an all-size sphere family with actual, large initial exchange banks. Its complete one-track permutation sector has an exact noncrossing restriction. The restriction includes uncontracted sphere endpoints; it is not caused by imposing primitivity.

## Three explicit returns and a linear number of buffers

Put F_a=row_a^{-1}D for a=0,2,3. The return lists before switching are

    F0: one long ( ... 0_s,6_{s-1},0_{s-1},6_{s-2}, ... ),
        (1_s,8_s), (2_s,4_s), (3_s,7_{s+1}), (5_s,9_{s-1});

    F2: one long ( ... 1_s,9_{s-1},1_{s-1},9_{s-2}, ... ),
        (0_s,7_s), (2_s,6_{s+1}), (3_s,5_s), (4_s,8_s);

    F3: (0_s,6_s,9_{s-1},3_{s-1},4_{s-1},8_s,5_s),
        (1_s,2_{s-1},7_s).

Every displayed short list is present for each s. Therefore

    p_s=(5_s,9_{s-1})

is a rho2 pair: it shares F0 and F3, while its two F2 circuits are distinct. The p_s have disjoint supports. Each has its own short F0 and F3 circuits, and its own previously untouched short F2 circuit. Thus every p_s remains a direct rho2 switch after any subset of the others. Their product P may be performed in any order and gives a sphere.

After just p_s, the split 013 residue has a seven-black-chamber component

    L_s={1_s,2_{s-1},3_{s-1},4_{s-1},5_s,7_s,8_s}.

Its intersection with the newly merged F2 circuit is {1_s,5_s}. Consequently the disjoint second source 1_s has an opposite bank of size 2d, with 2d-1 partners after excluding the buffer endpoint 9_{s-1}; these include every 1_t with t!=s. These are literal contracted sphere exchanges D p_s (1_s,1_t), at unchanged size. They need not be primitive.

There is a precise reason they leave the simple class: p_s splits the F0 two-cycle into singleton returns at both 5_s and 9_{s-1}. A second transposition avoiding those sources does not remove the parallel colour-0/colour-1 edges. More generally, a disjoint second step cannot restore simplicity if the buffer endpoints were consecutive in either shared return. This observation does not reject the resulting spheres from the lower-counting problem.

## Perform every first cut, then permute the 1-track

After P, the 013 components are exactly the disjoint L_s and the central component with black chambers {0_s,6_s,9_s: all s}. The long F2 circuit is

    (...,1_s,9_{s-1},3_s,5_s,1_{s-1},9_{s-2},3_{s-1},5_{s-1},...).

Let sigma act on the 1_s track only and form D_sigma=D P sigma_1. Define C(s)=s-1. Direct first return to the affected tracks gives

    c(F0_sigma)=4d+1+c(sigma),
    c(F3_sigma)=2d+c(sigma),
    c(F2_sigma)=3d+c(C sigma).                         (1)

The fixed 02 return has 2d cycles. The 012 residue is connected for every sigma: the unaffected long 01 circuit on the 0_s and 6_s visits one black chamber of each fixed 02 component. Its Euler characteristic is therefore

    chi(012)=1-d+c(sigma)+c(C sigma).                  (2)

A manifold endpoint must satisfy

    c(sigma)+c(C sigma)=d+1.                          (3)

This is precisely the absolute-order/noncrossing condition sigma <= C^{-1}. It has Cat(d) solutions, not d!.

Conversely, factor any such sigma into a minimum number of transpositions. Every prefix remains on a geodesic from the identity to C^{-1}. Thus each next transposition joins two previously distinct sigma-orbits and splits one current C sigma circuit. The orbits are precisely the current unions of L_s components in the 013 residue. Switching the corresponding 1-track sources therefore shares F2 alone and joins different 013 components: it is the legal inverse rho2 move. Starting from the sphere after P, this constructs D_sigma as an actual sphere. The central 013 component remains separate, and the endpoint has c(sigma)+1 components in that residue; this is an allowed uncontracted sphere.

Hence (3) is necessary and sufficient for a sphere in this whole sector. Different sigma give different rooted face tables, with an inverse by reading the fourth matching relative to the fixed connected anchor. After forgetting root, shore and colour names the loss is at most linear in d. This is a genuine exponential family on 20d tetrahedra, and an exact explanation of why its tempting d independent large banks do not give factorial multiplicity.

## Arbitrary interleaving and reuse of these same operations

All buffers p_s have disjoint supports from one another and from the 1-track. Therefore every history using these buffers and arbitrary 1-track transpositions ends at D P_S sigma_1 for a subset S, regardless of how often they are interleaved or reused. Put k=|S|. The same calculation gives

    c(F0)=3d+1+k+c(sigma),
    c(F3)=d+k+c(sigma),
    c(F2)=4d-k+c(C sigma).

The untouched long 01 circuit still proves 012 connected, and its Euler characteristic is still (2), independently of S. Hence every sphere endpoint in this entire operation family satisfies (3). There are at most 2^d Cat(d) rooted endpoints. This includes arbitrary resets made from the same operations and allows uncontracted intermediates. Sufficiency for every subset S is not asserted; the exact Cat(d) sphere family above uses S equal to all sheets.

Changes on additional tracks or in another moving colour can leave this normal form, alter (2), and remain positive candidates. The large initial degree alone is insufficient: its banks are split as the one-track choices accumulate.

The [compact verifier](verify_cyclic_seed_one_track.py) checks the symbolic return tables, all first-cut eligibility, the seven-chamber banks, (1) and (2), and legal inverse-switch witnesses for representative noncrossing endpoints. Crossing controls have positive genus in the connected 012 residue. It does not enumerate a sphere census.
