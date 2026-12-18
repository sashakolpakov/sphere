# Verify the quotient using the original two nine-phase words.
f := FreeGroup("lambda", "sigma");;
l := f.1;; s := f.2;;
p := s*l;; q := l*s^2*l^2*s^2;;
g := f/[q,p^3];;
if Size(g) <> 24 then Error("universal quotient"); fi;
colour := GroupHomomorphismByImages(g, Group((1,2,3)),
    GeneratorsOfGroup(g), [(1,2,3), ()]);;
if colour = fail or Size(Image(colour)) <> 3 then Error("colour map"); fi;
ker := Kernel(colour);;
if Size(ker) <> 8 or IsomorphismGroups(ker, QuaternionGroup(8)) = fail then
    Error("kernel of the one-triple action");
fi;
if IsomorphismGroups(g, SL(2,3)) = fail then Error("binary tetrahedral quotient"); fi;
Print("Original nine-phase quotient has order 24; the one-triple kernel is Q8.\n");
QUIT;
