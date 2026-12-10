# Balanced stable permutations and noncommutative suffix tables

There is an algebraic subentropy bound for a specific growing permutation
class after a precisely stated generator quotient. It applies to arbitrary
noncommuting group elements, rather than numerical range counts. It does
not yet give a cheap geometric realization of the quotient or its table
accesses.

## The permutation source and the exact quotient words

Suppose k divides n. Choose a word w of length n on the ordered alphabet
{1,...,k}, with n/k occurrences of each letter. Turn it into a permutation
p by giving letter c the consecutive value block

    {(c-1)n/k+1,...,cn/k}

and assigning these values to its occurrences in chronological order.
The word and the permutation determine each other. There are

    n! / ((n/k)!)^k

choices, with logarithm n log k - O(k log(n+1)).

For the star-target words, use the definitions

    U_r = product of a_i with p_i > r, in increasing i;
    R_j = product of a_i with i > j and p_i > p_j, in increasing i;
    R_(n+1) = 1;
    V_(p_j) = U_(p_j-1) R_j^-1 R_(j+1).

Apply the explicit quotient a_i -> x_(w_i), where x_1,...,x_k are free
generators. Write P(j,c) for the prefix before position j filtered to
letters at least c, and S(j,c) for the suffix starting at j with the
same filter. Empty words and the threshold k+1 are allowed.

For c=w_j, the resulting identities are

    R_j       = S(j+1,c);
    U_(p_j-1) = P(j,c+1) S(j,c);
    U_(p_j)   = P(j,c+1) S(j+1,c).

Indeed future occurrences of c have greater assigned values, while past
occurrences have smaller assigned values. Every occurrence of a larger
letter is retained, and every occurrence of a smaller letter is omitted.
The two factors in each U expression are consecutive chronological parts,
so these identities use no commutation.

In particular U_0 is the positive free word w. The quotient therefore
retains the entire combinatorial source in this output. An added least
sentinel would alternatively make the same word an R output. Forgetting
the names of the k generators loses at most k!, and forgetting a cyclic
origin and orientation loses at most 2n; neither affects the displayed
leading entropy in the regime below.

## A shared straight-line circuit

Fix a block length L. Precompute, for every alphabet word of length at
most L, all its threshold-filtered prefixes and suffixes. Each individual
word needs O(kL) group multiplications by direct scans. Thus a common
table uses

    O(k^(L+1) L)

multiplications. All entries are actual products of the formal generators;
this is not a table of numerical counts or a packed-word operation.

Partition the given source word into consecutive blocks of length L,
except possibly the last. For each threshold c, scan the filtered whole
block products forward and backward. This builds all block-boundary
prefixes and suffixes with O(k ceil(n/L)) multiplications. Any requested
P(j,c) or S(j,c) is then one table entry concatenated with one such
whole-block prefix or suffix. The source determines which entries are
used; circuit wire choices are not charged as arithmetic operations.

Only O(n) of these queries are needed for all the displayed U, R and V
outputs. Their inverses and final concatenations add O(n) operations.
Consequently the simultaneous noncommutative circuit bound is

    O(n + k ceil(n/L) + k^(L+1) L).

For k>=2 and k log k=O(log n), take

    L = floor(log n / (2 log k)).

For sufficiently large n the table term is o(n), the block scans are
O(n), and the total circuit has O(n) operations. For example
k=floor(sqrt(log n)), adjusted to a divisor by choosing n along a
subsequence, gives logarithmic source count of order n log log n and
linear formal arithmetic cost. Taking n divisible by k is harmless: one
may choose k first and then sufficiently large multiples n.

## What remains geometric

The original generators a_i are distinct. The map a_i -> x_(w_i) is an
explicit quotient, not a free change of basis. No legal low-cost
identification of the corresponding physical handles or disks is proved
here. Even after that quotient, choosing a precomputed table output is an
arbitrary circuit wire, and its material port registration is not free.

A successful geometric use must realize these two operations while
retaining the word U_0 in an actual complement or other recoverable
record, and must certify the resulting ambient sphere. The bound above
alone gives none of these three assertions. It is compatible with the
existing [shared dictionary selector cost](shared-prefix-dictionaries-for-nonidentical-permutation-rows.md)
and with the distinction between formal group operations and
[numerical dominance counting](integral-skew-corrections-and-permutation-prefixes.md).

The substantive algebraic point is that, for this balanced stable source,
all required quotient meridian words share one linear-size noncommutative
circuit while the source has unbounded entropy per letter. The unresolved
cost is now the explicit quotient and shared access geometry.
