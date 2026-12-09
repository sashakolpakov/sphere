# Entropy-priced recursive merging of registered tangle banks

Here a bank is an actual triangulated ball containing proper arcs whose
endpoints lie in a specified rooted cyclic order on the rim of a boundary
disk. Include a standard relative collar of this port disk: each endpoint
has a private constant-size transverse chart containing its whole boundary
star and bounded incident tetrahedral stock, and the entire port collar
has O(m) cells for m endpoints. Arc knotting inside the bank is unrestricted.
All costs below include these actual charts.

## Binary merge with the interleaving paid

Two such banks with endpoint counts m_1,m_2 and costs b_1,b_2 can be merged
with ANY order-preserving interleaving of their endpoint lists. The output
is a ball tangle of cost

    b_1+b_2+C(m_1+m_2),

with another standard port collar of O(m_1+m_2) cells.

Choose the common rim with the prescribed interleaved endpoints. On each
input port disk, attach a fresh disk-product collar. Its upper disk uses
the new common rim and a fan chart. The old and new disk charts are the
two faces of a ball; triangulate this transition by coning its explicitly
matched boundary. Its cost is linear in their two chart sizes, not an
overlay. Carry old arc endpoints through their private transverse charts
and the order-preserving rim strip. The other bank's new rim sites carry
no arc in this collar. The standard endpoint charts permit the resulting
arcs to be pushed off the side boundary with constant local work.

Now glue the two balls along those upper port disks. Two balls glued along
a disk form a ball. Since endpoints are on the rim rather than in the
disk interior, they remain on the new boundary. The two arc collections
stay disjoint, and have exactly the prescribed interleaving. Refresh each
endpoint in its bounded local boundary patch: attach a small ball over
that patch, extend the arc through it, and put the new endpoint in a
constant-size interior part of the new boundary chart. This leaves the
old endpoint inside the enlarged ball and gives the new endpoint a fixed
bounded star. The other bank has only a bounded fake rim-site chart at
that position. Thus this refresh costs O(1) per endpoint and prevents
endpoint valence from accumulating through the recursion. A fresh
standard collar around the rim costs another O(m_1+m_2).

The assertion depends on the charged standard port collars. It does not
subdivide an arbitrary high-degree old edge star for free, and it does
not match endpoints by an unrecorded permutation.

## Many banks: the weighted recurrence

Let k nonempty banks have endpoint counts m_i, total M and costs b_i.
For any prescribed common interleaving, use a binary prefix-code tree
with leaf depths

    depth(i) <= ceil(log_2(M/m_i))+1.

At each internal node, apply the binary merge to the restriction of the
desired order to its descendant banks. Each endpoint pays once per
ancestor. The final cost is therefore

    sum_i b_i + C M(1+H(p)),     p_i=m_i/M,

where H(p)=sum_i p_i log_2(1/p_i). The construction retains the actual
endpoint pairing of every bank. No permutation of copies of a shared
bank is included for free.

This gives a useful shrinking recurrence for highly unequal sizes. It
does not, by itself, give superlinear entropy per unit cost. The number
of order-preserving interleavings is

    M! / product_i(m_i!) <= 2^{M H(p)}.

Hence the merge term pays for all of its new order information. A
recursive family whose leaves have at most exponential entropy in their
paid size, and whose internal choices consist only of these interleavings,
also has at most exponential entropy in this construction's cost. Tree
shapes and positive size compositions contribute at most an additional
exponential factor in the total charged node/endpoint stock.

This statement is about this explicit recursive construction. It is not
a lower bound on every geometric way to realize the same tangle. A
genuine improvement would need to share registration across multiple
interfaces so that the actual geometric cost falls below this entropy
term, while retaining an intrinsic inverse.

## Sparse extra joins have the same limitation in the existing core method

Suppose a chord diagram with M endpoints becomes noncrossing after
deleting k chords. Its ribbon genus is at most k. The
[maximal-genus-core transfer](relative-tangle-cost-of-a-maximal-genus-core.md)
reduces its registered tangle cost to O(M) plus that of a core with at most
2k chords. Merging the one-chord banks of that core gives

    O(M+k log(k+1)).

The source count is at most exp(O(M+k log(k+1))) as well: record the planar
remainder, the positions of the 2k exceptional endpoints, and their
arbitrary matching. The first two records cost O(M) bits and the last
costs O(k log(k+1)). Thus sparse arbitrary joins alone do not produce a
superexponential gain through this core reduction.

The separate [class-two word decoder](cyclic-order-from-class-two-tangle-words.md)
addresses a different possible saving: it removes full interior spanning
disks from an inverse. It does not alter the interleaving cost above.
