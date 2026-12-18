# GAP uses right actions. The word lists give chronological free-generator steps.
CheckTernaryExtension := function(rows)
    local n, sigma, p, lambda, q, target, free, edge, relators, start, step,
          word, x, relator, group, degree, actions, destinations, expected;
    degree := 15;
    sigma := PermList(List([0..degree-1], n ->
        3*rows[(n mod 3)+1][QuoInt(n,3)+1] + (n mod 3)+1));
    p := PermList(List([0..degree-1], n -> 3*QuoInt(n,3) + ((n+1) mod 3)+1));
    lambda := p*sigma^-1;
    expected := [[0,1,2,3,4], [1,0,3,2,4], [0,2,1,4,3]];
    q := PermList(List([0..degree-1], n ->
        3*expected[(n mod 3)+1][QuoInt(n,3)+1] + (n mod 3)+1));
    if Length(Cycle(p*q,1)) <> degree then Error("visible clock"); fi;
    actions := [lambda,sigma];
    destinations := [p,q];
    free := FreeGroup(2*degree);
    edge := GeneratorsOfGroup(free);
    relators := [];
    for word in [[1,2],[2,2,1,1,2,2,1]] do
        target := Remove(destinations,1);
        for start in [1..degree] do
            relator := One(free);
            x := start;
            for step in word do
                relator := relator * edge[degree*(step-1)+x];
                x := x ^ actions[step];
            od;
            if x <> start^target then Error("visible return"); fi;
            Add(relators, relator);
        od;
    od;
    group := Image(IsomorphismSimplifiedFpGroup(free/relators));
    if Size(group) <> 40 or IsomorphismGroups(Image(IsomorphismPermGroup(group)),
        DirectProduct(QuaternionGroup(8),CyclicGroup(5))) = fail then
        Error("filled quotient");
    fi;
end;;
CheckTernaryExtension([[3,2,0,1,4], [4,2,3,0,1], [4,1,0,2,3]]);
CheckTernaryExtension([[2,1,3,4,0], [4,3,2,1,0], [3,2,0,1,4]]);
CheckTernaryExtension([[4,1,0,2,3], [1,3,0,4,2], [1,4,2,0,3]]);
CheckTernaryExtension([[4,1,0,2,3], [0,2,1,4,3], [2,3,1,0,4]]);
Print("All four extensions of the same visible action have filled group Q8 x C5.\n");
QUIT;
