# First occurrences improve the general factorial coefficient

Use the planar lifted turn graphs and decoder from [the patch proof](patch-potentials-and-external-bundles.md).
Let U,K,L count raw vertices, components and edges of the planar
lifts. Let W be the number of split vertices of the bundle graph G
and e its number of edges. Each bundle has one local class at each
end, so all local graphs together have exactly 2e classes.
As before U<=2g, L>=3(e-b), and W<=2b for b bad blue circuits.

Use the connected raw orders with specified roots and one to five
earlier raw neighbours at each nonroot. At each split vertex process
the components in rooted overlap-tree order. The first component
root introduces a class. Every subsequent component root repeats a
class already encountered there. Among the U-K raw nonroots, exactly
2e-W therefore introduce a previously unseen class. In particular

    D = U-K-(2e-W) >= 0

nonroots cannot witness the first occurrence of an active component.
Their class has already appeared. Its activity depends only on the
global order of the split vertex and its neighbour. When a duplicate
is active, its earlier occurrence is active in the same component.

For a nonroot with t earlier raw neighbours, the earlier proof
charges at most p(t)=1/((t+1)(t+2)) for witnessing a component.
Its affine majorant on 1<=t<=5 is

    a(t)=1/6-(t-1)/28=17/84-t/28.

The end values are 1/6 and 1/42. Convexity of p puts it below
this secant. Assign zero charge to every duplicate nonroot, saving
at least 1/42 from its majorant. The sum of the t over all nonroots
is L. With the W possible root witnesses at probability 1/2,

    E s <= W/2 + (17/84)(U-K) - L/28 - D/42
         = (5/28)(U-K) - L/28 + e/21 + (10/21)W
         <= 5g/14 - 5e/84 + O(b).

The earlier spanning-tree estimate E s <= e/3+O(b) holds for
the same random order. Maximizing the smaller of the increasing
and decreasing affine functions gives e=10g/11 and

    E s <= (10/33)g + O(b).

An actual order meets this bound. The original triangle-closure
decoder requires the seed correspondence and no witness order.
The same planar separators, local serials and reconstruction apply.
Their original tetrahedron-scale specialization g=N+o(N), b=o(N),
with o(N log N) other bits yields

    limsup log H_N/(N log N) <= 10/33.

Here H_N counts unlabelled generalized rational homology
three-spheres, hence includes S_N. The previous coefficient was
34/111. Two independent readings checked the first-occurrence
inventory and intersecting estimates. The bound still permits
superexponential sphere growth.

The [independent finite estimate](first-class-witness-correction-to-the-bundle-seed-bound.md)
combines the two bounds for this same random variable with weights
5/33 on (e+W)/3 and 28/33 on the corrected secant. The e terms
cancel after using L>=3(e-b), giving

    E s <= [5(U-K)+15W+3b]/33 <= (10g+23b)/33.

Here K>=W, U<=2g, and W<=2b. The finite inequality holds at every
feasible e. The aggregate optimization is sharp for these numerical
constraints. A stronger estimate would use additional incidence
information or a different choice of local order.
