"""Check synchronized retirement masks and recover all edges from Ferrers cuts."""

from random import Random

from verify_whole_register_owner_shear import decode, joined_graph


class BatchedChoices:
    def __init__(self, height, width, batch, seed):
        self.keys = (
            (t, group, row // batch, word)
            for t in range(1, height)
            for group in range(1 << (height - t - 1))
            for row in range(width)
            for word in range(1 << t)
        )
        self.saved = {}
        self.random = Random(seed)

    def choice(self, clean):
        key = next(self.keys)
        if key not in self.saved:
            self.saved[key] = (tuple(clean), self.random.choice(clean))
        old_clean, selected = self.saved[key]
        assert tuple(clean) == old_clean
        return selected


def fragments(width, batch, start):
    block, position = divmod(start, batch)
    yield block, range(position, batch)
    if position:
        yield (block + 1) % (width // batch), range(position)


def check_history(height, width, batch, seed):
    chooser = BatchedChoices(height, width, batch, seed)
    all_edges, choices = joined_graph(height, width, chooser)
    assert next(chooser.keys, None) is None
    archive = {edge for edge in all_edges if edge[0][0] ^ edge[1][0] < 1 << (height - 1)}
    assert decode(archive, height, width) == choices
    fibres = {}
    for first, last in archive:
        even, odd = (last, first) if first[0].bit_count() % 2 else (first, last)
        row = (odd[2] - even[2]) % width
        coarse_key = (even[:2], odd[:2], row // batch)
        assert fibres.setdefault(coarse_key, even[2]) == even[2]
    generated = set()
    for (even, odd, q), rank in fibres.items():
        start = (rank + batch * q) % width
        for block, positions in fragments(width, batch, start):
            for position in positions:
                edge = tuple(sorted(((*even, rank), (*odd, batch * block + position))))
                assert edge not in generated
                generated.add(edge)
    assert generated == archive
    return len(archive)


if __name__ == '__main__':
    for width in range(1, 75):
        for batch in range(1, width + 1):
            if width % batch:
                continue
            for start in range(width):
                supplied = [batch * block + pos for block, positions in fragments(width, batch, start) for pos in positions]
                assert supplied == [(start + i) % width for i in range(batch)]
    schedules = total_edges = 0
    for height, width in [(2, 16), (3, 24), (4, 32), (5, 40)]:
        for batch in range(1, width + 1):
            if width % batch:
                continue
            for seed in (14, 77):
                total_edges += check_history(height, width, batch, seed)
                schedules += 1
    print(f'{schedules} synchronized schedules, {total_edges} archived edges recovered from interval gates.')
