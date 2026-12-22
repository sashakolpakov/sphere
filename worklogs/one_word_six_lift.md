# One permutation word for every six-row lift

Use [the six-equation lists](six_equation_lift.md#the-three-permutations-in-the-flag-mother)
on \(12m\) sites, with \(\tau\) full on \(m\) indices and the
same fixed \(A,B\). In each of the six matching rows now allow a
completely independent permutation. Products act rightmost first.

| From | To | Transport |
|---|---|---|
| 0 | 4 | \(U\) |
| 1 | 9 | \(V\) |
| 2 | 10 | \(W\) |
| 3 | 11 | \(X\) |
| 5 | 8 | \(Y\) |
| 6 | 7 | \(T\) |

The test below is equivalent to the original cycle and group tests.
It includes the [universal specialization](universal_six_equation_lift.md).
Write \(|g|=m-c(g)\). Define six numerical coefficients
\[
 \begin{array}{lll}
 q_1=V^{-1}YU,&q=V^{-1}TU,&\ell=W^{-1}X,\\
 e=T^{-1}XU,&f=U^{-1}YT,&h=U^{-1}WVT .
 \end{array}
\]
Use the following length conditions.
\[
\begin{aligned}
 |q|+|q_1^{-1}q|+|\ell|+|\tau\ell^{-1}q_1|&=m-1,\\
 |e|+|fe|+|f^{-1}h|+|\tau h^{-1}|&=m-1.                         \tag{1}
\end{aligned}
\]
Next put
\[
 Q=q^{-1}q_1,\quad G=f e,\quad D=e^{-1}q,\quad
 L=f\ell f^{-1},\quad N=h f^{-1},\quad A_*=G D Q=fq_1 .
\]
The only unknown is \(R=f T^{-1}U\). Its numerical equation is
\[
 \boxed{
 R^2=A_* R^{-1} Q R^{-2} L R^2 Q^{-1} G^{-1} R N R Q .}         \tag{2}
\]
Give its arrows arbitrary labels in any group, leaving all
coefficients bare. Require that equality (2) on labelled permutations
implies every label is one. These are all the tests. For fixed
original coefficients obeying (1), solutions of (2) determine the
matching uniquely, and distinct solutions give distinct matchings.

There is also a minimal product constraint on the coefficients of
(2). With \(Z=L^{-1}G D Q N\), we have
\[
             L^{-1}\ G\ D\ Q\ N\ Z^{-1}=1.                       \tag{3}
\]
On **each** orbit of these coefficients the sum of the six lengths
is twice the size minus two. At a group pass, \(R\) preserves every
such orbit separately, and both tests in (2) split over the orbits.
In particular \(f T f^{-1}=R^2 Q^{-1}R^{-1}\) preserves each orbit.
The converse in (6) below characterizes exactly when the product
can be realized by data satisfying (1).

## The contractions

Normalize the short \(A\) registers, in their given order, by
\(U,V,W\) from new indices to old. The normalized matching transports
are \(1,1,1,\ell,q_1,q\). On the \(B\) side normalize by
\(T,VT,U\) in the order starting at symbols \(1,2,3\), respectively.
The resulting transports are \(1,1,h,e,f,1\).
This convention makes the three tree rows on each side bare.

On \(A\), splice in the trees at rows starting at \(0,1,2\).
On \(B\), splice in the trees at \(0,6,1\). Each tree connects
all short registers to the long one. Following the orders after
deletion of the paired tree slots gives one cycle in \(\tau\) order
of chunks on each side. The remaining chords are as follows.

| Chunks | Chords |
|---|---|
| \(5_i,6_i,7_i,8_i,11_i,3_i\) | \((5_i,8_{q_1i}), (6_i,7_{qi}), (3_i,11_{\ell i})\) |
| \(10_i,8_i,3_i,11_i,5_i,2_i\) | \((2_i,10_{hi}), (3_i,11_{ei}), (5_i,8_{fi})\) |

Splicing retains the number of cycles of the rotation times the
matching by first return. On the first line that number is
\[
 c(\tau\ell^{-1}q_1)+c(q^{-1})+c(q_1^{-1}q)+c(\ell)
\]
by following the rotation times the chords on symbols
\(5,7,6,3\), respectively. The first and third traverse one extra
symbol, \(11\) and \(8\), respectively. On the second line it is
\[
 c(\tau h^{-1})+c(fe)+c(f^{-1}h)+c(e^{-1})
\]
on \(10,3,2,11\), the second traversing \(5\) and the third \(8\).
Equating each count to \(3m+1\) gives (1). Equivalently, both chord
sets must be noncrossing.

For example, on the [earlier six-equation table](six_equation_lift.md)
with equal last transports and parameter \(e_0\) called \(e\)
there, our \(B\)-side triple is \((e,f,h)=(1,1,e_0)\). The first
two short \(B\) reindexings in that calculation are right multiplied
by \(e_0\) to make our tree transports identity.

## The equation over every group

Use labels multiplied in traversal order. An inverse arrow reads
the inverse label. A lifted permutation is its numerical permutation
with such labels, and equality compares both the permutations and
all arrow labels. All word manipulations below are ordinary group
identities valid in this larger group too.

Give the two long registers label one. For each short \(A\) register,
lift its reindexing by putting the letter of the old cycle at the
target of the arrow. For \(B\) do the same with the **inverse**
of the old letter. An edge from an old site \(i\) to an old site
\(j\) can be read via the normalized transport on each side.
Use the inverse reindexing at the source, the bare normalized
transport, then the reindexing at the target. The two readings give
labels \(a_i^{-1}a_j\) and \(b_i b_j^{-1}\). Thus equality of the
two readings is precisely \(a_i b_i=a_j b_j\). Every assignment of
the short letters gives a unique set of lifted reindexings, and
conversely, before imposing these equalities.

The rows at \(0,1,6\) force the lifted \(B\) reindexings to be
\(T,VT,U\) in terms of the lifted \(A\) reindexings \(U,V,W\)
and the first lifted \(B\) reindexing \(T\). Indeed row zero equates
the two copies of \(U\), row one equates \(V\) to the second
\(B\) reindexing times \(T^{-1}\), and row six gives
\(VqU^{-1}=T\). All six rows are now equivalent to
\[
 V=TU q^{-1},\qquad X=T e U^{-1},\qquad W=X\ell^{-1},\qquad
 Y=U f T^{-1},\qquad
 U f T^{-1} U=T U Q,\qquad W V T= U h .                           \tag{4}
\]
For the fifth equation use the remaining requirement \(Y=Vq_1U^{-1}\).

Set \(R=f T^{-1}U\). The fifth equation says \(U R=T U Q\), so
\[
                 U=f^{-1} R^2 Q^{-1},\qquad T=U R^{-1}f .          \tag{5}
\]
Conversely (5) gives this fifth equation and the definition of \(R\).
The last equation in (4), after the definitions of \(W,V\), reads
\[
\begin{aligned}
 T &= q U^{-1}T^{-1}\ell U e^{-1}T^{-1} U h\\
   &= q_1 R^{-1} U^{-1}\ell U G^{-1}R h .
\end{aligned}
\]
Here \(U^{-1}T^{-1}=Q R^{-1}U^{-1}\). Substitute (5), conjugate by
\(f\) and multiply on the right by \(R Q\), obtaining (2).
Every operation is reversible. Thus a labelled solution at fixed
numerical \(R\) is equivalent to a solution of the pinned group
test, with the bare solution corresponding to all letters one.
Equations (5) and (4) also recover all numerical transports.

## Minimality on the coefficient orbits

We use two elementary facts about lists with product one. On
\(m\) sites the total length of such a list is at least \(2(m-o)\),
where \(o\) is its orbit count. Expand each factor as transpositions
inside its cycles with the minimum length. At least \(m-o\)
transpositions join previously separate components of the partial
action, hence merge cycles of the current product. Since the final
product is one there are equally many splits. Equality of total
lengths forces equality on each orbit.

Also, in a list attaining equality, replacing any consecutive
sublist by its product preserves equality with the new orbit
count. Work in one original orbit of size \(n\). Cut the cyclic
list into the sublist and its complement, with products \(P,P^{-1}\)
and orbit counts \(a,b\). For the two lists completed by their
inverse products the preceding inequality gives
\[
                2(n-1)+2|P|\ge 2(n-a)+2(n-b).
\]
Thus \(a+b\ge c(P)+1\). The graph on these two sets of orbits
with the cycles of \(P\) as edges is connected by the original
transitivity, so \(a+b\le c(P)+1\). Equality in both length
bounds follows. The bound for the complement with \(P\) appended
is exactly the assertion. Summing over original orbits proves it
in general.

Now put \(F=q_1^{-1}\ell\). Before combining factors use the list
\[
 L^{-1},\ G,\ e^{-1},\ q,\ Q,\ N,\
                    f h^{-1}\tau f^{-1},\ f\tau^{-1}F f^{-1}.
\]
The product of its first six entries is
\(Z=f F^{-1} h f^{-1}\), so the list multiplies to one. It is
transitive since its group contains \(f=G e^{-1}\), \(h=Nf\) and
then \(\tau\). Its total length is \(2m-2\) by (1). Combine the
last two entries and then the third and fourth. This gives (3)
with the claimed minimality.

Finally take any bit function constant on the orbits of (3).
Conjugating the bare solution of (2) by the diagonal assignment
of those bits leaves each coefficient bare. The resulting lift
of \(R\) has label \(u_i+u_{R i}\) on its arrow from \(i\).
Even the binary pass condition forces this to vanish for every
such function. This proves preservation of each orbit. The word
and labels can now be read independently on them.


## Which minimal products occur?

The six coefficients of (3) can be used **without** the extra
splitting data \(q,e\). Here is an exact criterion with no reference
to a prescribed clock. Assume the minimal product property (3) on
all coefficient orbits, and put
\[
            H_0=N G,\qquad F_0=Q^{-1}D^{-1}G^{-1}L G .
\]
There exist numerical coefficients as in (1) giving this product
for some full \(\tau\) if and only if both of the following hold.
\[
 \begin{aligned}
       |H_0|&=|N|+|G|,\\
       \langle H_0,F_0,D\rangle
          &\text{ has the same orbit partition as (3).}            \tag{6}
 \end{aligned}
\]
The data can then be chosen with \(D=e^{-1}q\) length-additive.
In particular **each** orbit can be used separately.

We use two elementary consequences of shortest products. In a
length-additive product, the cycles of the product are exactly
the joint orbits of the factors, since every transposition in
a shortest expansion joins. Also the images of the linear maps
\(P-I\) over the factors \(P\) form a direct sum in the ordinary
permutation representation. Indeed their span is generated by
the differences on the orbits, of dimension the length of the
product, equal to the sum of the individual dimensions. We let
\(P e_i=e_{Pi}\).

For necessity set \(x=e^{-1}\), \(y=q\), so \(D=xy\), and write
\(F=F_0 x=q_1^{-1}\ell\). We have
\[
       h=H_0 x=N G x,\qquad
       F=Q^{-1}y^{-1}\ell,\qquad
       \ell=x^{-1}G^{-1}L G x .
\]
The first two products are shortest by (1), since extending each
to the full clock adds up to its length \(m-1\).
This gives the first line of (6). Take any vector \(b\)
invariant under \(H_0,F_0,D\). It is invariant under \(N,G\) by
the shortest product for \(H_0\). Set \(b'=x^{-1}b\). Then
\[
 F b'=y^{-1}b'=b,\qquad (Q-I)b=y^{-1}(\ell-I)b'.
\]
The last two sides belong to the images for \(Q^{-1}\) and
\(y^{-1}\ell y\) respectively. Those are disjoint by the shortest
product \(F=Q^{-1}(y^{-1}\ell y)y^{-1}\). Thus \(b\) is invariant
under \(Q\), and \(b'\) under \(\ell\), giving invariance of \(b\)
under \(L\) as well. Taking orbit indicators proves (6).

For sufficiency write \(o\) for the number of coefficient orbits and
put
\[
               \delta=(|Q|+|D|+|L|-|F_0|)/2 .
\]
This is a nonnegative integer by the expression for \(F_0\), the
triangle inequality and parity. Since \(F_0^{-1} H_0=G^{-1} Z G\),
minimality of (3) gives
\[
            |F_0|+|H_0|+|F_0^{-1}H_0|=2(m-o-\delta).
\]
By the product-one length bound, \(\langle F_0,H_0\rangle\) has
at least \(o+\delta\) orbits. A shortest transposition word for
\(D\) joins these orbits into exactly \(o\) components by (6).
Select \(\delta\) of its transpositions forming a forest between
the orbits, in their original relative order. Their product \(x\)
is a prefix of \(D\), since one can move each selected factor
to the front past unselected ones by \((a,b)\mapsto(b,b^{-1}ab)\).
Set \(y=x^{-1} D\). Then \(|x|=\delta\), \(|y|=|D|-\delta\).
Multiplication on the right by \(x\) increases each of
\(|F_0|,|H_0|\) by \(\delta\), as every selected edge joins
different components even after the preceding selections.

Choose \(e=x^{-1}, q=y, q_1=yQ, f=G x\), and set
\(h=H_0 x, \ell=f^{-1}L f, F=F_0 x=q_1^{-1}\ell\). By construction
\[
       |F|=|Q|+|y|+|L|,\qquad |h|=|N|+|G|+|x|.
\]
These are exactly the two shortest products used in the necessity
proof. Hence \(F,h\) jointly have the coefficient orbits. Indeed
they generate the same orbit partition as \(Q,y,\ell,N,G,x\), and
\(x,y\) only use sites in a common \(D\) cycle. Now
\[
                   |F|+|h|+|F^{-1}h|=2(m-o).
\]
Use the [common full cycle](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions)
on each orbit, as the pair has equality there. Concatenate the full
cycles by \(o-1\) joins. Both \(F,h\) remain prefixes of this full
\(\tau\), proving (1). All restored coefficients preserve the
individual coefficient orbits, proving the separate realization
claim.

## An equivalent count

Let \(W_m\) maximize the number of solutions of (2) passing the
label test, for a single **transitive** tuple (3) with minimal total
length and (6). Then
\[
     W_m\le576m\,S_{24m},\qquad
     S_N\le K^N\max_{360N\le m<420N} W_m
\]
for an absolute \(K\). For the first bound fix the recovered
coefficients, clock and naming once before varying \(R\).
The reconstruction is injective and the balanced comparison costs
\(96(6m) S_{4(6m)}\). For the reverse bound use the
[universal six-row specialization](universal_six_equation_lift.md#the-exact-permutation-test)
with prescribed \(T,F\) in that theorem's notation. In our notation
it has \(q=\ell=e=f=1,\ q_1=F,\ h=F^{-1}T\), and thus
\(G=D=L=1,\ Q=F,\ N=F^{-1}T\). These coefficients are jointly
transitive. The word (2) reduces to \(R^2=T R F\), and the universal
count gives the second bound.

[Checks](verify_one_word_six_lift.py)
