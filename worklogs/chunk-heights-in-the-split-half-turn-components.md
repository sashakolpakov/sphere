# The chunk-height quotient for arbitrary half-turn clocks

Let \(b(i)\) be the numbered chunk of a site \(i\) in the [odd-width half-turn construction](simultaneous-half-turn-returns-in-ordered-chunks.md). Let \(B\) be its permutation on sites. Assume each chunk has a fixed site, so its individual wrap generator has already been killed. Draw the chunk rectangles on all three banks. A negative position of name \(s\) lies in the rectangle indexed by \(b(\lfloor s/2\rfloor)\), and a positive position lies in the one indexed by \(b(\lfloor\mu(s)/2\rfloor)\).

Make the graph \(J\) on the \(h\) chunks with an arrow from \(b(B^{-1}i)\) to \(b(i)\) for each site \(i\). Write \(c\) for its component count. Even if one adds any further closed comparisons within this split frontier, the normalized group on the old site increments has a quotient of free rank \(h-c\). This also holds for subsequent signed caps and reuse of their prefix spokes when each added curve stays in the split frontier. The original residual root can be sent to one.

## The quotient on the actual slots

Use independent names \(t_u\), setting one base name in each component of \(J\) to one. Send the positive even-site increment \(x_i\) to
\[
                   t_{b(B^{-1}i)}^{-1}t_{b(i)} .
\]
The product on each \(B\)-cycle telescopes. The normalized group before the extra comparisons is free on all but one increment of every such cycle. A path in \(J\) from a base chunk to \(v\) reads \(t_v\), using inverses for reverse arrows, so the image is exactly the stated free group.

Write \(p=U^a B^{-1}\), where \(U\) steps around one chunk. The positive end of \(E_i\) thus lies in chunk \(b(pi)=b(B^{-1}i)\), the negative end in \(b(i)\), and its positive word is \(x_i\). For \(O_i\), set \(j=p^{-1}i\). Its positive end lies in \(b(j)\), its negative end in \(b(i)=b(B^{-1}j)\), and the word is \(x_j^{-1}\). Every rung joins the same chunk at the two banks. Every gate lane stays in one chunk and its wrap letter has already been killed. Under the displayed map, every directed old band from rectangle \(a\) to rectangle \(b\) therefore reads \(t_a^{-1}t_b\).

Each used turn remains in its own rectangle, including after cutting a rectangle into sectors. Assign a new cap disk the chunk of its chosen starting end. A cap spoke has as its word the prefix transport from the base to the corresponding turn, or its inverse. Its image again equals the difference of its endpoint heights. This argument extends inductively over further cuts. Consequently every closed comparison made in these disks has trivial image, and its insertion preserves the quotient.

The fully split signed system is equivariant under any simultaneous permutation of the chunk names. For example, two identical full clocks on eleven chunks give a rank-ten quotient even when the underlying numerical order of the eleven chunks is retained in the original marked material. A completion that removes those heights must use some information outside the equivariant split comparison system.
