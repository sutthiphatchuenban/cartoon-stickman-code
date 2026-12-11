"""Build manual review evidence from the encoded 30 fps film preview, not renderer stills."""
import argparse
import json
import subprocess
from math import ceil
from pathlib import Path
from tempfile import mkdtemp

from PIL import Image, ImageDraw


FPS = 30
ROWS = 4


def review(video, timeline, output, span=None):
    video = Path(video).resolve()
    shots = timeline['shots']
    ids = [s['id'] for s in shots]
    if span:
        first, last = (ids.index(s) for s in (span[0], span[-1]))
        shots = shots[first:last + 1]
    if not shots:
        raise ValueError('empty or reversed preview span')
    offset = round(shots[0]['start'] * FPS)
    count = round(shots[-1]['end'] * FPS) - offset
    probe = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0',
                                    '-show_entries', 'stream=nb_frames,r_frame_rate', '-of', 'json', str(video)])
    stream = json.loads(probe)['streams'][0]
    if stream['r_frame_rate'] != '30/1' or int(stream['nb_frames']) != count:
        raise ValueError(f'{video.name}: expected {count} frames at 30 fps; check timeline and span')

    rows = []
    for shot in shots:
        # Film.shot_at uses frame time, while part/span cuts use round().

        start = max(offset, ceil(shot['start'] * FPS - 1e-9))
        stop = min(offset + count, ceil(shot['end'] * FPS - 1e-9))
        if start >= stop:
            raise ValueError(f"no sampled preview frame belongs to {shot['id']}")
        frames = sorted({start + (stop - start) * j // 6 for j in (1, 3, 5)})
        rows.append((shot['id'], frames))

    Path(output).mkdir(parents=True, exist_ok=True)
    out = Path(mkdtemp(prefix=video.stem + '_', dir=output)).resolve()
    frames = [n for _, row in rows for n in row]
    # A filter file avoids the Windows command-line length limit on long films.
    filt = out / 'select.txt'
    filt.write_text('select=' + '+'.join(f'eq(n\\,{n-offset})' for n in frames), encoding='ascii')
    subprocess.run(['ffmpeg', '-v', 'error', '-i', str(video), '-map', '0:v:0', '-/vf', filt.name,
                    '-fps_mode', 'vfr', 'frame_%06d.png'], cwd=out, check=True)
    if len(list(out.glob('frame_*.png'))) != len(frames):
        raise ValueError(f'incomplete decode in {out}')
    ordinal = 0
    for i in range(0, len(rows), ROWS):
        page = rows[i:i + ROWS]
        sheet = Image.new('RGB', (1440, 298 * len(page)))
        draw = ImageDraw.Draw(sheet)
        for r, (sid, samples) in enumerate(page):
            for c, n in enumerate(samples):
                ordinal += 1
                path = out / f'frame_{ordinal:06d}.png'
                with Image.open(path) as im:
                    im.thumbnail((480, 270), Image.Resampling.LANCZOS)
                    x, y = 480*c, 298*r
                    sheet.paste(im, (x, y))
                draw.text((x+4, y+274), f'{sid} | film {n/FPS:.3f}s | clip {(n-offset)/FPS:.3f}s | {path.name}', fill='white')
        sheet.save(out / f'sheet_{i//ROWS+1:03d}.jpg', quality=92)
    print(f'Decoded review: {out} ({len(rows)} shots). Open sheets and native PNGs; manual judgement required.')
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video', type=Path)
    parser.add_argument('timeline', type=Path)
    parser.add_argument('--span', nargs=2, metavar=('FIRST', 'LAST'))
    parser.add_argument('--out', type=Path, default=Path('build/preview_review'))
    args = parser.parse_args()
    review(args.video, json.loads(args.timeline.read_text(encoding='utf-8')), args.out, args.span)
