"""Find actual link(C) paths from every opposite cap to a passive trunk port."""

from verify_forced_switch_port_order import actual
from verify_open_pair_bridge import physical_edge
from verify_opposite_marked_register import class_zero, mark_opposite
from verify_protected_passive_rails import registers, separate


def trunk_ports(tri, rows, actual_rows, cap, station):
    witness = 'H' + station

    def ends(i, tip):
        corner = rows[i].index(tip)
        return physical_edge(tri, rows, i, 'C', tip).index(), actual_rows[i][corner]

    cap_to_station = {ends(i, station) for i, row in enumerate(rows)
                      if {cap, 'C', station} <= set(row)}
    station_to_witness = {ends(i, witness) for i, row in enumerate(rows)
                          if {'C', station, witness} <= set(row)
                          and ends(i, station) in cap_to_station}
    return {physical_edge(tri, rows, i, 'A', 'C').index()
            for i, row in enumerate(rows) if {'A', 'C', witness} <= set(row)
            and ends(i, witness) in station_to_witness}


def check():
    tri, rows, paths = class_zero([7] * 8, shield=True)
    gaps = range(2, len(paths), 2)
    for gap in gaps:
        tri, rows, _ = mark_opposite(tri, rows, paths, gap, shield=True)
    separate(tri, rows, paths)
    charts = registers(tri, rows, paths)
    even, odd = [chart[0] for chart in charts]
    trunk_edges = {physical_edge(tri, rows, i, 'A', 'C').index()
                   for i, row in enumerate(rows) if {'A', 'C'} <= set(row)}
    (archive,) = trunk_edges - {even, odd}
    actual_rows = actual(tri)
    for gap in gaps:
        for station in (paths[gap][0], paths[gap][-1]):
            large = trunk_ports(tri, rows, actual_rows, f'o{gap}.L0', station)
            small = trunk_ports(tri, rows, actual_rows, f'o{gap}.L1', station)
            assert small == {odd}
            at_open_end = station == paths[-1][0]
            assert large == ({archive, even} if at_open_end else {archive})
    assert tri.isSphere()
    return {'opposite_births': len(gaps), 'station_ends': 2 * len(gaps),
            'live_trunk': odd, 'archive_trunk': archive, 'open_alternative': even}


if __name__ == '__main__':
    print(check())
