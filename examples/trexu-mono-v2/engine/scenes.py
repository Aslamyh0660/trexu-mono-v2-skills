# -*- coding: utf-8 -*-
"""TREXU MONO v2 · timeline composer, preview and parallel frame renderer (vertical 1080x1920, 120 s)."""
import sys, os, time
sys.path.insert(0, '/workspace/work/trexu-mono-v2')
from v2lib import *
import scenes_a
import scenes_b
import trans2 as T

DUR_V2 = 120.0
NRUN = int(round(DUR_V2 * FPS))     # 3600

SCENES = [scenes_a.s01, scenes_a.s02, scenes_a.s03, scenes_a.s04, scenes_a.s05,
          scenes_a.s06, scenes_a.s07, scenes_a.s08, scenes_a.s09, scenes_a.s10,
          scenes_b.s11, scenes_b.s12, scenes_b.s13, scenes_b.s14, scenes_b.s15,
          scenes_b.s16, scenes_b.s17, scenes_b.s18, scenes_b.s19]

BOUNDS = [0.0, 4.42, 8.66, 14.82, 19.94, 25.18, 30.34, 35.44, 40.40, 45.54, 51.36,
          58.48, 63.90, 71.14, 81.02, 87.48, 100.74, 109.84, 116.48, 120.0]


def compose(t):
    if t >= BOUNDS[-1]:
        t = BOUNDS[-1] - 1e-4
    for k, (kind, pre, post, arg) in enumerate(T.TWIN, start=1):
        at = BOUNDS[k]
        if at - pre <= t < at + post:
            A = SCENES[k - 1](t)
            B = SCENES[k](t)
            fn = T.TRANS[kind]
            if kind == 'typemask':
                return fn(A, B, t, at, arg)
            return fn(A, B, t, at)
    for i in range(len(SCENES)):
        if BOUNDS[i] <= t < BOUNDS[i + 1]:
            return SCENES[i](t)
    return SCENES[-1](t)


FRAME_DIR = '/workspace/work/trexu-mono-v2/frames'


def render_one(args):
    f, outdir = args
    t = f / FPS
    try:
        img = compose(t)
        img.save(os.path.join(outdir, 'f_%04d.png' % f), compress_level=1)
        return (f, None)
    except Exception:
        import traceback
        return (f, traceback.format_exc())


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'preview'
    if mode == 'preview':
        os.makedirs('/workspace/work/trexu-mono-v2/preview', exist_ok=True)
        for a in sys.argv[2:]:
            t = float(a)
            t0 = time.time()
            img = compose(t)
            p = '/workspace/work/trexu-mono-v2/preview/p_%06.2f.png' % t
            img.save(p)
            print('t=%.2f  %.0f ms  %s' % (t, (time.time() - t0) * 1000, p), flush=True)
    else:
        os.makedirs(FRAME_DIR, exist_ok=True)
        f0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
        f1 = int(sys.argv[3]) if len(sys.argv) > 3 else NRUN
        frames = list(range(f0, f1))
        from multiprocessing import Pool
        nproc = int(os.environ.get('NPROC', '4'))
        t0 = time.time()
        done = 0
        with Pool(nproc) as pool:
            for f, err in pool.imap_unordered(render_one, [(f, FRAME_DIR) for f in frames], chunksize=6):
                done += 1
                if err:
                    print('ERR frame', f, '\n' + err, flush=True)
                elif done % 100 == 0:
                    print('done %d / %d  (%.0fs)' % (done, len(frames), time.time() - t0), flush=True)
        print('ALL DONE %.1fs' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
