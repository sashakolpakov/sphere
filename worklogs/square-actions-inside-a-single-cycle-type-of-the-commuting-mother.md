# Square actions inside a single cycle type of the commuting mother

Use the [higher-root test](higher-permutation-roots-in-the-commuting-mother.md)
and its [version on a subset](completing-partial-permutations-in-the-higher-root-test.md).
Take the square case $X_0=\sigma$, $d=2$ on every cycle,
$Y_0=\pi^{-1}$. Thus all cycles of $\sigma$ are even. There is no
restriction on the lengths of $\pi$ cycles, the inactive set or the
integer powers. Write $n$ for the number of sites and $z$ for the
sum of absolute powers.

Every such action satisfying the mixed permutation test has a
partial higher-root action with the following properties.

* All $X$ cycles have length **15**, with divisor **3**. Thus
  $W=X^3$ consists entirely of 5-cycles.
* Every $W$ cycle contains at most two active sites. All active
  $Y$ cycles have length one or two and all powers are zero or one.
* The two presented groups are isomorphic, including before the
  triviality test. The new active rotation satisfies the cycle equality
  on each of its components and admits a completion.
* There are at most $15(2n+z)$ sites. A bounded alphabet of marks
  recovers the old action including all powers and inactive choices.

In particular, an exponential bound with these uniform restrictions
would give an exponential bound for all square actions. The proof also
gives modified square relations with the same counting transfer.

## Normalizing the shorter rows

We use the [fixed-site reduction](removing-two-types-of-cycles-from-higher-roots.md)
in reverse. The mixed pair in the old coordinates is
$$
                   A=\sigma\pi,\qquad B^{-1}=\pi^{-1}\sigma,
                   \qquad AB^{-1}=\sigma^2.
$$
Split a $Y_0$ cycle into two successive lists and append one fresh site
to each list, pairing the two new sites by a transposition of $\sigma$.
Either list can be empty. This preserves the mixed test. Indeed in
$Q_0=Y_0\sigma$ it subdivides arrows by the two new fixed sites of
$\sigma^2$. For an empty list the two subdivisions are on one arrow.
The fixed-site reduction recovers the old group when both parts are
active with powers adding to the old power plus one, or when exactly
one part is inactive for an old inactive row. Equivalently one can
splice the two words along their opposite letters and subtract one
from the sum of their powers.

Split each cycle of length $l\ge3$ into $l-2$ triples along a chain,
with the shorter cycles kept. To represent an active power $t$,
give these first pieces power one and insert $|t-1|$ digons of
power zero for a decrease or two for an increase. Here an added
digon is obtained by splitting off one site together with a new site,
so the length of the remaining piece stays the same. For an inactive
row also split off one digon and make just that digon inactive.
At most $2n+z$ pieces result. All pieces have length at most three.
The only active powers different from one are on digons, and every
inactive piece has length two. Each original row gives a tree of
pieces linked by the new transpositions. Mark the new sites so that
splicing and the sum rule recover the old data. Keep the notation
$\sigma,\pi$ for the expanded permutations.

## The larger permutations

Append dummy names to each cycle of $\pi$ to bring its length to
three. Use $L$ for this permutation of the expanded set, now including
the dummy names. Create one $W$ cycle per name $j$. For each triple
of $L$ take one $X$ cycle of length 15 and identify its successive
sites with integers modulo 15. Choose a slot $b_j$ on the cycle of
$W$ corresponding to $j$ and write $a_j=b_j+3$. Require
$$
            b_{Lj}=b_j+1+3s_j\pmod{15}.
$$
Use the list $(s_j)=(1,1,2)$ around the triple for $T=1$ and
$(3,3,3)$ for $T=2$. In both cases $1+\sum s_j=5T$, so the
assignment is consistent. The three $b_j$ lie in different residue
classes modulo three. In the order on the cycle of $W$ through $j$
one sees
$$
             b_j,\quad a_j,\quad X^{-1}b_{Lj},\quad X^{-1}a_{Lj}.
$$
The middle two may coincide, in which case the incoming end is read
first.

At a nondummy name both sites $b_j,a_j$ are active. Use the digons
$$
                   a_j\ \longleftrightarrow\ b_{\sigma j}.
$$
Choose one name per $\sigma$ cycle. Give its digon power zero and
all other digons power one. For a piece with power one choose $T=1$
and at each dummy use just the site $a_j$ as an active singleton
of power zero. For a piece of power zero choose $T=1$ and give its
unique dummy singleton power one. For a piece of power two choose
$T=2$ and give its unique dummy singleton power zero. For an
inactive piece take $T=1$ with no active site at its dummy.
All other sites are inactive.

For the active rotation test first suppress the dummies, using
$\pi$ for $L$ in the displayed order. The two outgoing arrows at $j$
then end at $B j,A j$, respectively. The order of the ends is
$$
          A_{\rm in},\quad B_{\rm in},\quad B_{\rm out},\quad A_{\rm out}.
$$
Pairing the ends and then taking the rotation gives the circuits of
$A^{-1}$ on incoming $A$ ends, of $B$ on outgoing $B$ ends, and of
$B^{-1}A$ on alternate steps of the remaining circuits. The total
is the mixed count $c(A)+c(B)+c(\sigma^2)$, equal to the number
of nondummy names plus two. Connectivity is that of $A,B$.

Restoring a dummy with one active singleton moves the outgoing ends
to a fresh vertex joined from the old one by one arrow. Contracting
that arrow restores the indicated order. An inactive dummy splits
the same two consecutive groups of ends without the joining arrow.
This is deletion of the joining arrow after the previous operation.
Both operations preserve the rotation equality on each component.
Every vertex has free ends, so completion is possible. The same
argument allows several successive dummies.

## Noncommutative change of coordinates

Work over an arbitrary group. On the integer cover of one $X$
cycle choose potentials $g_i$ with
$$
       h_i=g_i^{-1}g_{i-1},\qquad g_{i+15}=M g_i .
$$
The periodic $h_i$ give these uniquely after one choice of origin
value. A common left multiplication conjugates $M$ and is the only
freedom. Now $r_i=g_i^{-1}g_{i-3}$. At inactive slots this is one,
so the potentials are constant between successive designated slots
on the residue class. Use integer lifts $b_j,a_j=b_j+3$ and set
$$
   u_j=g_{a_j},\qquad v_j=g_{b_j},\qquad
   t_j=u_j^{-1}v_j,\qquad R_j=u_j^{-1}M^{-1}u_j.
$$
Let $e_j$ be determined by
$b_{Lj}=b_j+1+3s_j+15 e_j$. Thus $\sum e_j=-T$ on the triple.
Writing $k=L^{-1}j$ put $x_j=u_j^{-1}M^{e_k}u_k$.
The two predecessor potentials at $b_j-1,a_j-1$ agree, since
$s_k$ is between one and three. The four labels therefore read
$$
 \begin{array}{c|cc}
          &a_j&b_j\\ \hline
    h     &x_j&t_j^{-1}x_j\\
    r     &t_j&t_j^{-1}R_j .
 \end{array}                                                       \tag{1}
$$
The only conditions besides the equations at these slots are
$$
          R_{L^{-1}j}=x_j^{-1}R_j x_j,\qquad
          x_j x_{L^{-1}j} x_{L^{-2}j}=R_j^T .                     \tag{2}
$$
Indeed these hold by cancellation. Conversely set one $u_j=1$
and take $M=R_j^{-1}$. Recover successive $u_{L^{-1}j}$ by the
$x$ equations. The transports recover every $R$, and the product
makes the last step consistent. Set $v_j=u_j t_j$ and extend the
potentials by constancy at every other slot and by $M$ over periods.
This is the inverse over arbitrary groups.

An active dummy of power $b$ has $t_j=R_j$ from its inactive $b_j$
slot, then $x_j=R_j^b$. Its transport is automatic. Thus it
subtracts $b$ in (2) after splicing. An inactive dummy gives
$t_j=R_j=1$, so all three $R$ values are one and its free $x_j$
removes the product condition. These are exactly the claimed powers
and inactive choices on the pieces.

Write $f_j$ for the digon power at $a_j$ and set $D_j=x_j^{-1}t_j$.
The product on this digon and the first transport in order give
$$
 \begin{aligned}
      D_{\sigma j}&=t_j^{-f_j}x_j
             =\begin{cases}x_j& f_j=0,\\ D_j^{-1}& f_j=1,\end{cases}\\
      R_{\sigma j}&=x_{\sigma j}x_j D_j D_{\sigma j}.
 \end{aligned}                                                     \tag{3}
$$
In fact the transport is
$t_{\sigma j}^{-1} R_{\sigma j}=x_j^{-1}t_j x_j$.
The second transport follows from the product. One zero on an even
cycle determines all $D$ and gives $D_j=x_j^{-1}$ at that zero.
Consequently (3) reduces exactly to
$$
                       R_i=x_i x_{\sigma^{-1}i}.
$$
Together with (2) after dummy deletion this is the old square test,
with generators $x_i$.

## Varying the digon powers

More generally give any nonempty set of zero positions to each
$\sigma$ cycle. All $D$ are still determined. At a zero $j$ let $p$
be the preceding zero at positive cyclic distance $k$, allowing
$p=j$ for a sole zero. Replace the square relation there by
$$
                R_{\sigma j}
                  =x_{\sigma j}x_j x_p^{(-1)^{k-1}}x_j .           \tag{4}
$$
All ordinary squares at the other positions are unchanged.
This follows by iterating the first line of (3). The mixed numerical
test stays the same. When using (4) on the input before splitting,
keep its zero set on the old $\sigma$ cycles and use a sole zero
on every new transposition. The splicing argument remains valid
since the new sites use ordinary squares. In fact with (4) the
input $\sigma$ can have **odd cycles** as well. Require the same
numerical test on $A,B^{-1}$ and use the indicated $R$ words in
the $\pi^{-1}$ transports and powers. The only role of evenness
was to restore an ordinary square at a sole zero.

For clarity, on a split across two nonempty lists let $U,V$ be the
respective products of old letters and $p,q$ the appended letters.
Their square values are $pq,qp$. Transport over $p$ takes $pq$ to
$qp$, which is the value after the other list, and conversely.
Thus the old transports carry over directly. With initial values
$r,s$ on the two lists, these give $U^{-1}rU=s$, $V^{-1}sV=r$,
and the split products read $Up=r^a$, $Vq=s^b$. Substituting
$p=U^{-1}r^a,q=V^{-1}s^b$ in $pq=s$ gives $UV=r^{a+b-1}$,
and conversely the latter identity gives both new square values.
With one inactive piece the two values are one and the sole
product determines the two inverse letters. An empty list gives
the same computation with the two initial values equal. This
argument never uses the form of an old $R$ word.

Marking the roles of slots, the pieces, the original sites and the
powers takes a bounded alphabet. The $W$ cycles and the induced
permutation of $X$ recover $L$, so deleting dummies recovers $\pi$.
The digons recover $\sigma$. Splicing the marked pieces finishes the
inverse. Thus at $n+z\le N$ the count of simultaneous classes passing
either the original or the modified test is bounded by
$$
                C^N\sum_{j\le 630N} S_{4j}
$$
for an absolute constant $C$. Indeed there are at most $30N$
sites, and the sum of the absolute powers is at most that many,
so the [commuting-mother transfer](higher-permutation-roots-in-the-commuting-mother.md)
applies after completion.


[Checks of the numerical lift and free word identities](verify_higher_dual.py).
