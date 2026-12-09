# Run with gap -q -b worklogs/verify_three_hamilton_returns.g
# Sheet labels are 1-based here and role indices remain 0-based.
CheckLift := function(degree, payload, seed)
    local cycle, swap, steps, transports, rows, colour, role, sheet,
          index, destination, actionU, actionV, roleWord, actualSigns,
          sizeExpected, actual, anchorPower;
    cycle := PermList(Concatenation([2..degree], [1]));
    swap := (1,2);
    steps := [0, 1, 2];
    transports := List([1..3], c -> List([0..12], r -> ()));
    transports[1][1] := cycle;
    transports[2][1] := cycle^2;
    transports[3][2] := payload;
    transports[3][4] := payload^-1;
    transports[3][6] := seed;
    transports[3][8] := seed^-1;
    transports[3][10] := swap;
    transports[3][12] := swap;
    rows := [];
    for colour in [1..3] do
        rows[colour] := [];
        for role in [0..12] do
            for sheet in [1..degree] do
                index := degree * role + sheet;
                destination := (role + steps[colour]) mod 13;
                rows[colour][index] := degree * destination
                    + sheet^transports[colour][role+1];
            od;
        od;
        rows[colour] := PermList(rows[colour]);
    od;
    actionU := rows[2] * rows[1]^-1;
    actionV := rows[3] * rows[1]^-1;
    if not ForAll([actionU, actionV, actionV*actionU^-1],
        g -> Length(Orbit(Group(g), 1)) = 13*degree) then
        Error("a two-colour return fails to be Hamiltonian");
    fi;
    anchorPower := actionU^13;
    if not ForAll([1..13*degree],
        i -> i^anchorPower = degree*QuoInt(i-1, degree) + (i mod degree)+1)
        then Error("the anchor return differs from the diagonal shift");
    fi;
    roleWord := actionV * actionU^-2;
    actualSigns := List([0..12], role -> SignPerm(PermList(
        List([1..degree], s -> (degree*role+s)^roleWord - degree*role))));
    if actualSigns <> List(transports[3], SignPerm) then
        Error("role signs disagree");
    fi;
    actual := Size(Group(actionU, actionV));
    sizeExpected := 13 * Factorial(degree)^13 / 2;
    if actual <> sizeExpected then Error("monodromy order disagrees"); fi;
    return [actionU, actionV];
end;

degree := 9;;
seed := (1,4)(2,8)(3,9)(6,7);;
payloads := [(), (1,2), (1,2,3), (1,5)(2,6), (1,2,3,4)];;
pairs := List(payloads, p -> CheckLift(degree, p, seed));;
anchor := pairs[1][1];;
for i in [1..Length(pairs)] do
    for j in [i+1..Length(pairs)] do
        if ForAny([0..13*degree-1], a ->
            pairs[i][2]^(anchor^a) = pairs[j][2]) then
            Error("two inputs have isomorphic named actions");
        fi;
    od;
od;
Print("Passed Hamilton returns, signs, full monodromy orders and ",
      "pairwise inequivalence for ", Length(pairs), " inputs on ",
      13*degree, " sheets.\n");
QUIT;
