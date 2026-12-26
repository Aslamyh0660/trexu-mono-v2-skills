#!/usr/bin/env python3
"""TREXU MONO v2.1 · transition QA (run before every full render).

Catches the two failure classes Hossein flagged:
  1. BACKTRACK — inside a transition the frame gets closer to the OUTGOING scene again
     (e.g. the next page covers $64.6B, then $64.6B flashes back, then it snaps forward).
  2. SNAP      — a hard jump: one frame-to-frame change far bigger than its neighbours,
     or a jump at the window edge (transition does not end exactly on the incoming scene).

Usage:  python tools/check_transitions.py path/to/engine composer_module [--only 4,9]
The composer module must expose SCENES, BOUNDS, TWIN [(kind, pre, post, arg)], compose(t), FPS (or import it).
Exit code 1 if any boundary fails.  Writes qa/transition_<k>.jpg strips for eyeballing.
"""
import sys, os, importlib
import numpy as np
from PIL import Image

eng, modname = sys.argv[1], sys.argv[2]
only = None
if '--only' in sys.argv:
    only = {int(x) for x in sys.argv[sys.argv.index('--only') + 1].split(',')}
sys.path.insert(0, eng)
M = importlib.import_module(modname)
FPS = getattr(M, 'FPS', 30)
TW = getattr(M, 'TWIN', None) or M.T.TWIN


def small(im):
    return np.asarray(im.convert('L').resize((192, int(192 * im.height / im.width))), np.float32)


os.makedirs('qa', exist_ok=True)
bad = 0
for k, (kind, pre, post, arg) in enumerate(TW, start=1):
    if only and k not in only:
        continue
    at = M.BOUNDS[k]
    f0 = int(np.floor((at - pre) * FPS)) - 1
    f1 = int(np.ceil((at + post) * FPS)) + 1
    dA, dB, steps, thumbs = [], [], [], []
    prev = None
    for f in range(f0, f1 + 1):
        t = f / FPS
        img = M.compose(t)
        s = small(img)
        a = small(M.SCENES[k - 1](t)); b = small(M.SCENES[k](t))
        dA.append(float(np.mean(np.abs(s - a)))); dB.append(float(np.mean(np.abs(s - b))))
        if prev is not None:
            steps.append(float(np.mean(np.abs(s - prev))))
        prev = s
        thumbs.append(img.resize((240, int(240 * img.height / img.width))))
    msgs = []
    # progress towards B: 0 at start, 1 at end
    prog = [da / (da + db + 1e-6) for da, db in zip(dA, dB)]
    for i in range(2, len(prog)):
        if prog[i] < max(prog[:i]) - 0.25:
            msgs.append('BACKTRACK at %.2fs (back to outgoing scene)' % ((f0 + i) / FPS)); break
    if dB[-1] > 4.0:
        msgs.append('does not land on incoming scene (residual %.1f)' % dB[-1])
    # SNAP = an isolated spike: one frame step much bigger than the frames around it
    for i, st in enumerate(steps):
        nb = [steps[j] for j in (i - 2, i - 1, i + 1, i + 2) if 0 <= j < len(steps)]
        loc = float(np.mean(nb)) + 1e-6
        if st > 3.0 * loc and st > 22:
            msgs.append('SNAP at %.2fs (step %.0f vs neighbours %.0f)' % ((f0 + i + 1) / FPS, st, loc)); break
    if (at + post) - (at - pre) < 0.8 - 1e-6:
        msgs.append('window %.2fs < 0.80s minimum' % (pre + post))
    strip = Image.new('RGB', (240 * min(10, len(thumbs)), thumbs[0].height * ((len(thumbs) + 9) // 10)))
    for i, th in enumerate(thumbs):
        strip.paste(th, ((i % 10) * 240, (i // 10) * th.height))
    strip.save('qa/transition_%02d_%s.jpg' % (k, kind), quality=78)
    status = 'OK ' if not msgs else 'FAIL'
    bad += bool(msgs)
    print('%s #%02d %-9s @%.2fs  %s' % (status, k, kind, at, '; '.join(msgs)), flush=True)
sys.exit(1 if bad else 0)
