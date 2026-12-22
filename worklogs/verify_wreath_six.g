# GAP acts on the right. A block in this script has number j+1 for symbol j.
SixA := (1,2,3,4)(5,6,7)(8,9,10)(11,12);;
SixB := (1,7)(2,8,12,6)(3,10)(4,5,11,9);;
SixC := (1,5)(2,10)(3,11)(4,12)(6,9)(7,8);;
SixH := Group(SixA,SixB);;
Assert(0, Size(SixH)=1152);
Assert(0, Group(SixA,SixB,SixC)=AlternatingGroup(12));
SixCross := Set(Orbit(SixH,[1,7],OnSets));;
SixLeft := [1,2,3,4,11,12];;
SixRight := [5,6,7,8,9,10];;
Assert(0, SixCross=Set(List(Cartesian(SixLeft,SixRight),Set)));
Assert(0, 8^(SixB^2*SixA)=7);
Print("Quotient images of orders 1152 and 12!/2, and all 36 cross pairs verified.\n");

CheckPaddedSix := function(n,baseT,baseF,baseS)
    local m,t,f,s,u,v,w,g,e,tau,pad,pair,block,slot,read,a,b,cp,
        transports,i,h,all,rootgroup,big,loop,lift,shift,inds,
        projected,leftstep,isolated;
    t := baseT; f := baseF; s := baseS;
    Assert(0, t^6=() and s^2=f*s*t);
    Assert(0, IsTransitive(Group(t,f),[1..n]));
    pad := (n+1,n+2,n+3,n+4,n+5);
    t := t*pad; s := s*pad;
    m := n+5;
    if SignPerm(t)=-1 then
        pair := (m+1,m+2);
        t := t*pair; s := s*pair;
        m := m+2;
    fi;
    if SignPerm(f)=-1 then
        pair := (m+1,m+2);
        f := f*pair; s := s*pair;
        m := m+2;
    fi;
    while GcdInt(m,6)<>1 do m := m+1; od;
    Assert(0, s^2=f*s*t and t^6=pad);
    Assert(0, SignPerm(t)=1 and SignPerm(f)=1 and SignPerm(s)=1);
    inds := [1..m];
    tau := PermList(Concatenation([2..m],[1]));
    e := t*f^-1;
    Assert(0, Length(Cycles(f^-1,inds))+Length(Cycles(tau*f,inds))=m+1);
    Assert(0, Length(Cycles(e,inds))+Length(Cycles(tau*e^-1,inds))=m+1);
    Assert(0, Group(tau,pad)=AlternatingGroup(m));

    slot := function(j,k) return (j-1)*m+k; end;
    block := j->[(j-1)*m+1..j*m];
    read := function(p,j)
        Assert(0, OnSets(block(j),p)=block(j));
        return PermList(List(inds,k->slot(j,k)^p-(j-1)*m));
    end;
    lift := function(roles,moves)
        return PermList(Concatenation(List([1..12],
            j->List(inds,k->slot(j^roles,k^moves[j])))));
    end;
    shift := function(roles,p)
        return lift((),List([1..12],function(j)
            if j in roles then return p; else return (); fi;
        end));
    end;
    transports := List([1..12],j->());
    transports[4] := tau;
    a := lift(SixA,transports);
    transports[4] := (); transports[7] := tau;
    b := lift(SixB,transports);
    u := s*t; v := u*t; g := t^-1*u; w := g^-1;
    Assert(0, u*g*v^-1=f);
    transports := [u,v,w,w,u^-1,g,t,t^-1,g^-1,v^-1,w^-1,w^-1];
    cp := lift(SixC,transports);
    Assert(0, cp^2=());
    Assert(0, Length(Cycles(a*b^-1,[1..12*m]))=6*m);
    Assert(0, Length(Cycles(a*cp,[1..12*m]))=3*m+1);
    Assert(0, Length(Cycles(b*cp,[1..12*m]))=3*m+1);

    h := Group(a,b);
    Assert(0, a^12=shift([1..4],tau^3));
    Assert(0, b^4=shift([1,7],tau^2));
    Assert(0, Set(Orbit(h,b^4,OnPoints))=
              Set(List(SixCross,edge->shift(edge,tau^2))));
    Assert(0, Size(h)=1152*m^12);
    for i in [1..12] do
        Assert(0, shift([i],tau) in h);
    od;
    loop := cp*b^2*a;
    Assert(0, read(loop,7)=t);
    leftstep := shift([7],tau);
    projected := Group(tau,read(loop^6,7));
    Assert(0, projected=AlternatingGroup(m));
    isolated := Group(List([0..4],i->leftstep^(loop^(6*i))));
    Assert(0, Size(isolated)=Factorial(m)/2);
    Assert(0, ForAll(GeneratorsOfGroup(isolated),
                     p->IsSubset(block(7),MovedPoints(p))));
    rootgroup := Group(a,b,cp);
    big := (Factorial(m)/2)^12*(Factorial(12)/2);
    Assert(0, Size(rootgroup)=big);
    Print("m = ",m,", original size ",n,
          ", verified 1152*m^12 and (m!/2)^12*(12!/2).\n");
end;;

CheckPaddedSix(1,(),(),());
CheckPaddedSix(2,(1,2),(),(1,2));
CheckPaddedSix(2,(),(1,2),(1,2));
CheckPaddedSix(3,(1,2,3),(),(1,2,3));
CheckPaddedSix(4,(2,4),(1,4,3,2),(1,4)(2,3));
QUIT;
