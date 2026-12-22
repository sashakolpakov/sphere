# GAP uses right actions.  Conjugation by P means P^-1 X P.
CheckCubicImages := function(n)
    local d, inds, rho, tau, p, i, u, pi, x, r, l, fixed, all, a;
    d := 3*n+1;
    inds := [1..d];
    rho := ();
    p := ();
    u := ();
    for i in [1..n] do
        rho := rho * (i,n+i,2*n+i);
        if i=1 then
            p := p * (n+1,d);
        else
            p := p * (2*n+i-1,n+i);
        fi;
        u := u * (i,n+i);
    od;
    tau := rho^p;
    pi := rho^-1;
    a := Factorial(d)/2;
    if d=7 then
        Assert(0, Size(Group(rho,tau))=168);
        Print("Degree 7 exception of order 168 verified\n");
        return;
    fi;
    Assert(0, Size(Group(rho,tau))=a);
    x := PermList(Concatenation([d+1..3*d],inds,List(inds,i->3*d+i^rho)));
    r := PermList(Concatenation([3*d+1..4*d],List(inds,i->d+i^tau),inds,[2*d+1..3*d]));
    l := PermList(Concatenation(List(inds,i->3*d+i^pi),List(inds,i->d+i^u),
                                [2*d+1..3*d],List(inds,i->i^(pi^-1))));
    fixed := Group(x,r);
    all := Group(x,r,l);
    Assert(0, Size(fixed)=a^4*12);
    Assert(0, Size(all)=a^4*24);
    Assert(0, IsNormal(all,fixed));
    Assert(0, Size(Centralizer(all,fixed))=1);
    Print("Verified inner and both four-block images for d = ",d,"\n");
end;;
for n in [2,4,6,8] do CheckCubicImages(n); od;
QUIT;
