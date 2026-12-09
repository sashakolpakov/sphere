"""Full far-star tree, with private hubs represented as vertices.

This is an abstract unit-length model, not a sphere recognition certificate.
It separates birth-child masses from visits; native geometry is checked by
one_sided_hub_refunds.py.
"""
from collections import Counter
from random import Random

from forward_tree_model import Model, Node


class FarStar(Model):
    def __init__(self, count):
        super().__init__(count)
        self.hub_cohorts = {}
        self.hub_hits = {}
        self.slot_successor = {}
        self.slot_chain = {}
        self.chain_lengths = Counter()
        self.chain_minima = {}
        self.visited_chain_packets = {}
        self.birth_pivots = []

    def write(self, target):
        path = self.path(target)
        self.last_right_transfers = self.last_residual_transfers = 0
        predecessors = {}
        for node in path:
            if node.name[0] != 'hub':
                continue
            birth = node.name[1]
            cohorts, hit = self.hub_cohorts[birth], self.hub_hits[birth]
            def slot(key):
                found = [j for j, (lo, hi) in enumerate(cohorts) if lo <= key <= hi]
                assert len(found) == 1
                return found[0]
            current = slot(target)
            greater = [slot(c.lo) for c in node.children if c.lo > target]
            if greater:
                assert current not in hit
                assert current+1 < len(cohorts)
                predecessors[id(node)] = birth, current+1
                if any(j not in hit for j in greater):
                    self.last_right_transfers += 1
                else:
                    assert len(greater) == 1
                    self.last_residual_transfers += 1
            hit.add(current)
        terminal = self._split_gap(target)
        copies = [[Node(v.name, v.token) for v in path] for _ in range(2)]
        for bank in copies:
            for old, new in zip(path, bank):
                new.incoming_slot = getattr(old, 'incoming_slot', None)
        for j in reversed(range(len(path))):
            old = path[j]
            next_node = path[j+1] if j+1 < len(path) else None
            for child in old.children:
                if child is not next_node:
                    copies[self._bank(child.lo, child.hi, target)][j].attach(child)
            payloads = terminal if next_node is None else ([old.gap] if old.gap else [])
            for gap in payloads:
                bank = self._bank(gap.lo, gap.hi, target)
                assert copies[bank][j].gap is None
                copies[bank][j].gap = gap
            if next_node is not None and copies[0][j+1].mass:
                copies[0][j].attach(copies[0][j+1])
            for bank in (0, 1):
                copies[bank][j].refresh()

        hub = Node(('hub', self.stage), ('hub', self.stage))
        for j in reversed(range(len(path))):
            v = copies[1][j]
            if v.mass:
                slot_id = self.stage, len(hub.children)
                if path[j].name[0] == 'hub':
                    old_slot = predecessors[id(path[j])]
                    assert old_slot not in self.slot_successor
                    assert v.lo == self.hub_cohorts[old_slot[0]][old_slot[1]][0]
                    assert self.birth_pivots[old_slot[0]] < target < v.lo
                    self.slot_successor[old_slot] = slot_id
                    root = self.slot_chain[old_slot]
                else:
                    assert path[j].name[0] == 'b'
                    root = slot_id
                    self.chain_minima[root] = v.lo
                self.slot_chain[slot_id] = root
                self.chain_lengths[root] += 1
                v.incoming_slot = slot_id
                hub.attach(v)
        hub.refresh()
        self.last_child_masses = [v.mass for v in hub.children]
        self.hub_cohorts[self.stage] = [(v.lo, v.hi) for v in hub.children]
        self.hub_hits[self.stage] = set()
        self.birth_pivots.append(target)
        self.last_hub_visits = sum(v.name[0] == 'hub' for v in path)
        self.last_hub = hub
        self.last_old_path = path
        tail = hub
        for role, name in (('owner-', 'owner'), ('centre', 'centre'), ('owner+', 'owner')):
            parent = Node((name, self.stage), (role, self.stage))
            if tail.mass:
                parent.attach(tail)
            parent.refresh()
            tail = parent
        self.root = copies[0][0]
        if tail.mass:
            self.root.attach(tail)
        self.root.refresh()
        self.stage += 1
        return len(path)+1

    def audit_chains(self):
        live, nodes = Counter(), [self.root]
        while nodes:
            node = nodes.pop()
            slot = getattr(node, 'incoming_slot', None)
            if node is not self.root and slot is not None:
                live[slot] += 1
            nodes.extend(node.children)
        for root, minimum in self.chain_minima.items():
            chain = [root]
            while chain[-1] in self.slot_successor:
                chain.append(self.slot_successor[chain[-1]])
            if self.gaps[minimum] is None:
                assert all(live[s] == 0 for s in chain)
                continue
            path = self.path(minimum)
            ids = [getattr(node, 'incoming_slot', None) for node in path]
            start = ids.index(chain[-1])
            assert ids[start:start+len(chain)] == list(reversed(chain))
            assert all(live[s] == 1 for s in chain)
            for parent, child in zip(path[start:start+len(chain)-1],
                                     path[start+1:start+len(chain)]):
                assert parent.gap is None
                assert child.lo == min(c.lo for c in parent.children)

    def audit_chain_passages(self):
        """Check chronological laminarity using actual incoming slot IDs.

        Call after every write. A later passage intersecting an older visited
        packet must contain it in full. Keeping the maximal packets suffices:
        their disjointness and containment imply the assertion for all earlier
        passages, including packets already absorbed by a larger passage.
        """
        passages = {}
        for position, node in enumerate(self.last_old_path[1:], start=1):
            slot = getattr(node, 'incoming_slot', None)
            if slot is not None:
                root = self.slot_chain[slot]
                passages.setdefault(root, []).append((position, slot))
        for root, passage in passages.items():
            positions = [position for position, slot in passage]
            assert positions == list(range(positions[0], positions[-1]+1))
            current = frozenset(slot for position, slot in passage)
            assert len(current) == len(passage)
            packets = self.visited_chain_packets.setdefault(root, [])
            retained = []
            for old in packets:
                if current & old:
                    assert old <= current, (root, old, current)
                else:
                    retained.append(old)
            retained.append(current)
            self.visited_chain_packets[root] = retained


def run(count, seed):
    order = list(range(count))
    Random(seed).shuffle(order)
    model = FarStar(count)
    masses, visits, sectors, right, residual = Counter(), 0, 0, 0, 0
    for x in order:
        sectors += model.write(x)
        visits += model.last_hub_visits
        right += model.last_right_transfers
        residual += model.last_residual_transfers
        masses.update(model.last_child_masses)
        if count <= 40:
            model.audit()
            model.audit_chains()
            model.audit_chain_passages()
    return dict(n=count, seed=seed, sectors=sectors, hub_visits=visits,
                birth_slots=sum(masses.values()),
                right_transfers=right, residual_transfers=residual,
                slot_chains=len(model.chain_lengths),
                max_chain=max(model.chain_lengths.values(), default=0),
                mass_tail={str(t): sum(c for m, c in masses.items() if m >= t)
                           for t in (1, 2, 4, 8, 16, 32, 64, 128, 256) if t <= count})


if __name__ == '__main__':
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=1729)
    args = parser.parse_args()
    print(json.dumps(run(args.count, args.seed), indent=2))
