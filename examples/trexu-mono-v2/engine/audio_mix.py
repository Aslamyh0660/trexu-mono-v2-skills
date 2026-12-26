# [v2.1] DEPRECATED MUSIC: the synthesized pad/tick/sub-pulse bed in this file was rejected by Hossein.
# Keep only the SFX event list + loudness/master code; take music from real licensed tracks via tools/mix_music.py
# (see skills/music-sfx). Set USE_SYNTH_BED = False.
USE_SYNTH_BED = False
# -*- coding: utf-8 -*-
"""TREXU MONO v2 · audio: voice-first mix, warm minimal editorial pulse bed, paper/print SFX, -14 LUFS master (48k stereo)."""
import os, sys, math, subprocess, json, wave
import numpy as np

SR = 48000
DUR = 120.0
NS = int(SR * DUR)
VOICE_NPY = '/workspace/work/trexu-monolith/audio/voice_proc.npy'
SFX_DIR = '/workspace/repos/one-take-motion-mono-skills/assets/sfx/'
OUT_DIR = '/workspace/work/trexu-mono-v2/audio'
os.makedirs(OUT_DIR, exist_ok=True)


def db(x):
    return 20.0 * math.log10(max(1e-12, float(x)))


# ------------------------------------------------------------------ voice
voice = np.load(VOICE_NPY).astype(np.float32)
if len(voice) < NS:
    voice = np.vstack([voice, np.zeros((NS - len(voice), 2), np.float32)])
voice = voice[:NS].copy()

# speech mask (raw energy envelope)
k = int(0.030 * SR)
sq = (voice ** 2).mean(axis=1)
env = np.sqrt(np.maximum(1e-12, np.convolve(sq, np.ones(k) / k, mode='same')))
speech = env > 10 ** (-38 / 20.0)
voice_active = math.sqrt(float((voice[speech] ** 2).mean()))
print('voice active RMS %.2f dBFS | peak %.2f dBFS | active %.2f' % (db(voice_active), db(float(np.abs(voice).max())), speech.mean()))

# ------------------------------------------------------------------ warm minimal editorial pulse bed
tt = np.arange(NS, dtype=np.float64) / SR
BEAT = 0.75  # 80 BPM
# warm low pad (C2 + G2 + soft thirds), slow breathing
pad = (0.50 * np.sin(2 * np.pi * 65.41 * tt + 0.3) +
       0.28 * np.sin(2 * np.pi * 98.00 * tt + 1.1) +
       0.16 * np.sin(2 * np.pi * 130.81 * tt + 2.0) +
       0.10 * np.sin(2 * np.pi * 196.00 * tt + 0.7))
lfo = 0.72 + 0.28 * np.sin(2 * np.pi * 0.085 * tt - 1.2)
pad = pad * lfo
# gentle low-pass (one-pole x2) for warmth
def onepole(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    y = np.empty_like(x)
    acc = 0.0
    # vectorised via lfilter-like recursion in chunks is slow; use FFT brickwall instead
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    H = 1.0 / (1.0 + (f / fc) ** 2.0)
    return np.fft.irfft(X * H, n=len(x))

pad = onepole(pad, 220.0)
pad /= (np.std(pad) + 1e-9)

# soft brush tick on 8th notes (very quiet, paper-like)
rng = np.random.default_rng(77)
tick_noise = rng.normal(0, 1, NS)
X = np.fft.rfft(tick_noise)
f = np.fft.rfftfreq(NS, 1.0 / SR)
H = np.exp(-((f - 2600.0) / 900.0) ** 2) + 0.35 * np.exp(-((f - 800.0) / 300.0) ** 2)
tick_band = np.fft.irfft(X * H, n=NS)
env_tick = np.zeros(NS)
step = BEAT / 2.0
for i in range(int(DUR / step)):
    i0 = int(i * step * SR)
    n = int(0.045 * SR)
    if i0 + n > NS:
        break
    e = np.exp(-np.arange(n) / (0.010 * SR)) * (0.65 if i % 2 == 0 else 0.42)
    env_tick[i0:i0 + n] = np.maximum(env_tick[i0:i0 + n], e)
tick = tick_band * env_tick
tick /= (np.std(tick) + 1e-9)

# soft sub thump every 2 beats (bar pulse)
thump = np.zeros(NS)
for i in range(int(DUR / (BEAT * 2))):
    i0 = int(i * BEAT * 2 * SR)
    n = int(0.36 * SR)
    if i0 + n > NS:
        break
    ts = np.arange(n) / SR
    freq = 52.0 + 20.0 * np.exp(-ts / 0.05)
    ph = 2 * np.pi * np.cumsum(freq) / SR
    e = np.exp(-ts / 0.09) * np.clip(ts / 0.006, 0, 1) * (0.9 if i % 4 == 0 else 0.62)
    thump[i0:i0 + n] += (np.sin(ph) * e).astype(np.float64)
thump /= (np.std(thump) + 1e-9)

# room tone (paper air)
room = rng.normal(0, 1, NS)
room = onepole(room, 480.0)
room /= (np.std(room) + 1e-9)

bed = 0.62 * pad + 0.20 * tick + 0.34 * thump + 0.30 * room
# make bed active level target: 20.0 dB below voice active RMS
bed = bed.astype(np.float32)
bed_rms = math.sqrt(float((bed ** 2).mean()))
bed_gain = voice_active * (10 ** (-20.0 / 20.0)) / (bed_rms + 1e-12)
bed = bed * bed_gain
bed_st = np.stack([bed, bed], axis=1) * (1.0 if USE_SYNTH_BED else 0.0)   # [v2.1] off; add a real licensed track instead

# ------------------------------------------------------------------ SFX
def load_sfx(name):
    p = os.path.join(SFX_DIR, name + '.mp3')
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float32).copy()

_cache = {}
def sfx(name):
    if name not in _cache:
        _cache[name] = load_sfx(name)
    return _cache[name]

EV = []
def ev(t, name, gain=0.2, pan=0.0):
    EV.append((float(t), name, float(gain), float(pan)))

# ---- B1 0–4.42
ev(0.00, 'whoosh-soft', 0.24); ev(0.30, 'impact', 0.30); ev(0.34, 'transition-hit', 0.14)
ev(2.10, 'pop', 0.20); ev(2.62, 'swish', 0.18); ev(3.86, 'impact-alt', 0.32); ev(3.87, 'transition-hit', 0.15)
# ---- T1 press 4.42 / B2
ev(4.18, 'swoosh', 0.26); ev(4.40, 'impact', 0.20)
ev(4.72, 'pop-high', 0.24); ev(5.34, 'pop', 0.22); ev(5.74, 'swish', 0.18)
ev(7.00, 'pop', 0.20); ev(7.52, 'swish', 0.18)
# ---- T2 tear 8.66 / B3
ev(8.38, 'swish', 0.26); ev(8.64, 'impact-alt', 0.20)
ev(9.60, 'pop', 0.20); ev(9.94, 'tick', 0.16); ev(10.30, 'tick-alt', 0.16); ev(10.66, 'pop', 0.18)
ev(11.02, 'tick', 0.16); ev(11.06, 'swish', 0.18); ev(12.52, 'click-soft', 0.26)
ev(13.62, 'impact', 0.32); ev(13.63, 'transition-hit', 0.15)
# ---- T3 invert 14.82 / B4
ev(14.78, 'impact-alt', 0.28); ev(14.84, 'transition-hit', 0.18)
ev(15.00, 'pop-high', 0.26); ev(16.58, 'pop', 0.24); ev(18.22, 'pop-high-alt', 0.24); ev(19.55, 'riser-short', 0.20)
# ---- T4 typemask 19.94 / B5
ev(19.92, 'impact', 0.32); ev(19.93, 'whoosh', 0.20)
ev(20.02, 'pop', 0.22); ev(21.44, 'pop', 0.18)
for i in range(12):
    ev(21.50 + i * 0.21, 'tick' if i % 2 == 0 else 'tick-alt', 0.11)
ev(23.44, 'pop', 0.20); ev(23.98, 'swish', 0.18); ev(24.95, 'riser-short', 0.18)
# ---- T5 dot 25.18 / B6
ev(25.14, 'whoosh', 0.24); ev(25.18, 'transition-hit', 0.13)
ev(26.00, 'pop', 0.20); ev(26.26, 'pop-high', 0.18); ev(26.52, 'pop-alt', 0.18); ev(26.78, 'click-soft', 0.20)
ev(26.92, 'pop', 0.20); ev(28.30, 'swish', 0.18); ev(29.32, 'pop', 0.18)
# ---- T6 shred 30.34 / B7
ev(30.10, 'swoosh', 0.22); ev(30.32, 'swish', 0.24); ev(30.34, 'transition-hit', 0.13)
ev(30.62, 'typing', 0.20); ev(31.42, 'typing-alt', 0.16); ev(32.00, 'impact', 0.34); ev(32.01, 'transition-hit', 0.16)
ev(32.58, 'pop', 0.20); ev(33.42, 'click-soft', 0.16); ev(34.72, 'pop', 0.16)
# ---- T7 bleed 35.44 / B8
ev(35.10, 'whoosh', 0.22); ev(35.42, 'impact-alt', 0.20)
ev(36.16, 'pop', 0.18); ev(37.00, 'impact', 0.32); ev(37.01, 'transition-hit', 0.16)
ev(37.84, 'impact-alt', 0.30); ev(38.06, 'pop', 0.20); ev(38.30, 'pop-high', 0.20); ev(39.30, 'pop', 0.20)
# ---- T8 invert 40.40 / B9
ev(40.20, 'whoosh', 0.20); ev(40.40, 'impact-alt', 0.26)
ev(40.86, 'pop', 0.18); ev(41.10, 'swish', 0.14)
for i in range(12):
    ev(41.18 + i * 0.255, 'tick' if i % 2 == 0 else 'tick-alt', 0.14)
ev(44.15, 'ding', 0.26); ev(44.16, 'pop-high', 0.22); ev(44.80, 'pop', 0.20); ev(45.00, 'pop', 0.18)
# ---- T9 press 45.54 / B10
ev(45.30, 'swoosh', 0.24); ev(45.52, 'impact', 0.20)
ev(46.36, 'pop', 0.22); ev(47.42, 'pop-high', 0.24); ev(48.66, 'swish', 0.18)
ev(49.00, 'coin', 0.18); ev(49.50, 'coin-alt', 0.18); ev(50.00, 'coin', 0.16)
ev(49.28, 'pop', 0.20); ev(49.78, 'pop-high', 0.24); ev(50.46, 'chime', 0.24)
# ---- T10 typemask 51.36 / B11
ev(51.10, 'whoosh', 0.22); ev(51.34, 'impact', 0.30)
ev(51.86, 'pop', 0.18)
for i in range(8):
    ev(52.66 + i * 0.14, 'tick' if i % 2 == 0 else 'tick-alt', 0.11)
ev(53.50, 'ding', 0.28); ev(53.51, 'pop-high', 0.22)
ev(54.45, 'swish', 0.16); ev(55.00, 'pop', 0.18); ev(55.86, 'pop-high', 0.22)
ev(57.58, 'impact', 0.32); ev(57.59, 'transition-hit', 0.15); ev(57.90, 'pop', 0.18)
# ---- T11 misreg 58.48 / B12
ev(58.22, 'swoosh', 0.22); ev(58.46, 'swish', 0.22); ev(58.48, 'transition-hit', 0.16)
ev(58.56, 'pop-high', 0.24); ev(58.86, 'pop', 0.16); ev(59.30, 'swish', 0.16); ev(59.52, 'pop', 0.22)
ev(60.92, 'pop', 0.18); ev(62.05, 'impact-alt', 0.34); ev(62.06, 'transition-hit', 0.15); ev(62.45, 'pop', 0.16)
# ---- T12 tear 63.90 / B13
ev(63.62, 'swish', 0.24); ev(63.88, 'impact-alt', 0.20)
ev(64.30, 'pop', 0.20); ev(64.72, 'swish', 0.18); ev(66.02, 'pop-high', 0.24); ev(66.76, 'pop', 0.22); ev(68.02, 'pop-high-alt', 0.24)
# ---- T13 press 71.14 / B14
ev(70.90, 'swoosh', 0.22); ev(71.12, 'impact', 0.18)
ev(71.32, 'pop', 0.20); ev(71.62, 'pop', 0.20); ev(71.84, 'pop', 0.18); ev(73.80, 'pop', 0.18); ev(74.50, 'swish', 0.16)
ev(75.90, 'pop-high', 0.24); ev(76.96, 'pop', 0.22); ev(77.72, 'pop', 0.20); ev(78.38, 'swish', 0.16)
ev(78.98, 'pop-high', 0.22); ev(79.50, 'swish', 0.16)
# ---- T14 invert 81.02 / B15
ev(80.80, 'whoosh', 0.20); ev(81.02, 'impact-alt', 0.26)
ev(81.90, 'pop', 0.16); ev(82.88, 'pop', 0.20)
for i in range(6):
    ev(83.50 + i * 0.30, 'tick' if i % 2 == 0 else 'pop-alt', 0.15)
ev(85.10, 'pop-high', 0.22); ev(86.50, 'pop', 0.22); ev(86.90, 'swish', 0.18)
# ---- T15 typemask 87.48 / B16
ev(87.20, 'whoosh', 0.22); ev(87.46, 'impact', 0.30)
ev(88.14, 'pop', 0.20); ev(89.52, 'pop-high', 0.26); ev(90.00, 'swish', 0.18); ev(91.66, 'pop', 0.20)
ev(94.96, 'pop', 0.22); ev(95.74, 'pop', 0.20); ev(96.44, 'pop', 0.20); ev(97.18, 'pop-alt', 0.20); ev(98.28, 'pop-high', 0.22)
for i, t0 in enumerate([95.30, 96.05, 96.78, 97.50, 98.60]):
    ev(t0, 'tick' if i % 2 == 0 else 'tick-alt', 0.11)
ev(99.54, 'pop', 0.20); ev(99.88, 'swish', 0.18); ev(100.35, 'riser-short', 0.20)
# ---- T16 bleed 100.74 / B17
ev(100.70, 'whoosh', 0.24); ev(100.74, 'transition-hit', 0.13)
ev(101.16, 'pop', 0.18)
for i in range(5):
    ev(101.55 + i * 0.17, 'tick' if i % 2 == 0 else 'tick-alt', 0.15)
ev(103.42, 'pop', 0.18); ev(103.44, 'swish', 0.18); ev(105.92, 'pop', 0.18)
for k2 in range(6):
    ev(105.30 + k2 * 0.22, 'swish', 0.11, pan=(-0.25 + 0.1 * k2))
ev(107.90, 'swish', 0.16); ev(108.32, 'pop-high', 0.24); ev(108.64, 'chime', 0.24)
# ---- T17 dot 109.84 / B18
ev(109.60, 'swoosh', 0.22); ev(109.82, 'whoosh', 0.22); ev(109.84, 'transition-hit', 0.13)
ev(110.20, 'pop', 0.18)
for i, t0 in enumerate([111.20, 111.70, 112.20, 112.70]):
    ev(t0, 'tick' if i % 2 == 0 else 'tick-alt', 0.11)
ev(112.84, 'pop-high', 0.24); ev(114.64, 'pop', 0.22); ev(115.06, 'swish', 0.18)
# ---- T18 tear 116.48 / B19
ev(116.20, 'swish', 0.24); ev(116.46, 'impact-alt', 0.20)
ev(117.36, 'pop', 0.20); ev(117.55, 'pop-high', 0.24); ev(117.90, 'pop', 0.18)
ev(119.12, 'impact-alt', 0.26); ev(119.13, 'transition-hit', 0.13); ev(119.30, 'swish', 0.16); ev(119.85, 'chime', 0.26)

print('sfx events:', len(EV))

def pan_gains(p):
    th = (max(-1.0, min(1.0, p)) + 1.0) * math.pi / 4.0
    return math.cos(th), math.sin(th)

sfx_mix = np.zeros((NS, 2), np.float32)
for (t, name, gain, pan) in EV:
    a = sfx(name)
    i0 = int(round(t * SR))
    if i0 >= NS:
        continue
    if i0 < 0:
        a = a[-i0:]; i0 = 0
    n = min(len(a), NS - i0)
    if n <= 0:
        continue
    gl, gr = pan_gains(pan)
    sfx_mix[i0:i0 + n, 0] += a[:n, 0] * gain * gl * 1.4142
    sfx_mix[i0:i0 + n, 1] += a[:n, 1] * gain * gr * 1.4142
# normalise sfx peak to -12 dBFS pre-master (restrained, never masks voice)
pk = float(np.abs(sfx_mix).max())
sfx_mix *= (10 ** (-12.0 / 20.0)) / max(pk, 1e-9)
print('sfx mixed peak %.2f dBFS' % db(float(np.abs(sfx_mix).max())))

pre = voice + bed_st + sfx_mix
# safety headroom before loudnorm
peak = float(np.abs(pre).max())
if peak > 0.97:
    pre *= 0.97 / peak
pcm = (np.clip(pre, -1, 1) * 32767).astype('<i2')

def write_wav(path, pcm16, sr=SR):
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(pcm16.tobytes())

pre_path = os.path.join(OUT_DIR, 'premaster.wav')
write_wav(pre_path, pcm)


def measure_loudnorm(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af',
                        'loudnorm=I=-14:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True)
    out = r.stderr
    js = out[out.rfind('{'):out.rfind('}') + 1]
    return json.loads(js)


def measure_ebur(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True)
    out = r.stderr
    i = out.rfind('Integrated loudness:')
    seg = out[i:]
    I = None; TP = None
    for ln in seg.splitlines():
        if 'I:' in ln and 'LUFS' in ln and I is None:
            I = float(ln.split('I:')[1].split('LUFS')[0])
        if 'Peak:' in ln and 'dBFS' in ln and TP is None:
            TP = float(ln.split('Peak:')[1].split('dBFS')[0])
    return I, TP


# ------------------------------------------------------------------ master: 2-3 passes to hit -14.0 LUFS, TP <= -1.0 dBTP
cur = pre_path
final_path = os.path.join(OUT_DIR, 'final_master.wav')
stats = []
for it in range(5):
    d = measure_loudnorm(cur)
    I_in = float(d['input_i']); tp_in = float(d['input_tp'])
    print('pass %d measure: I=%.2f TP=%.2f LRA=%.2f' % (it, I_in, tp_in, float(d['input_lra'])))
    gain = -14.0 - I_in
    if it == 0:
        af = 'volume=%.3fdB,alimiter=level_in=1:level_out=1:limit=0.850:attack=5:release=80:level=disabled' % gain
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', cur, '-af', af, '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_s16le', final_path], check=True)
        cur = final_path
    else:
        if abs(gain) < 0.02 and tp_in <= -1.05:
            break
        # apply residual gain only (limiter already in place)
        af = 'volume=%.3fdB,alimiter=level_in=1:level_out=1:limit=0.850:attack=5:release=80:level=disabled' % gain
        tmp = os.path.join(OUT_DIR, 'final_master_tmp.wav')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', cur, '-af', af, '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_s16le', tmp], check=True)
        os.replace(tmp, final_path)
        cur = final_path
    I2, TP2 = measure_ebur(final_path)
    stats.append((I2, TP2))
    print('  -> final I=%.2f LUFS, TP=%.2f dBFS' % (I2, TP2))
    if abs(I2 + 14.0) < 0.06 and TP2 <= -1.0:
        break

I_f, TP_f = measure_ebur(final_path)
print('FINAL MASTER: %.2f LUFS, true peak %.2f dBFS, duration check' % (I_f, TP_f))
json.dump({'integrated_lufs': I_f, 'true_peak': TP_f}, open(os.path.join(OUT_DIR, 'master_stats.json'), 'w'))
print('wrote', final_path)
