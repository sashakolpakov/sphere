"""Check the rank bounds, the mixed page-cap inverse and the exact height inventory."""

from collections import Counter, deque
from itertools import permutations


def colour_pages(perm):
    by_endpoint = {}
    for source, target in enumerate(perm):
        a, b = sorted((2 * source, 2 * target + 1))
        by_endpoint[a] = by_endpoint[b] = (a, b)
    waiting = []
    edges = {"stack": [], "queue": []}
    limits = {}
    heights = [0]
    for i in range(2 * len(perm)):
        edge = by_endpoint[i]
        if i == edge[0]:
            waiting.append(edge)
        else:
            index = waiting.index(edge)
            oldest, newest = index + 1, len(waiting) - index
            edges["stack" if newest <= oldest else "queue"].append(edge)
            limits[edge] = min(oldest, newest)
            waiting.pop(index)
        if i % 2:
            assert len(waiting) % 2 == 0
            heights.append(len(waiting) // 2)

    layout = [None] * len(by_endpoint)
    for kind, group in edges.items():
        pages = {}
        for edge in sorted(group, reverse=kind == "stack"):
            a, b = edge
            forbidden = set()
            for (c, d), page in pages.items():
                if (a < c < b < d if kind == "stack" else c < a < b < d):
                    forbidden.add(page)
            page = 1
            while page in forbidden:
                page += 1
            assert page <= limits[edge]
            pages[edge] = page
            layout[a] = (kind, page, True)
            layout[b] = (kind, page, False)
    return tuple(heights), layout


def cap_decode(layout):
    # Follow each colour packet in original relative order. After the queue
    # reversal its nested cap pairs first opener with first closer.
    packets = {}
    for index, (kind, colour, opens) in enumerate(layout):
        packets.setdefault((kind, colour), []).append((index, opens))
    perm = [None] * (len(layout) // 2)
    for (kind, _), packet in packets.items():
        waiting = deque()
        for position, opens in packet:
            if opens:
                waiting.append(position)
            else:
                earlier = waiting.pop() if kind == "stack" else waiting.popleft()
                source, target = (earlier, position) if earlier % 2 == 0 else (position, earlier)
                assert source % 2 == 0 and target % 2 == 1
                perm[source // 2] = target // 2
        assert not waiting
    return tuple(perm)


def history_count(heights):
    count = 1
    for old, new in zip(heights, heights[1:]):
        if new == old:
            count *= 1 + 2 * old
        elif new < old:
            assert new == old - 1
            count *= old ** 2
        else:
            assert new == old + 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    total = 0
    for size in range(1, 9):
        bins = Counter()
        for perm in permutations(range(size)):
            heights, layout = colour_pages(perm)
            assert cap_decode(layout) == perm
            bins[heights] += 1
            total += 1
        assert all(count == history_count(heights) for heights, count in bins.items())
    print(f"{total} page-cap decodings and all height-path counts through eight sites passed.")
