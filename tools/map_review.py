"""Produce four production-camera views per layout for human review. Run as python -m tools.map_review."""
import argparse
from pathlib import Path
from types import SimpleNamespace

from PIL import Image, ImageDraw

from stickman import locations as LOC
from stickman.engine import Film


def proof(name, mood, out):
    loc_id = f'{name}_{mood}'
    loc = LOC.get(loc_id)
    kit = LOC.angle_kit(name)
    if len(set(kit)) != 4 or len(kit) != 4 or kit[0] != 'eye':
        raise ValueError(f'{name}: invalid angle kit {kit}')
    actor = dict(who='teen_boy_spiky', x=960, y=loc.floor_y + 60)
    reference = f'auto height, feet (960, {actor["y"]})'
    if 'meeting' in loc.spots:
        actor = dict(who='teen_boy_spiky', spot='meeting')
        reference = 'meeting spot (projected scale)'
    elif 'driver' in loc.spots:
        actor = dict(who='teen_boy_spiky', spot='driver')
        reference = 'driver spot (seat scale)'
    shots = [dict(id=a, loc=loc_id, angle=a, actors=[actor]) for a in kit]
    timeline = dict(lines=[], shots=[dict(id=a, start=i, end=i+1) for i, a in enumerate(kit)])
    film = Film(SimpleNamespace(SHOTS=shots, VOICES={}), scale=.5, timeline=timeline)
    sheet = Image.new('RGB', (1920, 1140))
    draw = ImageDraw.Draw(sheet)
    for i, angle in enumerate(kit):
        frame = Image.fromarray(film.frame(T=i+.5)[..., ::-1])
        x, y = i%2 * 960, i//2 * 570
        sheet.paste(frame, (x, y))
        draw.text((x+8, y+546), f'{loc_id} #{angle} | teen_boy_spiky, {reference}', fill='white')
    sheet.save(out / f'{loc_id}.jpg', quality=94)
    LOC.release(set())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offset', type=int, default=0, help='skip N layouts in sorted registry order')
    parser.add_argument('--limit', type=int, help='maximum layouts (default: all remaining)')
    parser.add_argument('--mood', default='day')
    parser.add_argument('--out', type=Path, default=Path('build/map_review'))
    args = parser.parse_args()
    names = sorted(LOC.LAYOUTS)
    if not 0 <= args.offset < len(names) or (args.limit is not None and args.limit < 1):
        parser.error('offset outside registry or non-positive limit')
    batch = names[args.offset:][:args.limit]
    if not LOC.exists(f'{batch[0]}_{args.mood}'):
        parser.error(f'unknown mood: {args.mood}')
    args.out.mkdir(parents=True, exist_ok=True)
    for i, name in enumerate(batch, args.offset+1):
        proof(name, args.mood, args.out)
        print(f'{i}/{len(names)}: {args.out / (name + "_" + args.mood + ".jpg")}', flush=True)


if __name__ == '__main__':
    main()
