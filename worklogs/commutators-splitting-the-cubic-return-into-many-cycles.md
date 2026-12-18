# A commutator can split the cubic return into many cycles

For the flag mother $\Gamma=A_4*_{C_3}S_3$, the [fixed-origin cubic test](return-to-the-cubic-equation-at-a-fixed-residue.md) allows a further substitution in which $Q^{-1}P$ on the new names can have arbitrarily many cycles. This removes the need to anchor every copy along one cycle of that particular product. The external successor $L$ still supplies all the names. A passing example below gives three cycles.

Use right actions. Fix $L=(0,\ldots,m-1)$ and two shortest factorizations
$$
                 L=b d c=f h g .
$$
Here shortest means the three transposition lengths on each side sum to $m-1$. Identities are allowed. Set
$$
        u=b^{-1} f b,\qquad T=u f^{-1} L,\qquad H=u h u^{-1}.
$$
Choose a permutation $Q$ and require
$$
     P=QT,\qquad P^3=Q^3=1,\qquad 0P=0,\qquad Q^{-1}d^{-1}Q=H.       \tag{1}
$$
Use just $m$ letters in the group test
$$
       z_{iP}z_{iP^2}=z_{i d^{-1}Q}z_{i d^{-1}Q^2},                    \tag{2}
$$
shortening the left side at 0 to $z_0$. There is one further numerical full-cycle check, specified by the table below. If $R_m$ inputs including the two factorizations pass all numerical checks and (2) presents the trivial group, then
$$
                           S_{72(784m+1)}\ge R_m/1728.
$$

## Action on the seven residues

Number a fine site by $7j+i$ and use the full successor $\widehat T$. Define copy permutations
$$
\begin{aligned}
   B&=Q u f^{-1}, &X&=B f, &W&=b X, &M&=W X W^{-1},\\
   A&=(B b) Q (B b)^{-1}, &Z&=X^{-1}W^{-1}, &V&=X^{-1}A^{-1}.
\end{aligned}
$$
The three arrays of transports in numerical residue order are
$$
\begin{array}{c|c|ccccccc}
 &\text{residue permutation}&0&1&2&3&4&5&6\\ \hline
 \widehat Q &(0\,6\,4)(2\,3\,5)&B&A&X&Z&V&W&M\\
 \widehat K &(0\,2\,5)&1&1&b^{-1}&1&1&bd&1\\
 \widehat H &(2\,3\,6)&1&1&1&f^{-1}&1&1&fh
\end{array}
$$
Take $\widehat P=\widehat Q\widehat T$. The extra check is that
$$
  \widehat U\widehat D\widehat V\widehat D^{-1}
    \quad\text{is full},\quad
  \widehat U=\widehat T^{-1}\widehat H,\quad
  \widehat V=\widehat T^{-1}\widehat K,\quad
  \widehat D=\widehat P^{-1}\widehat U\widehat P.
$$
It suffices to check the seventh power on copies over residue zero since the residue cycle is $(0\,6\,1\,5\,3\,4\,2)$.

The residues of $\widehat K^{-1}\widehat T$ have cycles $(0\,6),(1\,2),(3\,4\,5)$ with returns $c,1,b$. The triple of $\widehat K$ returns by $d$ and all four of its fixed residues have trivial transport. Thus
$$
 c(\widehat K)+c(\widehat K^{-1}\widehat T)=8m-(|b|+|c|+|d|)=7m+1
$$
where $c(\cdot)$ counts cycles. The corresponding cycles for $\widehat H^{-1}\widehat T$ are $(0\,1\,2),(3),(4\,5\,6)$ with returns $g,1,f$, and the $\widehat H$ triple returns by $h$. This proves both prefix tests.

For conjugation, $\widehat K\widehat Q=\widehat Q\widehat H^{-1}$ on the three moving residues says
$$
             X=B f,\qquad b^{-1}W=X,\qquad b d B=W h^{-1} f^{-1}.
$$
The last equation follows from (1). The only changed transport from $\widehat Q$ to $\widehat P$ is $B L=P$ at 0, which fixes copy zero. The latter permutation on residues is $(1\,2\,4)(3\,6\,5)$. The identities $A=B M X^{-1}$ and $M W=W X$ give the triple products
$$
             B M V=X Z W=A X V= Z M W=1 .
$$
Also $A^3=P^3=1$. This proves both cube tests. Reading $\widehat K,\widehat H$ recovers $b,d,f,h$, hence both full factorizations. Reading $B$ recovers $Q$.

## The seven word systems reduce to one

Temporarily let $B,A,X,Z,V,W,M$ carry independent free labels at every source copy. All coefficients have empty labels. Multiply labelled permutations by concatenating the words along the arrows. An equality equates the labels at every source. Write $Y=B L$. In the square $Y^2$ put a star to omit the first label only on the path starting at zero.

The lifted cubic equations in residue order are exactly
$$
\begin{array}{c|l}
0 & (Y^2)^* =g^{-1} X Z b d\\
1 & X V = A^2\\
2 & V A = f^{-1} M V\\
3 & M W = W X\\
4 & A X = B M\\
5 & Z M = Z W b^{-1}\\
6 & W Z = V B .
\end{array}                                                        \tag{3}
$$
For example, to read the row at residue $i$, start just after the first $\widehat P$ arrow. Undo the carry $L$ if $i=0$. On the right read the transport of $\widehat H$ from $i\widehat Q$ on residues, then the next two $\widehat Q$ arrows, then the transport of $\widehat K$ back to $i$. This is valid since $\widehat Q\widehat H=\widehat K^{-1}\widehat Q$. At 0 the first two empty transports give $L^{-1} f h=g^{-1}$.

Rows 5 and 3 give $M=W b^{-1}$ and $W=bX$. Rows 4 and 1 give $A=B M X^{-1}$ and $V=X^{-1} A^2$. With these identities row 2 becomes
$$
                     X^{-1} A^3=f^{-1}B^{-1} A^3,
$$
so $X=B f$. Row 6 then solves for $Z$. In particular, with **all** labels included,
$$
        Q=B f u^{-1},\qquad A=(B b) Q (B b)^{-1},\qquad
        X Z b=X W^{-1} V B b
             = b^{-1} f^{-1} B^{-1} A^2 B b
             = u^{-1} Q^2 .
$$
No labelled cube relation is used. Each elimination solves for a whole permutation of arrow labels by left and right multiplication and inversion. Since the numerical permutations already agree, this is reversible on individual words. Changing the remaining letters from $B$ to $Q$ does not change a single label.

Finally $Y=Q T=P$ and $T=u h g=H u g$, so the first row reduces to
$$
                      (P^2)^*= T^{-1} H Q^2 d .
$$
Read it starting at $iP$. On the right the first $Q$ starts at $iQH=i d^{-1}Q$. Its two labels give exactly the right side of (2). This proves the claimed group test. The count follows by applying the fixed-origin result on $7m$ names.

## A split product with a trivial stabilizer quotient

Take $m=7$,
$$
\begin{aligned}
 b&=(0\,1\,2\,3\,5),&d&=(0\,6)(4\,5),\\
 f&=(0\,1)(2\,6)(3\,4),&h&=(0\,2)(5\,6),\\
 Q&=(0\,1\,6)(2\,5\,3).
\end{aligned}
$$

The remaining factors are forced by $L$. Here $P=(1\,5\,3)(2\,4\,6)$ and
$$
                     T=(0\,2\,1)(3)(4\,6\,5).
$$
The second return over residue zero has one-line array $[6,0,3,1,5,2,4]$. In order the seven rows are
$$
\begin{array}{ll}
 z_0=z_0 z_1, & z_5 z_3=z_6 z_0,\\
 z_4 z_6=z_5 z_3, & z_1 z_5=z_2 z_5,\\
 z_6 z_2=z_3 z_2, & z_3 z_1=z_4^2,\\
 z_2 z_4=z_1 z_6 .
\end{array}
$$
Cancel to obtain $z_1=z_2=1$ and $z_6=z_3=z_4$. The sixth row kills this common value. The third and second then kill $z_5,z_0$.

## An unbounded supply of product cycles

The two shortest factorizations alone can prescribe $T=L^s$ for **any** $s$ when $m$ is odd. Take reflections $b(i)=B_0-i$, $f(i)=F_0-i$ modulo $m$. Then $T=L^{1+2(F_0-B_0)}$. Both $b^{-1}L$ and $f^{-1}L$ are reflections of length $(m-1)/2$ as well, so $d,h$ may be any submatchings of these respective involutions. In particular $m=3r$ with $r$ odd and $s=r$ gives $r$ separate triples in $T$. This observation concerns the numerical product. The two cubes, conjugation, second return and normal generation must still be imposed.

[Copy action and ordered free-word checks](verify_split_cubic_clock.py)
