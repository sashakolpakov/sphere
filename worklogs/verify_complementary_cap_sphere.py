"""Native genus-one check of complementary polygon-cap compression bodies.

Build a disk with two alternating orientable bands, then cap its one rim.
Keep this exact triangulated middle torus.  On each side install a product
collar and actual ready fan balls.  Compress across A on the first side,
B on the second, using a cone on an annulus with its two disk caps.  The
other band freely merges the daughter caps; cone the resulting sphere.
Glue the two SOLID TORI by the identity on the protected middle triangles.

All gluings below preserve named vertices, with native Regina affine maps.
This tests actual compression-body assembly, not only its presentation.
The independently checked local tile implementation is reused unchanged.
No arbitrary-genus route-length or counting claim is tested here.

Run:
  PYTHONPATH=/tmp/tetra-regina-runtime:worklogs /opt/homebrew/bin/python3.14 \
    worklogs/verify_complementary_cap_sphere.py

The default checks rim sizes 12 and 20.  Add --large for the 41-edge rim;
exact sphere recognition for that fixture can take several minutes.
"""

import argparse
import json
from collections import defaultdict

from verify_buffered_cap_tile import (
    R, boundary_faces, check_daughter, cycle_edges, fan_ball, native, tile,
)


def fan(cycle, hub):
    return [(hub, a, b) for a, b in cycle_edges(cycle)]


def triangle_keys(triangles):
    keys = {frozenset(t) for t in triangles}
    assert len(keys) == len(triangles)
    return keys


def surface(triangles):
    """Independent native 2D assembly; edge maps are label-preserving."""
    triangulation = R.Triangulation2()
    edges = defaultdict(list)
    for i, row in enumerate(triangles):
        assert len(set(row)) == 3
        triangulation.newTriangle()
        for f in range(3):
            edges[frozenset(row[j] for j in range(3) if j != f)].append((i, f))
    for occurrences in edges.values():
        assert len(occurrences) in (1, 2)
        if len(occurrences) == 2:
            (i, f), (j, g) = occurrences
            permutation = [g if x == f else triangles[j].index(triangles[i][x])
                           for x in range(3)]
            triangulation.triangle(i).join(
                f, triangulation.triangle(j), R.Perm3(*permutation))
    assert triangulation.isValid() and triangulation.isOrientable()
    assert triangulation.isConnected()
    return triangulation, edges


def boundary_cycles(triangles):
    _, edges = surface(triangles)
    adjacency = defaultdict(list)
    for names, occurrences in edges.items():
        if len(occurrences) == 1:
            a, b = sorted(names)
            adjacency[a].append(b)
            adjacency[b].append(a)
    assert adjacency and all(len(neighbours) == 2 for neighbours in adjacency.values())
    unseen = set(adjacency)
    cycles = []
    while unseen:
        start = min(unseen)
        cycle, previous, current = [], None, start
        while current not in cycle:
            cycle.append(current)
            unseen.remove(current)
            choices = sorted(x for x in adjacency[current] if x != previous)
            previous, current = current, choices[0]
        assert current == start
        cycles.append(cycle)
    return cycles


def assert_disk(triangles):
    triangulation, _ = surface(triangles)
    assert triangulation.eulerChar() == 1
    assert triangulation.countBoundaryComponents() == 1
    return triangulation


def assert_sphere(triangles):
    triangulation, _ = surface(triangles)
    assert triangulation.isClosed() and triangulation.isSphere()
    return triangulation


def middle_torus(m, feet):
    """Four disjoint unit windows, alternating A,B,A,B on the disk rim."""
    assert len(feet) == 4 and feet == sorted(feet)
    assert all(0 <= x < m-1 for x in feet)
    assert len({v for x in feet for v in (x, x+1)}) == 8
    rim = [f'v{i:03}' for i in range(m)]
    regions = {'disk': (rim, 'disk.hub')}
    for name, i, j in (('A', feet[0], feet[2]), ('B', feet[1], feet[3])):
        assert 3 <= j-i <= m-3
        # Two private long-side vertices make each compressed rim a genuine
        # 3-cycle, with no bigons or accidental equal-name triangle matches.
        cycle = [rim[i], rim[i+1], name+'.plus', rim[j], rim[j+1], name+'.minus']
        regions[name] = (cycle, name+'.hub')
    unclosed = [tri for cycle, hub in regions.values() for tri in fan(cycle, hub)]
    page, _ = surface(unclosed)
    assert page.eulerChar() == -1 and page.countBoundaryComponents() == 1
    outer, = boundary_cycles(unclosed)
    regions['outer'] = (outer, 'outer.hub')
    triangles = [tri for cycle, hub in regions.values() for tri in fan(cycle, hub)]
    closed, _ = surface(triangles)
    assert closed.isClosed() and closed.eulerChar() == 0
    assert closed.countVertices() == m+8 and closed.size() == 2*m+16
    return triangles, regions


def product_collar(triangles, prefix):
    cells = []
    lower = lambda x: 'M/'+x
    upper = lambda x: prefix+'/top/'+x
    for triangle in triangles:
        a, b, c = sorted(triangle)
        cells.extend([
            (lower(a), lower(b), lower(c), upper(c)),
            (lower(a), lower(b), upper(b), upper(c)),
            (lower(a), upper(a), upper(b), upper(c)),
        ])
    return cells, lower, upper


def actual_frontier(cells, middle):
    _, faces = native(cells)
    exposed = boundary_faces(faces)
    assert middle <= exposed
    # The final cone's tetrahedron order must not depend on Python's hash
    # seed: Regina's simplification/recognition time is sensitive to it.
    return sorted(tuple(sorted(face)) for face in exposed-middle)


def build_side(m, feet, triangles, regions, first_band, prefix):
    cells, lower, upper = product_collar(triangles, prefix)
    middle = triangle_keys([tuple(lower(x) for x in tri) for tri in triangles])
    working = {}
    for name, (rim, old_hub) in regions.items():
        cycle = [upper(x) for x in rim]
        hub = prefix+'/ready/'+name
        backing = prefix+'/back/'+name
        old = fan(cycle, upper(old_hub))
        new = fan(cycle, hub)
        preparation = [(backing,)+tri for tri in old+new]
        preparation_ball, _ = native(preparation)
        assert preparation_ball.isBall()
        cells.extend(preparation)
        working[name] = (cycle, hub, backing)
    body, _ = native(cells)
    assert body.countBoundaryComponents() == 2
    for cycle, hub, backing in working.values():
        check_daughter(body, cells, hub, cycle, backing)

    # Expose one rectangle across the ready disk.  The protected outer torus
    # and all cells outside this disposable fan ball remain literally present.
    disk_rim, disk_hub, backing = working['disk']
    window_indices = (feet[0], feet[2]) if first_band == 'A' else (feet[1], feet[3])
    replacement, daughters, rectangle = tile(
        disk_rim, *window_indices, prefix=prefix+'/daughter/', backing=backing)
    old_size = len(cells)
    cells = [row for row in cells if disk_hub not in row] + replacement
    assert len(cells) == old_size+2
    body, _ = native(cells)
    for hub, cycle in daughters:
        check_daughter(body, cells, hub, cycle, backing)

    # The real annulus consists of the new strip and the entire virgin band.
    band_rim, band_hub, _ = working[first_band]
    annulus = [row[1:] for row in rectangle] + fan(band_rim, band_hub)
    annulus_surface, _ = surface(annulus)
    assert annulus_surface.eulerChar() == 0
    assert annulus_surface.countBoundaryComponents() == 2
    rims = boundary_cycles(annulus)
    assert sorted(map(len, rims)) == [3, 3]
    frontier = actual_frontier(cells, middle)
    assert triangle_keys(annulus) <= triangle_keys(frontier)
    disk_caps = [fan(rim, prefix+f'/compression.disk.{i}') for i, rim in enumerate(rims)]
    ball_boundary = annulus + [tri for disk in disk_caps for tri in disk]
    assert_sphere(ball_boundary)
    compression_pole = prefix+'/compression.pole'
    compression_cells = [(compression_pole,)+tri for tri in ball_boundary]
    compression_ball, _ = native(compression_cells)
    assert compression_ball.isBall() and compression_ball.size() == 14
    cells.extend(compression_cells)
    body, _ = native(cells)
    for i, rim in enumerate(rims):
        check_daughter(body, cells, prefix+f'/compression.disk.{i}', rim, compression_pole)

    # Each daughter attaches to exactly one compression disk.  The second
    # band joins these two DISKS into one DISK; this changes no tetrahedra.
    daughter_caps = []
    remaining_disks = list(disk_caps)
    for hub, rim in daughters:
        daughter = fan(rim, hub)
        daughter_edges = {
            frozenset(edge) for triangle in daughter
            for edge in cycle_edges(list(triangle))}
        matches = [disk for disk in remaining_disks if any(
            frozenset(edge) in daughter_edges
            for triangle in disk for edge in cycle_edges(list(triangle)))]
        assert len(matches) == 1
        disk = matches[0]
        remaining_disks.remove(disk)
        cap = daughter+disk
        assert_disk(cap)
        daughter_caps.append(cap)
    assert not remaining_disks
    other_band = 'B' if first_band == 'A' else 'A'
    other_rim, other_hub, _ = working[other_band]
    merged_cap = [tri for cap in daughter_caps for tri in cap]+fan(other_rim, other_hub)
    assert_disk(merged_cap)
    outer_rim, outer_hub, _ = working['outer']
    expected_frontier = merged_cap+fan(outer_rim, outer_hub)
    frontier = actual_frontier(cells, middle)
    assert triangle_keys(frontier) == triangle_keys(expected_frontier)
    assert_sphere(frontier)

    # Close only the ACTUAL new sphere, leaving the middle torus exposed.
    cells.extend([(prefix+'/final.cone',)+tri for tri in frontier])
    solid_torus, faces = native(cells)
    assert boundary_faces(faces) == middle
    assert solid_torus.countBoundaryComponents() == 1
    recognition = R.Triangulation3(solid_torus)
    recognition.simplify()
    assert recognition.isSolidTorus()
    assert len(cells) == 12*m+112
    return cells, middle, {
        'first_band': first_band, 'tetrahedra': len(cells),
        'split_delta': 2, 'annulus_triangles': len(annulus),
        'compression_ball_tetrahedra': len(compression_cells),
        'final_frontier_triangles': len(frontier), 'solid_torus': True,
    }


def check_case(m, feet):
    triangles, regions = middle_torus(m, feet)
    left, middle, left_record = build_side(m, feet, triangles, regions, 'A', 'left')
    right, right_middle, right_record = build_side(m, feet, triangles, regions, 'B', 'right')
    assert middle == right_middle
    closed, faces = native(left+right)
    assert closed.isClosed() and not boundary_faces(faces)
    # Every seam is exactly the intended affine identity, not a guessed
    # homeomorphism or a simplification-derived meridian identification.
    for names in middle:
        (i, f), (j, g) = faces[names]
        assert (i < len(left)) != (j < len(left))
        gluing = closed.tetrahedron(i).adjacentGluing(f)
        rows = left+right
        assert all(rows[i][v] == rows[j][gluing[v]] for v in range(4) if v != f)
    assert closed.homology().isTrivial()
    # Recognition is on a copy after Regina's topology-preserving PL moves;
    # every protected-geometry assertion above uses the unsimplified table.
    recognition = R.Triangulation3(closed)
    recognition.simplify()
    assert recognition.isSphere()
    assert closed.size() == 24*m+224
    # A control with the SAME compression on both sides must retain a free
    # homology generator.  This catches a test that accidentally forgets
    # which band is killed, or silently changes the middle identification.
    same_right = [tuple(x if x.startswith('M/') else x.replace('left/', 'control/', 1)
                        for x in row) for row in left]
    same_closed, same_faces = native(left+same_right)
    assert same_closed.isClosed() and not boundary_faces(same_faces)
    assert same_closed.homology().isZ()
    return {'rim_edges': m, 'feet': feet, 'middle_triangles': len(triangles),
            'left': left_record, 'right': right_record,
            'closed_tetrahedra': closed.size(), 'sphere': True,
            'recognition_tetrahedra': recognition.size(),
            'same_compression_control_H1': 'Z',
            'identity_middle_gluing': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--large', action='store_true',
                        help='Also check the slower 41-edge, 1208-tetrahedron fixture.')
    args = parser.parse_args()
    results = []
    fixtures = [
        (12, [1, 4, 7, 10]),
        (20, [0, 3, 6, 13]),
    ]
    if args.large:
        fixtures.append((41, [1, 4, 7, 24]))
    for m, feet in fixtures:
        row = check_case(m, feet)
        results.append(row)
        if not args.json:
            print(f"PASS genus 1, rim {row['rim_edges']}, feet {row['feet']}: "
                  f"two solid tori, {row['closed_tetrahedra']} tetrahedra, "
                  'identity middle gluing gives S3', flush=True)
    if args.json:
        print(json.dumps(results, indent=2))
    print(f'PASS {len(results)} actual complementary cap assemblies.')


if __name__ == '__main__':
    main()
