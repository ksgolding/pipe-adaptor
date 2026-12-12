"""Render regression checks using OpenSCAD and the Python standard library.

Run: python tests/check_geometry.py --openscad /path/to/openscad
Meshes live in a temporary directory and are removed after the run.
"""
import argparse
from collections import Counter, defaultdict
import itertools
import json
import math
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile


SOURCE = Path(__file__).resolve().parents[1] / 'pipe-adaptor.scad'
DEFAULTS = dict(sourcePipeDiameter=46.6, sourcePipeFit='outer', sourceLength=26,
                destinationPipeDiameter=101.6, destinationPipeFit='inner',
                destinationLength=26, wallThickness=3,
                leadIn=0.6, transitionLength=0, transitionAngle=26.565051177078,
                previewSegments=60, renderSegments=120, outputMode='adaptor',
                gaugeEnd='source', gaugeCount=5, gaugeStep=0.25, gaugeHeight=8)


def read_mesh(path):
    data = path.read_bytes()
    count, = struct.unpack_from('<I', data, 80)
    assert len(data) == 84 + 50 * count, 'Expected binary STL'
    faces = []
    for index in range(count):
        values = struct.unpack_from('<12fH', data, 84 + 50 * index)
        faces.append(tuple(tuple(round(v, 5) for v in values[i:i+3])
                           for i in (3, 6, 9)))
    return faces


def verify_topology(faces, components):
    edges = Counter()
    directed = Counter()
    neighbours = defaultdict(set)
    volume = 0
    for a, b, c in faces:
        ab, ac = [b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)]
        cross = (ab[1]*ac[2]-ab[2]*ac[1], ab[2]*ac[0]-ab[0]*ac[2],
                 ab[0]*ac[1]-ab[1]*ac[0])
        assert sum(x*x for x in cross) > 1e-14, 'Degenerate triangle'
        volume += sum(a[i]*cross[i] for i in range(3))/6
        for u, v in ((a, b), (b, c), (c, a)):
            edges[tuple(sorted((u, v)))] += 1
            directed[(u, v)] += 1
            neighbours[u].add(v)
            neighbours[v].add(u)
    assert all(n == 2 for n in edges.values()), 'Mesh is not closed manifold'
    assert all(directed[(v, u)] == n for (u, v), n in directed.items()), 'Inconsistent winding'
    assert volume > 0, 'Nonpositive signed volume'
    remaining = set(neighbours)
    found = 0
    while remaining:
        found += 1
        pending = [remaining.pop()]
        while pending:
            for v in neighbours[pending.pop()]:
                if v in remaining:
                    remaining.remove(v)
                    pending.append(v)
    assert found == components, (found, components)
    assert len(neighbours) - len(edges) + len(faces) == 0, 'Unexpected tube topology'


def check_section(faces, z, inner, outer, segments):
    radii = []
    for face in faces:
        for a, b in zip(face, face[1:] + face[:1]):
            if min(a[2], b[2]) < z < max(a[2], b[2]):
                t = (z-a[2])/(b[2]-a[2])
                radii.append(math.hypot(a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1])))
    assert radii, f'Empty section at {z}'
    cosine = math.cos(math.pi/segments)
    def near(r, target):
        return target*cosine-0.0001 <= r <= target+0.0001
    assert all(near(r, inner) or near(r, outer) for r in radii), (z, inner, outer, min(radii), max(radii))
    assert any(near(r, inner) for r in radii) and any(near(r, outer) for r in radii)


def end_spec(p, name):
    reference = p[name+'PipeDiameter']
    od = reference if p[name+'PipeFit'] == 'inner' else reference+2*p['wallThickness']
    return (od, p[name+'Length'], p[name+'PipeFit'], name)


def verify_dimensions(faces, p):
    tool, vacuum = end_spec(p, 'source'), end_spec(p, 'destination')
    lower, upper = (tool, vacuum) if tool[0] >= vacuum[0] else (vacuum, tool)
    c, wall, segments = p['leadIn'], p['wallThickness'], p['renderSegments']
    transition = 0 if lower[0] == upper[0] else (p['transitionLength'] or
                  (lower[0]-upper[0])/(2*math.tan(math.radians(p['transitionAngle']))))
    height = lower[1]+upper[1]+transition+2*c
    mode = p['outputMode']
    if mode == 'both':
        # Each component is checked separately, including its placement.
        offset = (tool[0]+vacuum[0])/2+10
        for name, end, x in [('source', tool, 0), ('destination', vacuum, offset)]:
            part = [tuple((v[0]-x, v[1], v[2]) for v in f)
                    for f in faces if all(abs(v[0]-x) <= end[0]/2+0.001 for v in f)]
            assert part
            verify_dimensions(part, dict(p, outputMode=name))
        return
    if mode != 'adaptor':
        end = tool if mode == 'source' else vacuum
        height = end[1]+c
        at_bottom = end[3] == lower[3]
        for fraction in (0.01, 0.5, 0.99):
            z = (c if at_bottom else 0)+end[1]*fraction
            check_section(faces, z, end[0]/2-wall, end[0]/2, segments)
        ends = [(end, at_bottom)]
    else:
        for end, start in ((lower, c), (upper, c+lower[1]+transition)):
            for fraction in (0.01, 0.5, 0.99):
                check_section(faces, start+end[1]*fraction, end[0]/2-wall, end[0]/2, segments)
        if transition:
            radius = (lower[0]+upper[0])/4
            check_section(faces, c+lower[1]+transition/2, radius-wall, radius, segments)
        ends = [(lower, True), (upper, False)]
    vertices = [v for f in faces for v in f]
    assert abs(min(v[2] for v in vertices)) < 0.0001
    assert abs(max(v[2] for v in vertices)-height) < 0.0001
    if c:
        for end, bottom in ends:
            z = c/2 if bottom else height-c/2
            inner = end[0]/2-wall + c/2
            outer = end[0]/2 - c/2
            check_section(faces, z, inner, outer, segments)


def verify_gauge(faces, p):
    count, height = p['gaugeCount'], p['gaugeHeight']
    wall, lead = p['wallThickness'], p['leadIn']
    end = p['gaugeEnd']
    centre = p[end+'PipeDiameter']
    inner_fit = p[end+'PipeFit'] == 'inner'
    # Find each separate ring by following mesh edges, independent of grid spacing.
    neighbours = defaultdict(set)
    for face in faces:
        for v in face:
            neighbours[v].update(face)
    parts = []
    while neighbours:
        todo = [next(iter(neighbours))]
        vertices = set()
        while todo:
            v = todo.pop()
            if v not in vertices:
                vertices.add(v)
                todo.extend(neighbours.pop(v))
        parts.append([f for f in faces if f[0] in vertices])
    assert len(parts) == count
    sizes = []
    for part in parts:
        vertices = {v for f in part for v in f}
        assert min(v[2] for v in vertices) == 0 and max(v[2] for v in vertices) == height
        # The circular wall above the label tab determines the ring centre.
        rim = {(x, y) for x, y, z in vertices if z == height}
        x, y = (sum(axis)/len(rim) for axis in zip(*rim))
        local = [tuple((a-x, b-y, z) for a, b, z in face) for face in part]
        radius = max(math.hypot(a-x, b-y) for a, b, z in vertices if z > 1.6)
        sizes.append(2 * (radius if inner_fit else radius-wall))
        check_section(local, (1.6+height-lead)/2, radius-wall, radius, p['renderSegments'])
        if lead:
            check_section(local, height-lead/2, radius-wall+lead/2, radius-lead/2, p['renderSegments'])
        # Engraving must leave a solid floor and stay clear of the bore.
        assert any(b < y-radius and 0 < z < 1.6 for a, b, z in vertices)
        assert min(math.hypot(a-x, b-y) for a, b, z in vertices) >= radius-wall-0.0001
    for i, size in enumerate(sorted(sizes)):
        assert abs(size - (centre + (i-count//2)*p['gaugeStep'])) < 0.0001, sizes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--openscad', default=shutil.which('openscad'))
    args = parser.parse_args()
    if not args.openscad:
        parser.error('OpenSCAD not on PATH; pass --openscad')
    valid = [('defaults', {}), ('no_lead_in', dict(leadIn=0)),
             ('equal', dict(sourcePipeFit='inner', sourcePipeDiameter=101.6, sourceLength=15, destinationLength=37)),
             ('equal_no_lead', dict(sourcePipeFit='inner', sourcePipeDiameter=101.6, leadIn=0, transitionLength=20)),
             ('transition_override', dict(transitionLength=10)),
             ('transition_angle', dict(transitionAngle=45)),
             ('worked_example', dict(sourcePipeDiameter=40, destinationPipeDiameter=64))]
    for a, b, reverse in itertools.product(('inner', 'outer'), ('inner', 'outer'), (False, True)):
        valid.append((f'fits_{a}_{b}_{reverse}', dict(sourcePipeFit=a, destinationPipeFit=b,
                      sourcePipeDiameter=80 if reverse else 40, destinationPipeDiameter=40 if reverse else 80,
                      sourceLength=17, destinationLength=31)))
    for mode, reverse, chamfer in itertools.product(('both', 'source', 'destination'), (False, True), (0, 0.6)):
        valid.append((f'test_{mode}_{reverse}_{chamfer}', dict(outputMode=mode,
                      sourcePipeDiameter=120 if reverse else 46.6, sourceLength=17, destinationLength=31, leadIn=chamfer)))
    invalid = [dict(wallThickness=0), dict(wallThickness=-1), dict(leadIn=3), dict(leadIn=-1),
               dict(sourcePipeDiameter=0), dict(destinationPipeDiameter=0), dict(sourceLength=0), dict(destinationLength=-1),
               dict(destinationPipeDiameter=5),
               dict(sourcePipeFit='invalid'), dict(destinationPipeFit='invalid'), dict(outputMode='invalid'),
               dict(transitionLength=-1), dict(transitionAngle=0), dict(transitionAngle=90),
               dict(renderSegments=12), dict(previewSegments=24.5),
               dict(leadIn=1.5)]
    for end in ('source', 'destination'):
        invalid.append({end+'PipeFit': 'inner', end+'PipeDiameter': 6})
        for fit in ('inner', 'outer'):
            for diameter in (-1, 'bad'):
                invalid.append({end+'PipeFit': fit, end+'PipeDiameter': diameter})
    for a, b, wall, mode in itertools.product(('inner', 'outer'), ('inner', 'outer'),
                                              (1.5, 3, 4), ('adaptor', 'both')):
        # The larger printed end can change when the wall grows.
        valid.append((f'wall_{a}_{b}_{wall}_{mode}',
                      dict(sourcePipeFit=a, destinationPipeFit=b, sourcePipeDiameter=57.75,
                           destinationPipeDiameter=62.75, wallThickness=wall, outputMode=mode,
                           sourceLength=19, destinationLength=33)))
    valid += [('equal_mixed_fit', dict(sourcePipeDiameter=95.6, outputMode='both')),
              ('small_outer_bore', dict(sourcePipeDiameter=5)),
              ('four_inch_source', dict(sourcePipeFit='inner', sourcePipeDiameter=101.6,
                                        destinationPipeFit='outer', destinationPipeDiameter=40))]
    valid += [
        ('gauge_bosch', dict(outputMode='gauge', sourcePipeFit='inner', sourcePipeDiameter=57.75)),
        ('gauge_outer', dict(outputMode='gauge', gaugeCount=3, gaugeHeight=5, gaugeStep=0.1)),
        ('gauge_fractional_inch', dict(outputMode='gauge', sourcePipeDiameter=47.625, gaugeCount=3)),
        ('gauge_hose', dict(outputMode='gauge', gaugeEnd='destination', gaugeCount=1,
                            wallThickness=0.5, leadIn=0, renderSegments=25)),
        ('gauge_destination_outer', dict(outputMode='gauge', gaugeEnd='destination',
             destinationPipeFit='outer', destinationPipeDiameter=12, gaugeCount=9,
             gaugeStep=0.5, wallThickness=1.5, gaugeHeight=4)),
        ('gauge_settings_inactive', dict(gaugeCount=4, gaugeStep=0)),
    ]
    invalid += [dict(outputMode='gauge', **case) for case in (
        dict(gaugeEnd='both'), dict(gaugeCount=4), dict(gaugeCount=11), dict(gaugeStep=0),
        dict(gaugeHeight=3), dict(leadIn=1.5), dict(sourcePipeDiameter=0.5),
        dict(sourcePipeFit='inner', sourcePipeDiameter=6.5))]
    with tempfile.TemporaryDirectory(prefix='pipe-adaptor-tests-') as directory:
        params = Path(directory)/'ui.param'
        result = subprocess.run([args.openscad, '-o', str(params), str(SOURCE)],
                                capture_output=True, text=True, timeout=60)
        assert result.returncode == 0 and 'ERROR:' not in result.stderr, result.stderr
        fields = {p['name']: p for p in json.loads(params.read_text())['parameters']}
        assert set(fields) == set(DEFAULTS), fields.keys()
        assert 'gauge' in [o['value'] for o in fields['outputMode']['options']]
        assert [o['value'] for o in fields['gaugeEnd']['options']] == ['source', 'destination']
        assert all(f['group'] == 'Fit Gauge' for k, f in fields.items() if k.startswith('gauge'))
        for end, group in [('source', 'Source'), ('destination', 'Destination')]:
            controls = [p['name'] for p in fields.values() if p['group'] == group]
            assert controls == [end+'PipeFit', end+'PipeDiameter'], controls
            options = fields[end+'PipeFit']['options']
            assert [item['value'] for item in options] == ['inner', 'outer']
            assert fields[end+'Length']['group'] == 'Print settings'
        print('PASS matching Source and Destination controls')
        target = Path(directory)/'case.stl'
        for name, overrides in valid + [(f'invalid_{i}', v) for i, v in enumerate(invalid)]:
            target.unlink(missing_ok=True)
            command = [args.openscad, '-o', str(target), '--export-format', 'binstl']
            for key, value in overrides.items():
                command += ['-D', f'{key}={json.dumps(value)}']
            result = subprocess.run(command+[str(SOURCE)], capture_output=True, text=True, timeout=60)
            log = result.stdout+result.stderr
            if name.startswith('invalid_'):
                assert 'ERROR: Assertion' in log, (name, log)
                assert not target.exists(), (name, 'Invalid input produced a mesh')
            else:
                assert result.returncode == 0 and 'ERROR:' not in log and 'WARNING:' not in log, (name, log)
                faces = read_mesh(target)
                settings = dict(DEFAULTS, **overrides)
                if settings['outputMode'] == 'gauge':
                    verify_topology(faces, settings['gaugeCount'])
                    verify_gauge(faces, settings)
                else:
                    verify_topology(faces, 2 if settings['outputMode'] == 'both' else 1)
                    verify_dimensions(faces, settings)
            print('PASS', name)
    print(f'Passed {len(valid)} rendered geometry cases and {len(invalid)} invalid-input cases.')


if __name__ == '__main__':
    main()
