"""Generate transparent README renders from OpenSCAD meshes (standard library only).

python docs/render_readme.py --openscad "C:/Program Files/OpenSCAD (Nightly)/openscad.exe"
"""
import argparse
import json
import math
from pathlib import Path
import struct
import subprocess
import tempfile
import zlib

ROOT = Path(__file__).resolve().parents[1]
COMMON = dict(sourcePipeFit='outer', destinationPipeFit='inner', sourceLength=26,
              destinationLength=26, wallThickness=3, leadIn=0.6, transitionLength=0,
              transitionAngle=26.565051177078, renderSegments=120, outputMode='adaptor')
EXAMPLES = {
    '40 mm port to 4 inch hose': dict(COMMON, sourcePipeDiameter=40, destinationPipeDiameter=101.6),
    '32 mm port to 50 mm port': dict(COMMON, sourcePipeDiameter=32, destinationPipeDiameter=50,
                                     destinationPipeFit='outer'),
    'Bosch RA1181 fit gauge': dict(COMMON, sourcePipeFit='inner', sourcePipeDiameter=57.75,
                                   destinationPipeDiameter=101.6, outputMode='gauge',
                                   gaugeEnd='source', gaugeCount=5, gaugeStep=0.25, gaugeHeight=8),
}


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def unit(v):
    length = math.sqrt(dot(v, v))
    return tuple(x/length for x in v)


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def png_chunk(tag, data):
    return struct.pack('>I', len(data))+tag+data+struct.pack('>I', zlib.crc32(tag+data))


def render_mesh(mesh, output, color):
    """Orthographic mesh rendering directly to RGBA, with a per-pixel depth buffer."""
    data = mesh.read_bytes()
    count, = struct.unpack_from('<I', data, 80)
    assert len(data) == 84+count*50
    view = unit((0, -2, 7) if output.name == 'fit-gauge.png' else (4, -6, 4.8))
    right = unit(cross((0, 0, 1), view))
    up = cross(view, right)
    light = unit((-3, -5, 8))
    faces = []
    for i in range(count):
        values = struct.unpack_from('<12fH', data, 84+i*50)
        vertices = [values[j:j+3] for j in (3, 6, 9)]
        normal = unit(cross(tuple(vertices[1][j]-vertices[0][j] for j in range(3)),
                            tuple(vertices[2][j]-vertices[0][j] for j in range(3))))
        projected = [(dot(v, right), dot(v, up), dot(v, view)) for v in vertices]
        shade = 0.46+0.54*max(0, dot(normal, light))
        # Darken the recessed lettering so the engraved sizes read in a top view.
        if output.name == 'fit-gauge.png' and all(abs(v[2]-1.0) < 1e-5 for v in vertices):
            shade *= 0.18
        rgb = tuple(round(channel*shade) for channel in color)
        faces.append((projected, rgb))
    xs = [p[0] for f, _ in faces for p in f]
    ys = [p[1] for f, _ in faces for p in f]
    width, height, margin = 800, 760, 35
    scale = min((width-2*margin)/(max(xs)-min(xs)), (height-2*margin)/(max(ys)-min(ys)))
    cx, cy = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
    rgba = bytearray(width*height*4)  # transparent canvas, including through the bore
    depth = [-math.inf]*(width*height)
    for face, color in faces:
        a, b, c = [(width/2+(x-cx)*scale, height/2-(y-cy)*scale, z) for x, y, z in face]
        denominator = (b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(denominator) < 1e-9:
            continue
        for y in range(max(0, math.floor(min(a[1], b[1], c[1]))), min(height, math.ceil(max(a[1], b[1], c[1])))):
            for x in range(max(0, math.floor(min(a[0], b[0], c[0]))), min(width, math.ceil(max(a[0], b[0], c[0])))):
                u = ((b[1]-c[1])*(x+0.5-c[0])+(c[0]-b[0])*(y+0.5-c[1]))/denominator
                v = ((c[1]-a[1])*(x+0.5-c[0])+(a[0]-c[0])*(y+0.5-c[1]))/denominator
                w = 1-u-v
                if min(u, v, w) < -1e-8:
                    continue
                z = u*a[2]+v*b[2]+w*c[2]
                index = y*width+x
                if z > depth[index]:
                    depth[index] = z
                    rgba[index*4:index*4+4] = bytes((*color, 255))
    assert 0 in rgba[3::4] and 255 in rgba[3::4]
    assert all(rgba[i] == 0 for i in (3, width*4-1, (height-1)*width*4+3, len(rgba)-1))
    scanlines = b''.join(b'\x00'+rgba[y*width*4:(y+1)*width*4] for y in range(height))
    output.write_bytes(b'\x89PNG\r\n\x1a\n'+png_chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0))+
                       png_chunk(b'IDAT', zlib.compress(scanlines, 9))+png_chunk(b'IEND', b''))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--openscad', required=True)
    args = parser.parse_args()
    # Also provide native Customizer parameter sets that reproduce the examples.
    (ROOT/'docs/examples.json').write_text(json.dumps({'fileFormatVersion': '1',
        'parameterSets': {name: {k: (str(v).lower() if isinstance(v, bool) else str(v)) for k, v in settings.items()} for name, settings in EXAMPLES.items()}}, indent=2)+'\n', encoding='utf-8', newline='\n')
    cases = [('adaptor-transparent.png', {}, (48, 159, 190)),
             ('port-to-4-inch.png', EXAMPLES['40 mm port to 4 inch hose'], (98, 184, 66)),
             ('two-outer-fits.png', EXAMPLES['32 mm port to 50 mm port'], (235, 145, 48)),
             ('fit-gauge.png', EXAMPLES['Bosch RA1181 fit gauge'], (48, 159, 190))]
    with tempfile.TemporaryDirectory(prefix='adaptor-readme-') as temp:
        mesh = Path(temp)/'model.stl'
        for name, settings, color in cases:
            command = [args.openscad, '-o', str(mesh), '--export-format', 'binstl']
            for key, value in settings.items():
                command += ['-D', key+'='+json.dumps(value)]
            result = subprocess.run(command+[str(ROOT/'pipe-adaptor.scad')], capture_output=True, text=True, timeout=60)
            assert result.returncode == 0 and 'ERROR:' not in result.stderr and 'WARNING:' not in result.stderr, result.stderr
            render_mesh(mesh, ROOT/'docs'/name, color)
            print('Rendered', name, flush=True)


if __name__ == '__main__':
    main()
