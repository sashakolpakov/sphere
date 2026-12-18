# Three ordered pools and a factorial return calculation

Here is a finite algebraic target for repairing a packet. Its counting and group conclusions hold exactly in the weighted return model below. A sphere lower bound would additionally require a bounded-cost realization of these weights and independently variable orders by the actual mother-group returns.

For an index set of size \(k\), use three ports \(A_i,B_i,C_i\) for each index and put
\[
  V(A_i)=X_i,\qquad V(B_i)=V(C_i)=1
\]
in the free group on \(X_1,\dots,X_k\). The packet transition \(L\) cyclically sends \(A_i\) to \(B_i\) to \(C_i\) to \(A_i\), with unit weight. Let \(f,g,h\) be full index cycles satisfying \(hgf=1\), composing as functions. Initially let \(R_0\) run through the three pools separately in these orders, and give a clock step from \(d\) to \(R_0d\) the weight \(V(d)^{-1}V(R_0d)\).

The returns of \(LR_0\) are three-step circuits. The one starting at \(A_i\) visits \(B_{fi},C_{gfi}\) and returns to \(A_i\). Its entire weight is \(X_i^{-1}X_{fi}\); the other two clock steps use only unit values. Hence this preliminary circuit family identifies every \(X_i\) with the same generator.

A single full clock can enforce triviality as well. Choose one \(i\) and reassign the following three outgoing clock steps, leaving all others as in \(R_0\).
\[
     R(A_i)=C_i,\qquad R(B_{fi})=A_{fi},\qquad
     R(C_{gfi})=B_{gfi}.
\]
These are the three original targets in cyclically permuted order, one from each of the three previously disjoint clock cycles. Consequently \(R\) is one cycle on all \(3k\) sites. Now weight a clock edge by \(V(d)^{-1}V(Rd)\). The three indicated sites are fixed points of \(LR\). Their weights are \(X_i^{-1},X_{fi},1\), respectively. The other \(k-1\) three-step circuits persist with all their weights. Thus the actual positive-direction first-return products in this weighted model normally generate the whole free group. There are \(3k\) clock steps.

## An explicit factorial family of three long orders

For \(k=2m+1\), fix \(f\) as follows. Take the even and odd sites in cyclic order on \(\mathbb Z/(2m)\), and an extra site \(*\). Let \(f_0\) advance cyclically on the first \(2m\) and fix \(*\). Put \(f=(*\ 0)f_0\). On the even sites choose any \(m\)-cycle \(\pi\), numbering each even or odd pool by \(0,\ldots,m-1\). Define \(b_0\) to act by \(\pi\) on the evens, by \(\pi^{-1}\) on the odds and to fix \(*\). On the ordinary sites \(b_0f_0\) exchanges parity. Its square on the even pool is \(\pi t\pi^{-1}\), where \(t\) is their cyclic successor in the numerical indexing. It therefore has one \(2m\)-cycle on the ordinary sites.

Set \(g=(*\ 1)b_0(*\ 0)\). The first transposition applied on the right joins the extra site to the even cycle, and the one on the left joins the resulting cycle to the odd cycle. Thus \(g\) is full. So is \(gf=(*\ 1)b_0 f_0\), since it joins the extra site to the ordinary \(2m\)-cycle. Take \(h=(gf)^{-1}\). This gives \((m-1)!\) different numbered triples over the single fixed \(f\); recovering \(g\) recovers \(b_0\) and \(\pi\).

With the three roles named, \(L\) identifies the indices across the pools. The three cross-pool steps of \(R\) are exactly the replaced steps. Reconnecting their departures and arrivals within each pool recovers the three original full cycles. An unrooted simultaneous relabelling preserving fixed \(f\) costs at most \(k\), its centralizer order. Thus even the unrooted abstract input inventory is factorial at linear size.

## What a physical packet must retain

In the [actual geodesic-prefix comparison groupoid](preserving-the-exact-group-when-local-clocks-are-joined.md) a free symbol starts on every fourth-row arrow. The weighted source above instead starts with only the \(k\) surviving generators \(X_i\). A physical realization must derive the two unit pools and the displayed arrow weights from its old return relations, keep the three orders recoverable, and realize the stated packet and clock transitions. Merely assigning the unit values by hand gives a quotient and cannot establish finiteness of the physical stabilizer.

In the [sextuple's short-cap presentation](factorial-registrations-at-three-interior-corners.md), one can choose the common coordinate on \(B_{\pi i},C_{\pi i}\) to be one; the other register carries its remaining free generator. That construction obtains the equality from a cap using consecutive exterior visits at \(B_j,C_j\). With three separately ordered contiguous pools of visits this does not permit the two independent free cyclic orders used in the factorial family above. The unresolved task is to derive neutral transport in both orders at the same time.
