# Run with gap -q -b worklogs/verify_two_register_quaternion_page.g.
# Tables are zero based. GAP acts on the right.
PagePermutation := images -> PermList(images + 1);;

NativePageGroup := function(a, b, c, degree)
    local free, letters, edge, row, i, relations;
    free := FreeGroup(3 * degree);
    letters := GeneratorsOfGroup(free);
    edge := function(r, j)
        return letters[(r mod 3) * degree + j];
    end;
    relations := [];
    for row in [0..2] do
        for i in [1..degree] do
            Add(relations, edge(row, i)
                * edge(row + 1, i ^ [a,b,c][row + 1]) / edge(row - 1, i));
        od;
    od;
    return free / relations;
end;;

DeleteLastSites := function(p, d)
    local images, i, j;
    images := [];
    for i in [1..d] do
        j := i ^ p;
        while j > d do j := j ^ p; od;
        Add(images, j);
    od;
    return PermList(images);
end;;

CheckPage := function(aImages, bImages, expected)
    local a, b, c, d, w, s, l, square, e, conjugate, g, target, x, y, role, map;
    d := Length(aImages);
    a := PagePermutation(aImages);
    b := PagePermutation(bImages);
    c := a*b;
    w := [c^-1*b^-1*a, a^-1*c^-1*b, ()];
    s := w[1]*w[2];
    if Length(Orbit(Group(s), 1)) <> d or
        Sum(w, p -> d - Length(Cycles(p, [1..d]))) <> d-1 then
        Error("visible clock or defect sum");
    fi;
    l := w[1]^-1*c^-1;
    square := c*l^-1;
    e := l*w[2]^-1;
    conjugate := e^-2*c^-1*e;
    if square <> a^2 or e <> a^-1*c*a or a^-1*s*a <> conjugate then
        Error("hidden-permutation identities");
    fi;
    if expected > 0 then
        g := Image(IsomorphismSimplifiedFpGroup(NativePageGroup(a,b,c,d)));
        target := QuaternionGroup(8);
        if expected > 1 then
            target := DirectProduct(target, CyclicGroup(expected));
        fi;
        if Size(g) <> 8*expected or IsomorphismGroups(
            Image(IsomorphismPermGroup(g)),target) = fail then
            Error("native group");
        fi;
        Print("degree ",d,", group order ",Size(g),"\n");
    fi;
    if expected = 0 then
        g := NativePageGroup(a,b,c,d);
        target := QuaternionGroup(8);
        x := First(Elements(target), z -> Order(z) = 4);
        y := First(Elements(target), z -> x*z <> z*x);
        role := [x,y,x*y];
        map := GroupHomomorphismByImages(g, target, GeneratorsOfGroup(g),
            List([0..3*d-1], j -> role[1+QuoInt(j,d)]));
        if map = fail or not IsSurjective(map) or
            AbelianInvariants(Kernel(map)) <> [3,3] then
            Error("odd-primary obstruction in the role kernel");
        fi;
        Print("degree ",d,", role kernel abelianization [3,3]\n");
    fi;
    if c^2 <> a^2*w[1]^-1 or a^c <> w[2]^-1*a^-1 or
        c^2 <> b*w[2]^-1*b or b^c <> b^-1*w[1]^-1 then
        Error("projection onto the first or second transport");
    fi;
    return [a,b,w[1],w[2]];
end;;

first := CheckPage([3,1,4,2,0], [4,0,3,2,1], 5);;
second := CheckPage([4,2,1,0,3], [3,4,0,1,2], 3);;
largerFirst := CheckPage([3,1,4,2,0,6,5], [6,0,3,2,1,4,5], 0);;
largerSecond := CheckPage([4,5,1,0,3,2,6], [3,4,0,5,2,6,1], 1);;
nine := CheckPage([4,7,1,0,3,2,8,5,6], [3,4,0,5,2,6,7,8,1], 7);;
if first{[3,4]} <> second{[3,4]} or Size(Group(first{[3,4]})) <> 60 or
    largerFirst{[3,4]} <> largerSecond{[3,4]} or
    List(largerFirst, p -> DeleteLastSites(p,5)) <> first or
    List(largerSecond, p -> DeleteLastSites(p,5)) <> second or
    List(nine, p -> DeleteLastSites(p,7)) <> largerSecond then
    Error("registration or deletion");
fi;
Print("Shared pages, marked deletions and direct-product identifications verified.\n");
QUIT;
