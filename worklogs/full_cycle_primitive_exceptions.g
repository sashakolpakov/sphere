# Named primitive pages in proper full-cycle overgroups, filtered for odd group.
SpherePrimitiveExceptions := function(v, n)
    local domain, delta, needOdd, moduli, respects, models, root, q, d, degree,
          h, cls, rep, source, k, c, idx, over, tested, bad, y, i;
    domain := [1..n];
    delta := PermList(Concatenation([2..n],[1]));
    needOdd := SignPerm(delta)=1 and SignPerm(v)=1;
    respects := function(y,d)
        return ForAll(domain,i->((i^y-1) mod d)=((((i-1) mod d+1)^y-1) mod d));
    end;
    moduli := Filtered(DivisorsInt(n),d->d>1 and d<n and respects(v,d));
    models := [];
    if IsPrimeInt(n) then
        root := PrimitiveRootMod(n);
        Add(models,Group(delta,PermList(List([0..n-1],i->1+((root*i) mod n)))));
    fi;
    for q in [2..n-1] do
        if IsPrimePowerInt(q) then
            d := 2; degree := q+1;
            while degree<n do degree := q*degree+1; d := d+1; od;
            if degree=n then Add(models,PGammaL(d,q)); fi;
        fi;
    od;
    if n=11 then
        Append(models,Filtered(AllPrimitiveGroups(DegreeOperation,11),h->Size(h) in [660,7920]));
    elif n=23 then Add(models,MathieuGroup(23)); fi;
    tested := []; bad := [];
    for h in models do
        if 2*Size(h)>=Factorial(n) then continue; fi;
        for cls in ConjugacyClasses(h) do
            rep := Representative(cls);
            if Order(rep)<>n then continue; fi;
            source := Cycle(rep,1);
            if Length(source)<>n then continue; fi;
            for k in [0..n-1] do
                idx := [];
                for i in domain do idx[source[i]] := 1+((i-1+k) mod n); od;
                c := PermList(idx);
                over := h^c;
                if not v in over or over in tested then continue; fi;
                Add(tested,over);
                for y in over do
                    if (not needOdd or SignPerm(y)=-1)
                       and Length(Cycles(y,domain))+Length(Cycles(y^-1*delta,domain))=n+1
                       and not ForAny(moduli,d->respects(y,d)) then
                        AddSet(bad,y);
                    fi;
                od;
            od;
        od;
    od;
    return Length(bad);
end;
