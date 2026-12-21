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
