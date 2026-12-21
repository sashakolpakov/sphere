# A matching between two plane registrations with an order-two quotient

Use rightmost-first composition. On an even number m of names take permutations F,D and a perfect matching N. Require

    (F,D) and (F,N D N) transitive plane,

in the difference convention, c(P)+c(Q)+c(PQ^-1)=m+2. Use letters y constant on F and x constant on D, with t_i=y_i x_i. Pin one x and require that

    t_i t_{N i}=1   (one per N pair)                                  (*)

give exactly the cyclic group of order two. There is always a quotient of order two by taking x trivial and y nontrivial. The choice of the x pin is immaterial since one can replace each x_i by x_j^-1 x_i and each y_i by y_i x_j, preserving every t. The changes of pin are inverse.

Then the simultaneous classes count at most 192 m^3 S_{4m}. In particular there is no extra condition that F D^-1 be an involution, nor that F N D^-1 N D^-1 be a full cycle. At any pass cF+cD<=m/2+1 by rational rank. The case of equality corresponds to c(F D^-1)=m/2+1. In particular one can use an involution with exactly two fixed points in this last position.

## Two copies of the incidence data

On two copies, denoted + and -, use

    A=(F, N D^-1 N),   B=(D,N F^-1 N),   C(i,±)=(i,∓).

The A,B components are the two plane pairs, since simultaneous inversion and swapping preserve plane count. The A,C pair is transitive since A acts by F on positives and C A C by N D^-1 N. The A C circuits alternate signs, so c(AC)=c(F N D^-1 N). Together with c(A)=cF+cD, c(C)=m this gives plane equality on 2m names. For B,C the same argument uses (D,N F^-1 N) and c(D N F^-1 N)=c(F N D^-1 N).

In the [triangle presentation on the three partitions](a-universal-order-three-conjugator-with-one-fixed-site.md#connecting-the-three-pairs-with-no-new-sites), the two AB vertices are joined to each of CA and BC by their A and B edges, and C goes from BC to CA. Use a tree of one positive A edge, one positive B edge and one negative A edge. Specifically, choose a positive site j. Pin A at j, B at positive Nj, and A at negative j. Eliminating C compares the two A B products at every site i. Name the positive A and B letters y_i^+,x_i^+, the negative A and B letters (x_{Ni}^-)^-1,(y_{Ni}^-)^-1. This gives

    y_i^+ x_i^+ y_{Ni}^- x_{Ni}^- = 1,     y_j^+=x_{Nj}^+=x_{Nj}^-=1.  (**)

Here both y lists are F-constant, both x lists D-constant. There is one row per original site i. The doubled group is exactly the kernel of the map from (*) to the group of order two. To see this, start an even word in state + and track two states interchanged by y steps but preserved by x. A y step starting at + or - reads y^+ or y^- respectively, and x steps in the - and + states read x^+ and x^- respectively. Inverse steps read the inverse labels of the corresponding forward steps. This convention makes the row in (**) the positive reading of t_i t_{Ni}, with the counterpart at Ni its negative reading up to cyclic shift. The pin at Nj lifts on both states. Use the y_j step from + to - as the tree edge joining the two states. Thus each symbol remaining in (**) reads a loop based at + by prepending and appending the appropriate tree paths. This defines a map to the even subgroup preserving every relator. Conversely every even word reads a loop. Its value in (**) is unchanged under free reduction or insertion of a conjugated defining relator, since either starting state gives a defining row. The maps are inverse by cancellation of tree paths. In particular (**) is trivial exactly at a pass.

Now apply the [join (3)](a-universal-order-three-conjugator-with-one-fixed-site.md#connecting-the-three-pairs-with-no-new-sites) at the positive j. Explicitly replace A by (A j, C j) A. This joins the two pinned A cycles. The two AB components merge, while the A C circuit through C j and A j splits. Hence all three pairs are transitive plane. The presentation is unchanged because the merged A letter is the new tree edge replacing two letters both pinned to one. The other pin is the positive B edge as before. Equivalently, to use positive and negative suffixes as indices one must interpret j above as (j,+), C j as (j,-).

## Count

The [native transfer](native-sphere-tables-from-three-set-partitions.md) now has 2m sites, giving 4m tetrahedra and at most 48 readings up to simultaneous renaming. On a representative mark the two sites j and the former A j (at most 4m² choices). Undo the transposition, identify the positive AB component by j and name the negative sites using C. F,D are the positive A,B. In these coordinates N is an isomorphism of (F,D) to the inverse-swapped negative pair. There are at most m choices by transitivity. This proves the asserted bound.

## Further necessary conditions

Since t has inverse values at paired sites, over the binary field the intersection

    E_N ∩ (E_F+E_D),

with E denoting invariant functions, must consist of constants. In fact every member reads an assignment of binary t, and after pinning x the decomposition is unique since F,D are transitive together. Thus (*) has exactly one binary dimension at a pass. Also both (F,N F N) and (D,N D N) must be transitive. For example N permutes the joint orbits of F and N F N. More than one orbit of this induced involution gives a nonconstant common invariant. If it exchanges exactly two components, assigning y values +1 and -1 on them and x=0 gives a nontrivial rational character. The same proof works with D after changing the pin by a common shift.

## Examples

On m=2r sites indexed 0,...,2r-1 use F the successor, N the half-turn and D the single indicated cycle (0,r,r+1,...,2r-1), fixing every other site. Both D and N D N are interval cycles in F, giving the two plane equalities. Pin the x value on the indicated D cycle. The N pair (0,r) now gives y²=1 and each remaining pair forces the corresponding singleton x to be one. Hence the group is precisely the cyclic group of order two. These are checks of the criterion, with only one example per size.

[Checks](verify_signed_dual_pair.py) compare the two lifted relators with the pinned products after the join, test the rotation and recovery identities on all small pairs with a standard matching, and check the example through sixty sites.

## The dual test for arbitrary G

Set m=2r and define

    G=F D⁻¹,   N′=D N D⁻¹,   K=N G N′,
    o=number of joint orbits of G,N,N′.

These are also the joint orbits of K,N,N′. The two plane conditions give

    cG=cK=r+1+e,   e=r+1-cF-cD,

since K D=N F N. In particular (K⁻¹,D) is transitive plane. The signed test (*) is equivalent to the following test.

1. Require o=e+1.
2. Use one a letter per K cycle, with one a pinned to one per joint orbit of G,N,N′. Require the presentation

       a_i⁻¹ a_{D i}=a_{N i}⁻¹ a_{D N i}       (one per N pair)          (1)

   to give the cyclic group of order two.

There are r letters left in (1), and r relations. Moreover at any pass the sites admit two colours, unchanged by G and exchanged by N and N′. There are exactly two choices per joint orbit. The equivalence and the colours need neither connectedness of the joint action nor any involution hypothesis on G.

### From the products to walks around G

Write d_i=t_{D⁻¹ i} and h_i=d_i t_i⁻¹. Given (*) with t_i=y_i x_i, the edge labels satisfy

    t_{N i}=t_i⁻¹,    d_{N′i}=d_i⁻¹,    h_i=y_{G i} y_i⁻¹.

Thus the product of the h labels along each G cycle is one, taken last on the left. Conversely one can use arbitrary t with these inverse and product constraints, where d is still the stated translate. To prove this, form the graph on F cycles, with an edge at each i directed from the class of i to that of G i, carrying left multiplier h_i. This graph is connected by transitivity of G,F. Besides the G walks, there are reverse walks using the edges backwards in D order. Indeed the end of the backwards traversal of i has the same F class as G D i, and the reverse label h_i⁻¹=t_i t_{D⁻¹ i}⁻¹ makes each such product telescope.

Integrate on a spanning tree starting with y at the pinned x site j set to t_j. The unused edges are a tree on the G and D walks, with an edge for each shared index. In fact the whole graph on the walks is connected since G,D generate transitively. A nonempty cut supported on the first tree would be even at every vertex there, as it is the binary sum of closed walks on one side. This is impossible. The count of unused edges is m-cF+1=cG+cD−1, proving the tree claim. At each leaf walk all but one edge multiplier is already integrated correctly. Its product forces the remaining one. This works also with loops and repeated vertices. We obtain every y uniquely. Then x_i=y_i⁻¹ t_i is D-constant since y_{D⁻¹ i}=y_{G i}, and x_j=1 as required.

Thus the entire presentation is on r independent t generators with signs supplied by N, imposing only the cG walk products of h. We will also use the tree argument just given for graphs whose two opposing uses of an edge can belong to the same walk. In that case the corresponding edge of the graph on walks is a loop. Such edges still cancel in the cut argument and none belongs to the remaining tree.

### Why every joint orbit has the equality

Over the rationals every joint orbit contributes a row dependency of the cG products. The sum over all indices of that orbit of the linear terms d_i−t_i vanishes identically, since each of the two lists separately cancels on its own matching. These dependencies have disjoint supports on the rows, hence are independent. Finite abelianization of (*) forces rank r, so o≤cG−r=e+1.

For the other inequality, take the graph with vertices K cycles and, for each N pair, an edge from the class of i to the class of N i, with forward label t_i. Likewise each N′ pair gives an edge from the class of i to that of N′ i with label d_i. Here one freely chooses the forward endpoint in each pair. For a G walk at i, take the steps

    N i → i → N′ i.

These have product d_i t_i⁻¹. The last vertex equals the class of N G i because K N′ i=N G i. Thus the steps concatenate along G into closed walks. Every edge occurs exactly twice, once each way. The graph has exactly the o components above. Its graph on walks has vertices G cycles and edges joining the walks at each N pair and each N′ pair, so is connected on each of those same joint orbits. Apply the cut argument of the preceding paragraph. Upon removing a spanning tree in each vertex component, the remaining edges connect the walks on each orbit. Thus

    2r−cK+o ≥ cG−o,     giving o≥e+1.

At a pass equality holds, so these remaining edges form a tree on the walks in each orbit separately.

### Integration, colours and converse

Assume now o=e+1. For any solution in the t generators, multiply along the vertex trees with one a pinned per joint orbit. The leaf argument applies to the G products and gives uniquely

    t_i=a_{N i} a_i⁻¹,      d_i=a_{N′ i} a_i⁻¹.

The condition d_{D i}=t_i then reads a_{D N i} a_{D i}⁻¹=a_{N i} a_i⁻¹, precisely (1). Conversely given (1) these formulas satisfy d_{D i}=t_i and the inverse constraints. Each G product telescopes using the equality of K classes at N′ i and N G i. The constructions use products and inverses in the indicated orders and are inverse substitutions over arbitrary groups. Thus equality of o and e+1 is sufficient for isomorphism of the two presented groups.

Take the particular solution in the order-two group with every t and every d nontrivial. Integration supplies binary values a constant on K and changing on both matchings. They are also unchanged on G since G=N K N′. Conversely any such colouring is constant on K and the two choices of starting colour on each orbit exhaust the possibilities by connectedness. This proves colour existence already from o=e+1. It includes orbits with only two sites and parallel edges.
