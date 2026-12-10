"""Measure the ordered-tree write strategy on uniformly shuffled equal blocks."""

import argparse
import json
import random
from dataclasses import dataclass


@dataclass(slots=True)
class Node:
    first_round: int
    children: list["Node"] | None


def branch(children):
    return Node(min(child.first_round for child in children), children)


def round_counts(labels):
    """Return (marked leaves, one-child visits, branching visits) by round."""
    if not labels or not all(isinstance(label, int) and label >= 0 for label in labels):
        raise ValueError("labels must be nonnegative integers")
    rounds = sorted(set(labels))
    root = branch([Node(label, None) for label in labels])
    stats = []
    for current in rounds:
        marked = unary = branching = 0
        next_children = []
        stack = [("visit", root)]
        while stack:
            action, node = stack.pop()
            if action == "keep":
                next_children.append(node)
                continue
            if node.children is None:
                assert node.first_round == current
                marked += 1
                continue
            children = node.children
            active = sum(child.first_round == current for child in children)
            assert active > 0
            if active == 1:
                unary += 1
            else:
                branching += 1
            if node is root:
                # The root has no incoming edge separating its first and last gap.
                start = next(i for i, child in enumerate(children)
                             if child.first_round == current)
                children = children[start:] + children[:start]
            gap = []
            contour = []
            for child in children:
                if child.first_round > current:
                    gap.append(child)
                    continue
                if gap:
                    contour.append(("keep", branch(gap)))
                    gap = []
                contour.append(("visit", child))
            if gap:
                contour.append(("keep", branch(gap)))
            stack.extend(reversed(contour))
        stats.append((marked, unary, branching))
        if next_children:
            root = branch(next_children)
    return stats


def sample(blocks, block_size, seed):
    labels = list(range(blocks)) * block_size
    random.Random(seed).shuffle(labels)
    stats = round_counts(labels)
    sites = len(labels)
    marked, unary, branching = map(sum, zip(*stats))
    assert marked == sites and branching <= sites - blocks
    return dict(blocks=blocks, block_size=block_size, sites=sites, seed=seed,
                unary=unary, branching=branching,
                tetrahedra=12*sites-2*blocks+2*(unary+branching))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blocks", type=int, nargs="+", required=True)
    parser.add_argument("--block-size", type=int, default=128)
    parser.add_argument("--seeds", type=int, nargs="+", default=[1])
    args = parser.parse_args()
    if min(args.blocks) <= 0 or args.block_size <= 0:
        parser.error("block counts and sizes must be positive")
    for blocks in args.blocks:
        for seed in args.seeds:
            print(json.dumps(sample(blocks, args.block_size, seed)))
