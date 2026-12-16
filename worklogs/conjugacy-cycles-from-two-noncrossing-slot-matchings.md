# Closing conjugacy cycles from two noncrossing slot matchings

Take a circle of \(m\) slots with two consecutive ends in each. Draw one noncrossing perfect matching on each of two copies of these ends. On the first copy read from the second end of slot \(t\) to the first end of slot \(r(t)\). On the other copy read from the first end of \(t\) to the second end of \(q(t)\). Every noncrossing matching is available in either role, since opposite parities must be matched. Write \(S=q r^{-1}\).

There is a two-colour registration with \(m\) distinguished hexagonal words and one extra digon per cycle of \(S\). These faces alone certify the trivial nonabelian group. A cycle needs just one pinned subject even when its conjugators come from other cycles and have not been pinned. The construction has \(6m+2c(S)\) prescribed letter occurrences, so the [alternating-word transfer](alternating-word-presentations-as-two-colour-rectangle-states.md) gives sphere actions at linear cost. The two independent planar matchings allow \(\operatorname{Cat}_m^2\) choices with the slots rooted; this counts marked inputs, before forgetting the reading of the sphere.

## The equations

Use a root \(o\), one subject \(X_t\) per slot, and set \(Y_{r(t)}=X_t\). The hexagon for \(t\), with the symbols below denoting its successive occurrences, is
\[
 \underbrace{X_{St}}_{V_t}
 \underbrace{Y_t^{-1}}_{C_t}
 \underbrace{o}_{A_t}
 \underbrace{X_t^{-1}}_{U_t}
 \underbrace{Y_t}_{D_t}
 \underbrace{o^{-1}}_{B_t}.
\]
Add the digon \(X_t o^{-1}\) for one \(t\) in each cycle. With \(o=1\) the hexagon gives \(X_{St}=Y_t^{-1}X_tY_t\). The chosen \(X_t=1\) therefore propagates around its entire cycle, independently of the value of \(Y_t\) at every intermediate step.

## Common occurrence orders for the two plane maps

Temporarily keep \(X\) and \(Y\) distinct. At \(o\) make slot \(t\) consist of \(A_t,B_{S^{-1}t}\), in that order. The sign convention colours the outgoing edge of a positive letter blue and that of a negative letter red. On red, the path through this slot from \(A_t\) to \(B_{S^{-1}t}\) goes through \(Y_t,X_t\), in that order. On blue, it goes through \(X_t,Y_{S^{-1}t}\). Each chart is thus a plane collection of triangle petals at \(o\). Every internal vertex has degree two before the identifications.

On the exterior boundary, red identification of \(X_t\) with \(Y_{r(t)}\) joins the second site of petal \(t\) to the first of petal \(r(t)\). On blue the same named identification joins the first site of petal \(t\) to the second of petal \(Sr(t)=q(t)\). The supplied arcs therefore realize all identifications simultaneously on each side. Insert disjoint arcs in the exterior face and contract each arc to identify its endpoints. These operations give a plane map even if two sites of the same petal are identified.

The induced orders agree on occurrences in both colours. At the merged site \(X_t=Y_{r(t)}\) the cyclic order is
\[
                (V_{S^{-1}t},\,U_t,\,D_{r(t)},\,C_{r(t)}).
\]
Indeed in each colour the triangular interior traversed from the second hub end to the first uses the turn \(V_{S^{-1}t}\to U_t\) at its \(X\)-site and \(D_i\to C_i\) at its \(Y_i\)-site. Joining their two exterior corners preserves these turns and splices the exterior turns, yielding precisely this degree-four rotation.

For each pin in slot \(t\), place its root occurrence between \(A_t,B_{S^{-1}t}\) and its subject occurrence between \(V_{S^{-1}t},U_t\). These gaps lie in the interior of petal \(t\) in each colour. A single new edge across each of the two respective interiors realizes the digon. Distinct pins use distinct petals and subject sites. Putting incoming and then outgoing half-edges at each occurrence in the specified common cyclic orders makes every designated word a full boundary walk. All other faces may be kept.

The [rotation verifier](verify_conjugacy_cycles_on_split_slots.py) checks both plane Euler counts and follows every prescribed facial dart, including all pins. It exhausts all \(19{,}414\) pairs through six slots. The numbers requiring only one pin for \(m=1,\ldots,6\) are \(1,2,9,50,333,2474\).

The cycle step in this construction is recovered as \(S=q r^{-1}\) from the two end matchings. In particular, a free factorial choice of the conjugacy order would double-count the same data. The result supplies a planar realization of simultaneous conjugacy propagation with unknown conjugators. Its marked inventory grows exponentially in this split-slot model.
