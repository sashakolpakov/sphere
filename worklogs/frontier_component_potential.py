"""Exact finite checks for the weighted comparison potential of visible ports.

This is a proof checker for the stated recurrence and bookkeeping. It supplies
no bound on the signed debt caused by merging residual component pieces.
"""
from fractions import Fraction


def potential(weights):
    """Expected comparisons in weighted random-pivot quicksort."""
    result = Fraction(0)
    for i, first in enumerate(weights):
        total = first
        for j in range(i + 1, len(weights)):
            total += weights[j]
            result += Fraction(first + weights[j], total)
    return result


def check_recursion(weights):
    if not weights:
        return
    total = sum(weights)
    residual = sum((Fraction(mass, total) * (
        potential(weights[:j]) + potential(weights[j + 1:]))
        for j, mass in enumerate(weights)), Fraction(0))
    assert potential(weights) == len(weights) - 1 + residual


def components(model):
    """Map each component root to its spatially ordered visible ports."""
    result, roots = {}, [model.root]
    while roots:
        root = roots.pop()
        ports, stack = [], [root]
        while stack:
            node = stack.pop()
            if node.gap is not None:
                gap = node.gap
                ports.append((gap.lo, gap.hi, gap.hi - gap.lo + 1))
            for child in node.children:
                if child.pending:
                    ports.append((child.lo, child.hi, child.mass))
                    roots.append(child)
                else:
                    stack.append(child)
        ports.sort()
        assert all(left[1] < right[0] for left, right in zip(ports, ports[1:]))
        assert sum(port[2] for port in ports) == root.mass
        assert len(ports) == root.frontier
        result[id(root)] = ports
    return result


class ComponentAudit:
    def __init__(self):
        self.debt = Fraction(0)
        self.local_drop = Fraction(0)
        self.port_visits = 0
        self.component_visits = 0
        self.birth_frontiers = 0
        self.initial = None
        self.rows = []

    def before(self, model, target):
        current = components(model)
        self.before_potential = sum((potential([p[2] for p in ports])
                                     for ports in current.values()), Fraction(0))
        if self.initial is None:
            self.initial = self.before_potential
        self.step_drop = Fraction(0)
        self.step_ports = self.step_components = 0
        path = model.path(target)
        visited = [path[0]] + [node for node in path[1:] if node.pending]
        for root in visited:
            ports = current[id(root)]
            weights = [port[2] for port in ports]
            check_recursion(weights)
            choices = [j for j, (lo, hi, _) in enumerate(ports)
                       if lo <= target <= hi]
            assert len(choices) == 1
            j = choices[0]
            self.step_drop += (potential(weights) - potential(weights[:j])
                               - potential(weights[j + 1:]))
            self.step_ports += len(ports)
            self.step_components += 1

    def after(self, model, selected_slots):
        current = components(model)
        after_potential = sum((potential([p[2] for p in ports])
                               for ports in current.values()), Fraction(0))
        delta = after_potential - self.before_potential + self.step_drop
        frontiers = [node.frontier for node in model.last_births]
        assert all(f <= self.step_ports + selected_slots + 2 for f in frontiers)
        self.birth_frontiers += sum(frontiers)
        self.debt += delta
        self.local_drop += self.step_drop
        self.port_visits += self.step_ports
        self.component_visits += self.step_components
        assert self.debt == after_potential - self.initial + self.local_drop
        self.rows.append(dict(ports=self.step_ports, components=self.step_components,
                              delta=str(delta), birth_frontiers=sum(frontiers)))
        self.final = after_potential

    def report(self, selected_slots, count):
        assert self.component_visits <= selected_slots + count
        assert self.birth_frontiers <= 3 * (self.port_visits + selected_slots + 2 * count)
        assert self.initial == self.final == 0
        return dict(debt=str(self.debt), local_drop=str(self.local_drop),
                    port_visits=self.port_visits,
                    component_visits=self.component_visits,
                    birth_frontiers=self.birth_frontiers, rows=self.rows)
