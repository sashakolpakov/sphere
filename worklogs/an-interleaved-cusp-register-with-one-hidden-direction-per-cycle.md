# An interleaved cusp register with one hidden direction per cycle

Let π act on m copies of the [twelve-index cusp clock](a-private-primitive-on-the-twelve-index-cusp-clock.md), and let k be its number of cycles. One can interleave the C0 segment of module i and the P0 segment of module π(i) so that the native group is free of rank **7m − k**. The two positive vertex links have genera 4m − k and 3m − k. Thus the difference between free rank and total boundary genus is k. The private cyclic traces still use 24 four-visit packets per module.

## A two-colour planar interleaving

Use the two 18-event segment lists of the parent construction. Consume prefixes of the two streams in the following order. A number specifies the count of new events from that stream.

    P1  C4  P3  C3  P1  C8  P1  C3  P12

Place the joined segment in the C0 roster. The other six rosters stay in their original orders. One can equivalently specify the second original P0 order by reading its slots in the merged roster. A finite set of role marks distinguishes all these slots.

Check planarity separately in each colour before using the signed words. In the C segment, the pairs of red public positions are (0,17), (1,16), (2,14), (3,12), (4,10), (5,9). The blue pairs are (6,15), (7,13), (8,11). In the P segment, the red pairs are (7,16), (9,15), (11,14), and the blue pairs are (0,12), (4,5), (13,17), (1,10), (2,8), (3,6). The displayed interleaving preserves noncrossing in each of the two lists of pairs by itself. Every consecutive double visit in Ub,Ua and Zb,Za is intact. The private switches from the four-visit catalogue therefore still give the inverse-letter identifications at every index.

## Residual presentation

Use the signed letters of the parent chart, with subscripts 1 through 12 within each module. Its five private rows in each module are

     -1   2  -4   5
      1  -5   6 -11  10  -4   5  -8   9  -3
     -2   3 -12  11  -6   4
      4 -10  11  -7   8  -5
     -5   6 -11  12  -9   8

There are two additional rows per π-cycle. In forward cycle order, concatenate the blocks (−6,5,−8,7,−11,12,−3) in their respective modules. In reverse cycle order concatenate (3,−12,11). These are all the nonempty reduced rows up to cyclic rotation and inversion.

One direct way to verify the return inventory is to replace each packet by its prescribed four exits. In local slot order the tables are (2,3,1,0) and (3,2,0,1). Each dead gate exchanges its two positions. After following the exit, take the public successor. The exterior gate circuit is disjoint from the signed transitions. All transitions out of an intertwined block either stay in the same module or change it by π or its inverse. Tracing one block with its module initially undetermined gives the five identity returns above and the two directed returns with changes π and its inverse. A directed return first closes after the length of the starting module's π-cycle. The checker also compares the words to the paths of the actual sheet transpositions. [Switch-level verifier](verify_interleaved_twelve_index_cusp_cycles.py)

Eliminate the private letters 1, 2, 10, 9 and 5. In that order their replacements are

    1  =   2  -4   5
    2  =   3  -9   8  -5   4 -10  11  -6   4
    10 =  12  -9   8  -5   4
    9  =   7 -11  12
    5  =   6  -7   8

The forward cycle block reduces to (−11,12,−3), and the reverse block is its inverse. The concatenation is primitive because letter 3 from its first module occurs exactly once. Its elimination uses a different pivot for every cycle. This leaves 7m − k generators and no relations.

The positive-link Euler inventories, in (vertices, edges, faces) order on the moving-bank ribbon, are

    red    (92m + 1, 120m, 20m + 2k + 1)
    blue   (93m + 1, 120m, 21m + 2k + 1).

The 2k contributions are precisely the directed mixed returns. Each exterior circuit contributes one face. The remaining contributions are the per-module components of the fixed local trace. The moving-bank graph in each colour has one positive component through the public sheet.

## The closed fibres depend on the vertex-link basepoints

Assign a separate rose petal to each cycle B. Assign the identity to letters 1, 2, 3 in each module of B, and its petal to letters 4 through 12. This gives one cohomology direction per cycle. The verifier lifts all three-colour links to the Cayley tree before constructing the midpoint surfaces.

With the modal choice of link basepoints used by the checker, one cycle of length s filling the whole chart gave a connected normal sphere of weight 296s − 2. On the tested equal-size multiple-cycle charts the same rule instead gave a connected genus-6s surface of weight 524s for each cycle. In particular, the one-cycle sphere test does not supply simultaneous spherical cuts. The exponent still depends both on the cost of cutting or filling these cycles and on which original roster identifications their marked complements recover.
