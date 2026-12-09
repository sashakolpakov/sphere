"""Decide and count connected completions of prescribed planar vertex links."""
import argparse
from collections import defaultdict
import json
import sys

from dessin_census import bipyramid, cusp_cycles, rotate
from link_obstructions import fits_tetrahedra


def pairing_options(cycles, dart_count):
    """Return the choices of a step in a = u b^-1 and the options at each cusp."""
    successor = [{} for _ in range(dart_count)]
    incident = [[] for _ in cycles]
    masks = []
    bins = defaultdict(list)
    for i, cycle in enumerate(cycles):
        bins[len(cycle)].append(i)
    for width, group in bins.items():
        for k, i in enumerate(group):
            for j in group[k+1:]:
                for shift in range(width):
                    paired = {}
                    for r, x in enumerate(cycles[i]):
                        y = cycles[j][(shift-r) % width]
                        paired[x], paired[y] = y, x
                    if not fits_tetrahedra(paired):
                        continue
                    option = len(masks)
                    masks.append((1 << i) | (1 << j))
                    incident[i].append(option)
                    incident[j].append(option)
                    for x, y in paired.items():
                        successor[rotate(x, 1)][y] = option
    return successor, incident, masks


def cubic_clauses(successor, masks):
    """Each two-step path x -> y -> z forces the step z -> x."""
    for x, first_steps in enumerate(successor):
        for y, first in first_steps.items():
            for z, second in successor[y].items():
                if first != second and masks[first] & masks[second]:
                    continue
                third = successor[z].get(x)
                if third in (first, second):
                    continue
                if third is not None and masks[third] & (masks[first] | masks[second]):
                    third = None
                yield min(first, second), max(first, second), third


def modular_components(t, cycles):
    component_of = [-1] * len(t)
    sizes = []
    for start in range(len(t)):
        if component_of[start] != -1:
            continue
        component_of[start] = len(sizes)
        found = [start]
        for x in found:
            for y in (rotate(x, 1), t[x]):
                if component_of[y] == -1:
                    component_of[y] = len(sizes)
                    found.append(y)
        sizes.append(len(found))
    cusp_counts = [0] * len(sizes)
    for cycle in cycles:
        cusp_counts[component_of[cycle[0]]] += 1
    if any(6 * cusps - size != 12 for size, cusps in zip(sizes, cusp_counts)):
        raise ValueError("Every vertex link must have genus zero.")
    return len(sizes), [component_of[cycle[0]] for cycle in cycles]


def require_connected(solver, variables, masks, component_count, component_of_cusp):
    """Enforce connectivity on the graph of modular components."""
    from z3 import And, Bool, BoolVal, Or

    if component_count == 1:
        return
    crossings = defaultdict(list)
    for i, mask in enumerate(masks):
        first = mask & -mask
        u = component_of_cusp[first.bit_length() - 1]
        v = component_of_cusp[(mask ^ first).bit_length() - 1]
        if u != v:
            crossings[min(u, v), max(u, v)].append(variables[i])
    neighbors = [[] for _ in range(component_count)]
    for (u, v), options in crossings.items():
        across = Bool(f"cross_{u}_{v}")
        solver.add(across == Or(options))
        neighbors[u].append((v, across))
        neighbors[v].append((u, across))
    reached = [BoolVal(v == 0) for v in range(component_count)]
    for layer in range(1, component_count):
        later = [Bool(f"reach_{layer}_{v}") for v in range(component_count)]
        for v in range(component_count):
            next_steps = [And(reached[u], across) for u, across in neighbors[v]]
            solver.add(later[v] == Or([reached[v], *next_steps]))
        reached = later
    solver.add(And(reached))


def completion_models(t):
    """Yield every admissible involution u on these labelled link darts."""
    from z3 import Bool, Not, Or, PbEq, Solver, is_true, sat, unsat

    if not t or len(t) % 12 or sorted(t) != list(range(len(t))):
        raise ValueError("Expected one matching permutation on 12N darts.")
    if any(t[x] == x or t[t[x]] != x for x in range(len(t))):
        raise ValueError("The side-pairing permutation must be a fixed-point-free involution.")
    cycles = cusp_cycles(t)
    component_count, components = modular_components(t, cycles)

    successor, incident, masks = pairing_options(cycles, len(t))
    if any(not options for options in incident):
        return
    variables = [Bool(f"pair_{i}") for i in range(len(masks))]
    solver = Solver()
    for options in incident:
        solver.add(PbEq([(variables[i], 1) for i in options], 1))
    require_connected(solver, variables, masks, component_count, components)
    for first, second, third in set(cubic_clauses(successor, masks)):
        literals = [Not(variables[first])]
        if second != first:
            literals.append(Not(variables[second]))
        if third is not None:
            literals.append(variables[third])
        solver.add(Or(literals))

    status = solver.check()
    while status == sat:
        model = solver.model()
        active = {i for i, var in enumerate(variables) if is_true(model.eval(var))}
        u = tuple(next(y for y, i in successor[rotate(x, 1)].items() if i in active)
                  for x in range(len(t)))
        yield u
        # All models choose exactly half as many options as there are cusps.
        solver.add(Or([Not(variables[i]) for i in sorted(active)]))
        status = solver.check()
    if status != unsat:
        raise RuntimeError(f"Solver returned {status}: {solver.reason_unknown()}")


def count(t):
    def rooted_code(u, root):
        order, label = [root], {root: 0}
        code = []
        for x in order:
            for y in (rotate(x, 1), t[x], u[x]):
                if y not in label:
                    label[y] = len(order)
                    order.append(y)
                code.append(label[y])
        return tuple(code)

    outputs = set()
    fixed = 0
    for u in completion_models(t):
        fixed += 1
        outputs.add(min(rooted_code(u, root) for root in range(len(t))))
    return fixed, len(outputs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bipyramid", type=int, help="Use the bipyramid on this many equatorial vertices.")
    parser.add_argument("--count", action="store_true", help="Count realizations on the labelled link and oriented isomorphism classes.")
    args = parser.parse_args()
    t = (bipyramid(args.bipyramid) if args.bipyramid is not None
         else tuple(json.load(sys.stdin)))
    if args.count:
        fixed, oriented = count(t)
        print(json.dumps({"fixed_darts": fixed, "oriented_classes": oriented}))
    else:
        u = next(completion_models(t), None)
        print(json.dumps({"extends": u is not None, "involution": u}))
