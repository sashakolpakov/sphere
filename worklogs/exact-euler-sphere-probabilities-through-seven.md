# Exact Euler-ensemble probabilities through seven tetrahedra

These values use the completed exhaustive sphere-census checkpoints.
No face-map enumeration or sphere recognition was rerun. The reusable
[script](euler_sphere_probabilities_from_checkpoints.py) enumerates only
the original canonical facet pairings and their at most 3^N local
transition systems. Exact values, per-pairing records, physical face
mates and checkpoint hashes are retained in the
[JSON](exact-euler-sphere-probabilities-n1-7.json); the summary is also
available as [CSV](exact-euler-sphere-probabilities-n1-7.csv).

For a canonical pairing F with quartic graph D, multiply its stored
`rooted_all` by e(D)/6. The sum is the exact numerator of p_N. The
matching mass of F is 4N e(D)/|Aut(F)|. Summing this over pairings with
`sphere_all>0` gives the numerator of q_N. The definitions and orbit
formula are in the [probability note](euler-tour-sphere-probability-and-automorphism-weights.md).

| N | Sphere outcomes | All outcomes Omega_N | Supported matchings | All matchings | N p_N^(1/N) | N q_N^(1/N) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 9 | 1 | 1 | 0.555556 | 1.000000 |
| 2 | 53 | 486 | 3 | 3 | 0.660465 | 2.000000 |
| 3 | 2,064 | 43,740 | 15 | 15 | 1.084089 | 3.000000 |
| 4 | 50,356 | 5,511,240 | 105 | 105 | 1.236689 | 4.000000 |
| 5 | 1,887,698 | 892,820,880 | 945 | 945 | 1.458826 | 5.000000 |
| 6 | 62,005,352 | 176,778,534,240 | 10,310 | 10,395 | 1.593374 | 5.991795 |
| 7 | 2,331,522,472 | 41,366,177,012,160 | 135,093 | 135,135 | 1.730204 | 6.999689 |

Thus q_N=1 through N=5, q_6=2062/2079, and q_7=6433/6435.
There are exactly two unsupported canonical facet pairings at each of
N=6 and N=7. Their original zero-based indices and matching masses are
(75,3),(95,82) at N=6 and (182,14),(288,28) at N=7.

All seven total matching masses equal (2N-1)!! exactly. The N<=3 sphere
numerators and denominators agree with the independent direct Euler
ensemble enumeration. Checkpoint counts also agree with every stored
completed summary, and the Regina version is required to match before
the original pairing order is reused. These are finite-size data; no
asymptotic extrapolation follows from the observed increase.
