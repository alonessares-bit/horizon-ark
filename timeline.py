"""Look up a film frame and its Blender camera. Standard library only."""
import argparse
import csv
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'studio'))
from edit import shots

FPS = 24
COUNT = sum(s.count for s in shots)


def cuts():
    start = 0
    for shot in shots:
        yield start, shot
        start += shot.count


def frame_info(frame):
    for start, shot in cuts():
        offset = frame - start
        if 0 <= offset < shot.count:
            x, y, z, a, b, c, focal, focus, stop, roll, ev = shot.pose(offset / (shot.count - 1))
            return dict(shot=shot.name, cue=shot.note, film_frame=frame,
                        seconds=frame / FPS, scene_frame=shot.phase + offset,
                        geometry=f'studio/{shot.scene}.py',
                        camera='studio/entry.py' if shot.name.startswith('V') else 'studio/edit.py',
                        position_m=[x, y, z], aim_m=[a, b, c], lens_mm=focal,
                        focus_m=(focus if focus > 0 else max(.1, math.dist((x,y,z), (a,b,c)) + focus)) if stop > 0 else None,
                        f_stop=stop if stop > 0 else None, roll_deg=roll, relative_exposure_ev=ev)
    raise ValueError('Frame outside the film')


def check():
    manifest = ROOT / 'CHECKSUMS.sha256'
    for line in manifest.read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ', 1)
        with (ROOT / name).open('rb') as f:
            if hashlib.file_digest(f, 'sha256').hexdigest() != expected:
                raise ValueError(f'File differs from published sources: {name}')
    with (ROOT / 'qa/shots.csv').open(encoding='utf-8-sig', newline='') as f:
        for row, (start, shot) in zip(csv.DictReader(f), cuts(), strict=True):
            if (row['shot'], int(row['frames']), round(float(row['start']) * FPS),
                round(float(row['end']) * FPS)) != (shot.name, shot.count, start, start + shot.count):
                raise ValueError(f'Cut mismatch for {shot.name}')
            if not (ROOT / 'studio' / (shot.scene + '.py')).is_file():
                raise FileNotFoundError(shot.scene)
    for frame in range(COUNT):
        details = frame_info(frame)
        json.dumps(details, allow_nan=False)
        if details['lens_mm'] <= 0 or details['position_m'] == details['aim_m']:
            raise ValueError(f'Invalid camera at frame {frame}')
    print(f'Files and camera paths OK | {len(shots)} shots | {COUNT} frames | {COUNT/FPS:g} seconds')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group()
    group.add_argument('--at', type=Decimal, help='Time in seconds, including fractions')
    group.add_argument('--frame', type=int, help='Zero-based frame in the finished edit')
    group.add_argument('--check', action='store_true', help='Verify hashes, cut points and camera data')
    args = p.parse_args()
    if args.check:
        check()
        return
    frame = args.frame
    if args.at is not None:
        if not args.at.is_finite() or not 0 <= args.at < Decimal(COUNT) / FPS:
            p.error(f'Expected a time in [0, {COUNT/FPS:g}) seconds')
        frame = int(args.at * FPS)
    if frame is not None:
        if not 0 <= frame < COUNT:
            p.error(f'Expected frame 0..{COUNT-1}')
        print(json.dumps(frame_info(frame), indent=2, ensure_ascii=False))
        return
    for start, shot in cuts():
        print(f'{start/FPS:6.2f}s  {start:4}  {shot.name}  {shot.scene:12}  {shot.note}')


if __name__ == '__main__':
    main()
