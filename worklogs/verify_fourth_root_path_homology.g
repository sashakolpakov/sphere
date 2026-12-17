# GAP uses right actions. Test the two integral abelianizations directly.
CheckPath := function(a,b,m)
    local free, x, rels, i, h, c4, target, hom, norm, p, u, v, cycles, distance;
    if Order(a) <> 4 or Order(b) <> 4 or
        Length(Orbit(Group(a^2*b^2),1)) <> m then
        Error("squares do not form a full path");
    fi;
    free := FreeGroup(m);
    x := GeneratorsOfGroup(free);
    rels := [];
    for i in [1..m] do
        Add(rels,x[i^a]*x[i^b]*x[i^(a^-1)]*x[i^(b^-1)]);
    od;
    h := free / rels;
    c4 := CyclicGroup(4);
    target := First(Elements(c4),z -> Order(z)=4);
    hom := GroupHomomorphismByImages(h,c4,GeneratorsOfGroup(h),List(x,z -> target));
    norm := Kernel(hom);
    if AbelianInvariants(h) <> AbelianInvariants(CyclicGroup(4*m))
        or AbelianInvariants(norm) <> AbelianInvariants(CyclicGroup(m)) then
        Error("integral invariant factors");
    fi;
    cycles := z -> Length(Cycles(z,[1..m]));
    distance := function(z,w) return m-cycles(w*z^-1); end;
    p := a*b^-1;
    u := b^-1*a^-1*b^-1*a;
    v := a^-1*b^-1*a^-1*b;
    if ((cycles(u)+cycles(v)=m+1) <>
        (distance(a^2,p^2)+distance(p^2,b^-2)=m-1))
        or Length(Orbit(Group(u*v),1))<>m then
        Error("visible midpoint");
    fi;
    Print("m=",m,", abelian orders ",4*m,", ",m,
        ", planar=",cycles(u)+cycles(v)=m+1,"\n");
end;;

CheckPath((1,3,2,4),(2,4,3,5),5);
CheckPath((1,5,2,6)(3,8,4,7),(2,6,3,7)(4,8,5,9),9);
CheckPath((1,5,2,6)(3,10,4,9)(7,11,8,12),
    (2,8,3,9)(4,13,5,12)(6,10,7,11),13);
QUIT;
