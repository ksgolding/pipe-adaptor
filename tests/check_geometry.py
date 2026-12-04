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
DEFAULTS = dict(sourceDiameter=46.6, sourceFit='over', sourceLength=26,
                sourceClearance=0.4, destinationDiameter=101.6, destinationFit='inside',
                destinationLength=26, destinationClearance=0.4, wallThickness=3,
                leadIn=0.6, transitionLength=0, transitionAngle=26.565051177078,
                renderSegments=120, outputMode='adaptor')

# Expected nominal values, independent of the SCAD lookup implementation.
PRESETS = {
    "source": {
        "custom": None,
        "festool_ets": 27,
        "festool_ts55_d27": 27,
        "festool_ts55_d36": 36,
        "festool_kapex_d36": 36,
        "ryobi_pblcs300_125": 31.75,
        "ryobi_pblcs300_1875": 47.625,
        "ridgid_r4512": 101.6,
        "dewalt_dwe7491rs": 63.5,
        "dewalt_miter_150": 38.1,
        "stanley_measured": None
    },
    "destination": {
        "custom": None,
        "pvc_sch40_4": 101.6,
        "pipe_4": 101.6,
        "dust_4": 101.6,
        "shopvac_125": 31.75,
        "generic_1875": 47.625,
        "generic_250": 63.5,
        "festool_d27": 27,
        "festool_d36": 36,
        "ryobi_a32vh05": 47.625,
        "stanley_sl18116p": 31.75,
        "stanley_sl18191p": 47.625,
        "ridgid_la2520": 63.5,
        "ridgid_la2570": 47.625,
        "dewalt_dxv09p": 47.625
    }
}




ALL_PRESETS = dict(PRESETS['source'], **PRESETS['destination'])
# Milwaukee published hose/adapter references; no exact mating ID/OD is established.
MILWAUKEE_PRESETS = {
    "milwaukee_0880": 31.75,
    "milwaukee_0960": 31.75,
    "milwaukee_0970": 31.75,
    "milwaukee_0910": 47.625,
    "milwaukee_0920": 47.625,
    "milwaukee_0930": 63.5,
    "milwaukee_2831_1875": 47.625,
    "milwaukee_2648_125": 31.75,
    "milwaukee_2648_1875": 47.625,
    "milwaukee_2648_250": 63.5,
    "milwaukee_2837_125": 31.75,
    "milwaukee_2837_1875": 47.625,
    "milwaukee_2837_250": 63.5,
}
ALL_PRESETS.update(MILWAUKEE_PRESETS)
KREG_PRESETS = {
    "kreg_kptedge100b_125": 31.75,
    "kreg_kptwdv026b_125": 31.75,
    "kreg_kptwdv026b_36": 36,
}
ALL_PRESETS.update(KREG_PRESETS)
PRESETS = {'source': ALL_PRESETS, 'destination': ALL_PRESETS}


def ui_settings(overrides):
    result = dict(overrides)
    for end in ('source', 'destination'):
        if end+'Diameter' in result:
            value = result.pop(end+'Diameter')
            fit = result.get(end+'Fit', DEFAULTS[end+'Fit'])
            chosen = 'InnerDiameter' if fit == 'inside' else 'OuterDiameter'
            other = 'OuterDiameter' if fit == 'inside' else 'InnerDiameter'
            result[end+chosen] = value
            result.setdefault(end+other, 0)
    return result


def resolved_settings(overrides):
    p = dict(DEFAULTS, **ui_settings(overrides))
    for end in ('source', 'destination'):
        model = p.get(end+'Model', 'custom')
        nominal = PRESETS[end][model]
        fit = p[end+'Fit']
        if model == 'pvc_sch40_4':
            diameter = 102.2604 if fit == 'inside' else 114.3
        elif nominal is not None:
            diameter = nominal
        else:
            fallback = (40.6 if fit == 'inside' else 46.6) if end == 'source' else (101.6 if fit == 'inside' else 107.6)
            diameter = p.get(end+('InnerDiameter' if fit == 'inside' else 'OuterDiameter'), fallback)
        p[end+'Diameter'] = diameter + (p.get(end+'PresetAdjustment', 0) if nominal is not None else 0)
    return p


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
    measured, clearance = p[name+'Diameter'], p[name+'Clearance']
    od = measured-clearance if p[name+'Fit'] == 'inside' else measured+clearance+2*p['wallThickness']
    return (od, p[name+'Length'], p[name+'Fit'], name)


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
            inner = end[0]/2-wall + (c/2 if end[2] == 'over' else 0)
            outer = end[0]/2 - (c/2 if end[2] == 'inside' else 0)
            check_section(faces, z, inner, outer, segments)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--openscad', default=shutil.which('openscad'))
    args = parser.parse_args()
    if not args.openscad:
        parser.error('OpenSCAD not on PATH; pass --openscad')
    valid = [('defaults', {}), ('no_lead_in', dict(leadIn=0)),
             ('equal', dict(sourceFit='inside', sourceDiameter=101.6, sourceLength=15, destinationLength=37)),
             ('equal_no_lead', dict(sourceFit='inside', sourceDiameter=101.6, leadIn=0, transitionLength=20)),
             ('transition_override', dict(transitionLength=10)),
             ('transition_angle', dict(transitionAngle=45)),
             ('worked_example', dict(sourceDiameter=40, destinationDiameter=64, sourceClearance=0.4, destinationClearance=0.4))]
    for a, b, reverse in itertools.product(('inside', 'over'), ('inside', 'over'), (False, True)):
        valid.append((f'fits_{a}_{b}_{reverse}', dict(sourceFit=a, destinationFit=b,
                      sourceDiameter=80 if reverse else 40, destinationDiameter=40 if reverse else 80,
                      sourceLength=17, destinationLength=31, sourceClearance=0.4, destinationClearance=0.2)))
    for mode, reverse, chamfer in itertools.product(('both', 'source', 'destination'), (False, True), (0, 0.6)):
        valid.append((f'test_{mode}_{reverse}_{chamfer}', dict(outputMode=mode,
                      sourceDiameter=120 if reverse else 46.6, sourceLength=17, destinationLength=31, leadIn=chamfer)))
    invalid = [dict(wallThickness=0), dict(wallThickness=-1), dict(leadIn=3), dict(leadIn=-1),
               dict(sourceDiameter=0), dict(destinationDiameter=0), dict(sourceLength=0), dict(destinationLength=-1),
               dict(sourceClearance=-1), dict(destinationClearance=-1), dict(destinationDiameter=5),
               dict(sourceFit='invalid'), dict(destinationFit='invalid'), dict(outputMode='invalid'),
               dict(transitionLength=-1), dict(transitionAngle=0), dict(transitionAngle=90),
               dict(renderSegments=12), dict(previewSegments=24.5),
               dict(sourceFit='inside', sourceClearance=100), dict(destinationClearance=100)]
    for end, catalog in PRESETS.items():
        for preset in catalog:
            for fit in ('inside', 'over'):
                valid.append((f'preset_{end}_{preset}_{fit}',
                              {end+'Model': preset, end+'Fit': fit, 'allowNominalFallback': preset not in ('custom', 'stanley_measured', 'pvc_sch40_4')}))
    valid += [
        ('preset_adjustments', dict(allowNominalFallback=True, sourceModel='festool_ets', sourcePresetAdjustment=1.25,
          sourceClearance=0.4, destinationModel='ridgid_la2520', destinationPresetAdjustment=-6.0,
          destinationClearance=0.2, sourceLength=19, destinationLength=33, outputMode='both')),
        ('preset_ignores_custom_size', dict(allowNominalFallback=True, sourceModel='festool_ts55_d36', sourceDiameter=0,
          destinationModel='dust_4', destinationDiameter=0)),
        ('custom_ignores_adjustment', dict(allowNominalFallback=True, sourceModel='custom', sourcePresetAdjustment=-200,
          destinationModel='custom', destinationPresetAdjustment=200)),
        ('measured_stanley', dict(allowNominalFallback=True, sourceModel='stanley_measured', sourceDiameter=42.3,
          sourcePresetAdjustment=15, outputMode='source'))
    ]
    valid += [
        ('independent_connections', dict(allowNominalFallback=True, sourceModel='dewalt_dwe7491rs', destinationModel='festool_d27',
          sourcePresetAdjustment=2, destinationPresetAdjustment=-1,
          sourceLength=19, destinationLength=31, sourceClearance=0.2, destinationClearance=0.6,
          sourceFit='inside', destinationFit='over', outputMode='both'))
    ]
    valid += [
        ('hose_to_tool', dict(allowNominalFallback=True, sourceModel='ridgid_la2520', destinationModel='festool_ets',
          sourceLength=17, destinationLength=33)),
        ('same_model_different_fits', dict(allowNominalFallback=True, sourceModel='festool_d36', destinationModel='festool_d36',
          sourcePresetAdjustment=2, destinationPresetAdjustment=-1,
          sourceLength=19, destinationLength=31, sourceClearance=0.2, destinationClearance=0.6,
          sourceFit='inside', destinationFit='over', outputMode='both'))
    ]
    invalid += [dict(allowNominalFallback=True, sourceModel='unknown'), dict(allowNominalFallback=True, destinationModel='unknown'),
                dict(allowNominalFallback=True, sourceModel='festool_ets', sourcePresetAdjustment=-27),
                dict(allowNominalFallback=True, destinationModel='dust_4', destinationPresetAdjustment=-102),
                dict(sourcePresetAdjustment='invalid'), dict(destinationPresetAdjustment='invalid'),
                dict(allowNominalFallback=True, sourceModel='stanley_measured', sourceDiameter=0)]
    valid += [
        ('nominal_default_enabled', dict(sourceModel='festool_ets', destinationModel='ridgid_la2520')),
        ('paired_custom_inside', dict(sourceInnerDiameter=30, sourceOuterDiameter=40,
          destinationInnerDiameter=60, destinationOuterDiameter=75, sourceFit='inside', destinationFit='inside')),
        ('paired_custom_over', dict(sourceInnerDiameter=30, sourceOuterDiameter=40,
          destinationInnerDiameter=60, destinationOuterDiameter=75, sourceFit='over', destinationFit='over')),
        ('one_known_surface', dict(sourceInnerDiameter=0, sourceOuterDiameter=40,
          destinationInnerDiameter=60, destinationOuterDiameter=0)),
        ('paired_preset_inside', dict(sourceModel='pvc_sch40_4', destinationModel='pvc_sch40_4',
          sourceFit='inside', destinationFit='inside', sourcePresetAdjustment=0.1)),
        ('paired_preset_over', dict(sourceModel='pvc_sch40_4', destinationModel='pvc_sch40_4',
          sourceFit='over', destinationFit='over', wallThickness=2, leadIn=0.5)),
        ('paired_preset_ignores_custom', dict(sourceModel='pvc_sch40_4', sourceInnerDiameter=999,
          sourceOuterDiameter=1)),
    ]
    invalid += [
        dict(allowNominalFallback=False, sourceModel='festool_ets'), dict(allowNominalFallback=False, destinationModel='ridgid_la2520'),
        dict(sourceInnerDiameter=50, sourceOuterDiameter=40),
        dict(destinationInnerDiameter=80, destinationOuterDiameter=80),
        dict(sourceInnerDiameter=-1), dict(destinationOuterDiameter=-1),
        dict(sourceInnerDiameter='bad'), dict(destinationOuterDiameter='bad'),
        dict(sourceOuterDiameter=0), dict(destinationInnerDiameter=0),
        dict(allowNominalFallback='yes'),
        dict(sourceModel='pvc_sch40_4', sourceFit='inside', sourcePresetAdjustment=20),
        dict(destinationModel='pvc_sch40_4', destinationFit='over', destinationPresetAdjustment=-20),
    ]
    # Nominal-only Milwaukee and Kreg presets must reject either fit in strict mode.
    for end, model, fit in itertools.product(('source', 'destination'), dict(MILWAUKEE_PRESETS, **KREG_PRESETS), ('inside', 'over')):
        invalid.append({end+'Model': model, end+'Fit': fit, 'allowNominalFallback': False})
    with tempfile.TemporaryDirectory(prefix='pipe-adaptor-tests-') as directory:
        # Verify OpenSCAD actually exposes both catalogs as Customizer dropdowns.
        params = Path(directory)/'ui.param'
        result = subprocess.run([args.openscad, '-o', str(params), str(SOURCE)],
                                capture_output=True, text=True, timeout=60)
        assert result.returncode == 0 and 'ERROR:' not in result.stderr, result.stderr
        fields = {p['name']: p for p in json.loads(params.read_text())['parameters']}
        suffixes = ['Model', 'Fit', 'InnerDiameter', 'OuterDiameter', 'Length', 'Clearance', 'PresetAdjustment']
        for end, group in [('source', 'Source'), ('destination', 'Destination')]:
            controls = [p['name'] for p in fields.values() if p['group'] == group]
            assert controls == [end+suffix for suffix in suffixes], controls
            field = fields[end+'Model']
            assert field['initial'] == 'custom'
            assert [x['value'] for x in field['options']] == list(ALL_PRESETS)
        assert fields['allowNominalFallback']['initial'] is True
        assert fields['sourceModel']['options'] == fields['destinationModel']['options']
        assert not any('Brand' in name or 'FestoolModel' in name for name in fields)
        print('PASS matching Source and Destination controls')
        target = Path(directory)/'case.stl'
        for name, overrides in valid + [(f'invalid_{i}', v) for i, v in enumerate(invalid)]:
            target.unlink(missing_ok=True)
            command = [args.openscad, '-o', str(target), '--export-format', 'binstl']
            for key, value in ui_settings(overrides).items():
                command += ['-D', f'{key}={json.dumps(value)}']
            result = subprocess.run(command+[str(SOURCE)], capture_output=True, text=True, timeout=60)
            log = result.stdout+result.stderr
            if name.startswith('invalid_'):
                assert 'ERROR: Assertion' in log, (name, log)
                assert not target.exists(), (name, 'Invalid input produced a mesh')
            else:
                assert result.returncode == 0 and 'ERROR:' not in log and 'WARNING:' not in log, (name, log)
                faces = read_mesh(target)
                settings = resolved_settings(overrides)
                verify_topology(faces, 2 if settings['outputMode'] == 'both' else 1)
                verify_dimensions(faces, settings)
            print('PASS', name)
    print(f'Passed {len(valid)} rendered geometry cases and {len(invalid)} invalid-input cases.')


if __name__ == '__main__':
    main()
