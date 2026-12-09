f:=FreeGroup(7);;
q:=f/[f.5*f.4*f.4*f.4*f.2^-1*f.1*f.1,f.5^-1*f.3*f.3*f.3*f.1^-1*f.2*f.2,f.3^-1*f.3^-1*f.1^-1*f.5*f.7,f.4^-1*f.4^-1*f.2^-1*f.5^-1*f.6,f.6*f.1*f.3^-1*f.6*f.5*f.2^-1,f.7*f.2*f.4^-1*f.7*f.5^-1*f.1^-1,f.6*f.6,f.7*f.7];;
c:=CyclicGroup(7);; z:=GeneratorsOfGroup(c)[1];;
h:=GroupHomomorphismByImages(q,c,GeneratorsOfGroup(q),[z^4,z^3,z^2,z^5,z,One(c),One(c)]);;
Print("homomorphism=",h<>fail,"\n");
s:=SimplifiedFpGroup(q);; Print("30-group: ",s," relators=",RelatorsOfFpGroup(s),"\n");
r:=Kernel(h);; p:=Image(IsomorphismFpGroup(r));;
s:=SimplifiedFpGroup(p);; Print("210-group: ",Length(GeneratorsOfGroup(s))," generators; ",Length(RelatorsOfFpGroup(s))," relators; lengths=",List(RelatorsOfFpGroup(s),Length),"\n");
QUIT;
