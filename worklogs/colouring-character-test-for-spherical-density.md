# A character estimate for the fraction of spherical block permutations

Take any fourth-matching coset with subgroup J moving d>0 slots and
fixed anchor. Let delta be its spherical fraction. For any integer
k>=2, writing c for permutation cycle count, one has

    delta k^((d+2)/3) <= E_(h in J) k^c(h).

Indeed at each spherical endpoint the three restricted returns
sigma_i h have at least d+2 cycles in total. AM-GM bounds the
left-hand power of k by the average of k^c(sigma_i h). This
quantity is a permutation character, realized on the set of all
k-colourings of the d slots. Averaging its representation over J
gives the orthogonal projection onto the J-invariants. Multiplying
by the unitary matrix for sigma_i before taking its trace bounds
the absolute value by the rank of the projection, which is
precisely E k^c(h). No independence of the three returns is needed.
[Rank premise](small-cycle-cosets-of-spherical-fourth-matchings.md)

If J maps onto the symmetric or alternating group on m blocks
of t slots, d=mt, every cycle of the base action lifts to at most
t cycles. The uniform image is uniform in this base group. The
cycle-count generating polynomial of S_m is the rising factorial,
by insertion of the last letter. This gives

    delta <= 2 binom(k^t+m-1,m) k^(-(mt+2)/3).

When m>=2^t take k=floor(m^(1/t)). Then k^t<=m and
k>=m^(1/t)/2, so log delta <= -(m/3)log m + O(mt).
If internal maps can be chosen arbitrarily after seeing the base
permutation, use the full wreath product. Each base permutation
has exactly (t!)^m lifts. The fraction of bases with at least one
spherical lift is at most

    exp(-(m/3)log m + m log(t!) + O(mt)).

This is a factorial saving for bounded block width, also when
t log(t+1)=o(log m). Distinct independent full block quotients
covering the moving slots give a product of the base moment
bounds for a common k, even when the three fixed returns mix
supports. The bound controls the joint moment and does not
assume independent sphere events. The adaptive exposure argument
covers wider blocks. [Density amplification](density-amplification-for-spherical-fourth-matching-cosets.md)

The restriction to integer k matters for the character comparison:
at real noninteger x>1, degree n=floor(x)+2 gives a negative sign
coefficient x(x-1)...(x-n+1)/n! of x^c on S_n. Thus the average
on the odd coset exceeds the average on A_n at that x.
