"""Recover a concealed matching from signed conjugacy corner germs."""

from collections import deque
from random import Random


class Table:
    def __init__(self, rng, n, empty=False):
        self.n = n
        poles = rng.sample(range(2*n), 2*n)
        self.partner = {poles[i]: poles[i ^ 1] for i in range(2*n)}
        self.dots = [[] for _ in poles]
        self.at = []
        self.next = {}
        self.twin = {}
        self.ends = set()
        edges = [(i,rng.randrange(i)) for i in range(1,n)]
        edges += [(rng.randrange(n),rng.randrange(n)) for _ in range(2*n)]
        for u,v in edges:
            source = 2*u+rng.randrange(2)
            target = 2*v+rng.randrange(2)
            word = [2*rng.randrange(n)+rng.randrange(2)
                    for _ in range(0 if empty else rng.randrange(7))]
            paths = []
            for side in (0,1):
                current = poles[source ^ side]
                path = []
                for i in word:
                    path.append(self.edge(current, poles[i]))
                    current = poles[i ^ 1]
                path.append(self.edge(current, poles[target ^ side]))
                self.ends.update((path[0], path[-1] ^ 1))
                for left, right in zip(path,path[1:]):
                    self.join(left ^ 1,right)
                paths.append(path)
            for x,y in zip(*paths):
                self.twin[x] = y
                self.twin[y] = x
                self.twin[x^1] = y^1
                self.twin[y^1] = x^1
            self.join(paths[0][0],paths[1][0])
            self.join(paths[0][-1]^1,paths[1][-1]^1)
        assert all(self.at[self.next[g]] == self.partner[p] for g,p in enumerate(self.at))

    def edge(self, p, q):
        germ = len(self.at)
        self.at.extend((p,q))
        self.dots[p].append(germ)
        self.dots[q].append(germ^1)
        return germ

    def join(self, a, b):
        self.next[a] = b
        self.next[b] = a


def check(table):
    paired = {}
    seeds = guesses = 0

    def install(p,q):
        assert table.partner[p] == q
        paired[p] = q
        paired[q] = p

    def trace(germ):
        for _ in range(len(table.at)):
            arrival = germ^1
            if arrival in table.ends:
                return True,arrival
            if table.at[arrival] not in paired:
                return False,arrival
            germ = table.next[arrival]
        raise AssertionError('A designated path did not end')

    for p in sorted(range(2*table.n), key=lambda v: -len(table.dots[v])):
        if p in paired:
            continue
        queue = deque([p])
        back = {p: None}
        blocked = []
        root = None
        while queue and root is None:
            here = queue.popleft()
            if here in paired:
                root = here
                break
            for germ in table.dots[here]:
                if germ not in table.ends:
                    continue
                complete,arrival = trace(germ)
                if not complete:
                    blocked.append((here,arrival))
                    continue
                other = table.at[arrival]
                if other not in back:
                    back[other] = (here,arrival)
                    queue.append(other)
        if root is None and blocked:
            root,arrival = blocked[0]
            # The encoder transmits this cyclic germ index, not its mate's name.
            twin = table.twin[arrival]
            assert len(table.dots[table.at[twin]]) <= len(table.dots[p])
            assert table.at[twin] == table.at[arrival]
            complete,end = trace(twin)
            assert complete
            install(root,table.at[end])
            guesses += 1
        elif root is None:
            root = p
            install(p,table.partner[p])
            seeds += 1
        while back[root] is not None:
            parent,arrival = back[root]
            complete,end = trace(table.next[arrival])
            assert complete
            install(parent,table.at[end])
            root = parent
    assert paired == table.partner and seeds <= 2
    return guesses,seeds


def main():
    rng = Random(5566)
    guesses = seeds = 0
    for n in range(2,43):
        for trial in range(4):
            g,s = check(Table(rng,n,empty=(trial == 3)))
            guesses += g
            seeds += s
    assert guesses and seeds
    print(f'Recovered all poles in 164 mixed-sign connected arrays using {guesses} '
          f'bounded-germ guesses and {seeds} complete-component seeds in total.')


if __name__ == '__main__':
    main()
