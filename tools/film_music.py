"""The music of the film, written here, and the joining of everything. python3 tools/film_music.py -> long-drive.mp4      --music: only the tune
The melody is the one the radio plays at the tea stall."""
import numpy as np, subprocess, sys
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; BPM = 84; B = 60 / BPM; D = 'work/film/'; rng = np.random.default_rng(4); CUT = [('rain', 6), ('wet', 4), ('lean', 4), ('bars', 4), ('flags', 4), ('sun', 4), ('fall', 4), ('stall', 4), ('chai', 8), ('dog', 4), ('card', 8)]; AT = np.cumsum([0] + [n for _, n in CUT]); TOTAL = AT[-1] * B; N = int(TOTAL * SR)
buf = {k: np.zeros((N + SR * 6, 2)) for k in ('drum', 'shake', 'bass', 'gtr', 'flute', 'pad')}; T = lambda s: np.arange(int(s * SR)) / SR; flt = lambda x, kind, f, o=2: sosfilt(butter(o, f, kind, fs=SR, output='sos'), x); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(bus, beat, x, g=1., pan=0.): i = max(0, int(beat * B * SR)); x = x[:max(0, len(buf[bus]) - i)]; buf[bus][i:i + len(x), 0] += x * g * np.sqrt((1 - pan) / 2) * 1.414; buf[bus][i:i + len(x), 1] += x * g * np.sqrt((1 + pan) / 2) * 1.414
def pluck(m, sec, bright=3200, damp=.9965): # a nylon string
    n = int(sec * SR); per = SR / hz(m) - .5; L = int(per); fr = per - L; y = np.zeros(n + L + 2); y[:L] = flt(rng.uniform(-1, 1, L), 'low', bright, 1); y[:L] -= np.roll(y[:L], int(L * .18)) * .8
    for i in range(L + 2, n, L - 1): a = np.arange(i, i + min(L - 1, n - i)); y[a] += damp * ((1 - fr) * .5 * (y[a - L] + y[a - L - 1]) + fr * .5 * (y[a - L - 1] + y[a - L - 2]))
    y = y[:n]; y = y / (np.abs(y).max() + 1e-9); y = y + .35 * flt(y, 'band', [90, 260]); return y * np.minimum(1, (sec - T(sec)[:n]) * 30)
def flute(m, sec, frm=None, soft=False): # bamboo: a breath, a slide into the note, a slow shake
    t = T(sec); f = hz(m) * (1 if frm is None else (hz(frm) / hz(m)) ** np.exp(-t * 26)); vib = np.clip((t - .22) * 3, 0, 1) * (sec > .5); f = f * (1 + .0065 * vib * np.sin(2 * np.pi * 5.1 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; amp = np.minimum(1, t / .055) * np.minimum(1, (sec - t) / .09) * (1 + .10 * vib * np.sin(2 * np.pi * 5.1 * t + 1)); br = flt(rng.standard_normal(len(t)), 'band', [hz(m) * 1.6, min(9000, hz(m) * 6)]) * (.035 + .16 * np.exp(-t * 26)); return (np.sin(ph) + .26 * np.sin(2 * ph + .4) + .10 * np.sin(3 * ph) + .03 * np.sin(4 * ph) + br) * amp * (.7 if soft else 1)
def low(f0=92, f1=62, d=.55): t = T(d); return np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * 14) + 26 * np.exp(-((t - .10) / .05) ** 2) * .5) / SR) * np.exp(-t * 6.5) * np.minimum(1, t * 900) # the big drum of the pair, pressed with the palm
def high(f=392, d=.28, v=1.): t = T(d); return v * (np.sin(2 * np.pi * f * t) * np.exp(-t * 15) + .55 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t * 24) + .3 * np.sin(2 * np.pi * f * 3.02 * t) * np.exp(-t * 36) + .28 * flt(rng.standard_normal(len(t)), 'band', [1800, 7000]) * np.exp(-t * 130))
def dull(): t = T(.09); return (flt(rng.standard_normal(len(t)), 'band', [350, 1500]) * np.exp(-t * 60))
def shaker(v): t = T(.10); return v * flt(rng.standard_normal(len(t)), 'band', [5200, 12000]) * np.minimum(1, t / .018) * np.exp(-t * 42)
def bass(m, sec): t = T(sec); f = hz(m); return np.tanh(1.3 * (np.sin(2 * np.pi * f * t) + .32 * np.sin(4 * np.pi * f * t) * np.exp(-t * 4))) * np.minimum(1, t * 160) * np.exp(-t * 1.1) * np.minimum(1, (sec - t) * 24)
def pad(ms, sec): t = T(sec); x = sum(np.sin(2 * np.pi * hz(m) * (1 + d) * t + p) / (1 + .3 * i) for i, m in enumerate(ms) for d, p in ((-.0016, .3), (.0017, 1.9), (0, .8))); return flt(x, 'low', 1500) / 6 * np.minimum(1, t / .9) * np.minimum(1, (sec - t) / .8)
CH = {'D': (38, [50, 57, 62, 66, 69]), 'G': (43, [43, 55, 59, 62, 67]), 'C': (36, [48, 55, 60, 64, 67]), 'Am': (45, [45, 57, 60, 64, 69]), 'Bm': (35, [47, 54, 59, 62, 66])}
ST = [0, 2, 4, 5, 7, 9, 10, 12, 14, 16]; note = lambda d: 74 + (ST[(d + 7) % 7] - 12 if d < 0 else ST[d]) # Khamaj on D
P = [[(4, 2), (5, 1), (4, 1), (2, 2), (1, 1), (2, 1)], [(3, 1), (2, 1), (1, 2), (0, 3), (-1, 1)], [(0, 1), (2, 1), (4, 2), (5, 1), (6, 1), (5, 2)], [(4, 1), (3, 1), (2, 1), (1, 1), (0, 4)], [(7, 3), (6, 1), (5, 2), (4, 2)], [(5, 1), (6, 1), (5, 1), (4, 1), (2, 4)], [(3, 2), (4, 1), (3, 1), (2, 1), (1, 1), (2, 2)], [(1, 1), (2, 1), (1, 1), (-1, 1), (0, 4)]]
CHORDS = [('D', 'D'), ('G', 'D'), ('D', 'Am'), ('C', 'D'), ('D', 'G'), ('Am', 'D'), ('G', 'D'), ('C', 'D')]
def strum(beat, ch, g=.5, sec=2.6):
    for i, m in enumerate(CH[ch][1]): put('gtr', beat + i * .035, pluck(m, sec), g * (.9 - .08 * i), -.32 + .12 * i)
def pick(beat, ch, g=.42): # eight soft notes to two beats and two
    ms = CH[ch][1]
    for q, i in enumerate((0, 2, 3, 4)): put('gtr', beat + q / 2, pluck(ms[i], 1.5), g * (1 if q == 0 else .72), -.35 + .1 * i)
def groove(b0, full=True, fill=False):
    for q, v in ((0, 1.), (2.5, .8)) + (((3.5, .45),) if full else ()): put('drum', b0 + q, low(), .9 * v, -.08)
    for q, f, v in ((.5, 392, .55), (1, 294, .75), (1.5, 392, .5), (3, 392, .85), (3.5, 392, .4)): put('drum', b0 + q, high(f, v=v), .42, .18)
    for q in (.75, 1.75, 2.25, 2.75, 3.75): put('drum', b0 + q, dull(), .5 if q % 1 else .3, .1)
    if fill: [put('drum', b0 + 3 + q / 4, high(392 if q % 2 else 330, v=.5 + .12 * q), .42, .2) for q in range(4)]
    for q in range(8): put('shake', b0 + q / 2, shaker(1. if q % 2 else .5), .5, .35 if q % 2 else -.3)
# in the rain: a drone, a few strings, half a tune
put('pad', 0, pad([50, 57, 62], 7.4 * B), .8); strum(0, 'D', .55, 3.4); pick(1, 'D', .34); pick(3, 'G', .34); pick(5, 'D', .3)
was = None
for q, l, d in ((2.5, .5, 4), (3, .5, 5), (3.5, .5, 4), (4, 1.6, 2)): put('flute', q, flute(note(d), l * B * .98, was, True), .34, .06); was = note(d)
[put('drum', 5 + q / 4, high(330 if q < 2 else 392, v=.35 + .16 * q), .4, .15) for q in range(4)]
# on the road
seq = [0, 1, 2, 3, 4, 5, 6, 3, 2, 7]; shot = lambda beat: next(n for (n, _), a, e in zip(CUT, AT, AT[1:]) if a <= beat < e)
for k, p in enumerate(seq):
    b0 = 6 + 4 * k; stall = shot(b0) in ('stall', 'chai', 'dog'); a, c = CHORDS[p]
    if not stall: groove(b0, True, k in (3, 6))
    else: [put('drum', b0 + q, low(), .55, -.08) for q in (0, 2.5)]; [put('drum', b0 + q, high(392, v=.5), .3, .18) for q in (1, 3)]; [put('shake', b0 + q / 2, shaker(.6), .35, .3) for q in range(1, 8, 2)]
    for h, ch in ((0, a), (2, c)): strum(b0 + h, ch, .34 if stall else .42, 1.6); pick(b0 + h, ch, .30); r = CH[ch][0]; put('bass', b0 + h, bass(r + 12 if r < 40 else r, 1.3 * B), .62); put('bass', b0 + h + 1.5, bass((r + 12 if r < 40 else r) + 7 - 12 * (r > 41), .48 * B), .42); put('pad', b0 + h, pad(CH[ch][1][1:4], 2.5 * B), .42)
    q = b0; was = None
    for d, l in P[p]:
        put('flute', q, flute(note(d), l * .5 * B * .98, was, stall), .42, .05)
        if k in (4, 5): put('flute', q, flute(note(max(-1, d - 2)), l * .5 * B * .98, None, True), .17, -.35) # a second voice where it climbs
        was = note(d); q += l * .5
# the road opens: one last time, and home
E0 = int(AT[-2]); strum(E0, 'D', .6, 4.2); groove(E0, True, False); put('pad', E0, pad([50, 57, 62, 66], 8.6 * B), .9); put('bass', E0, bass(38, 2.6 * B), .7); strum(E0 + 2, 'C', .42, 1.6); strum(E0 + 3, 'G', .42, 1.6); put('bass', E0 + 2, bass(48, .9 * B), .5); put('bass', E0 + 3, bass(43, .9 * B), .5); strum(E0 + 4, 'D', .62, 5.); put('bass', E0 + 4, bass(38, 3.4 * B), .75); put('drum', E0 + 4, low(), .9)
for q, i in ((5, 2), (5.5, 3), (6, 4)): put('gtr', E0 + q, pluck(CH['D'][1][i] + 12, 2.6), .32, .2)
was = None
for q, l, d in ((0, 1, 4), (1, .5, 5), (1.5, .5, 4), (2, .5, 3), (2.5, .5, 2), (3, 1, 1), (4, 3.2, 0)): put('flute', E0 + q, flute(note(d), l * B * .98, was), .42, .05); was = note(d)
t = T(2.2); ir = np.stack([flt(rng.standard_normal(len(t)), 'band', [250, 5200]) * np.exp(-t * 3.1) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); wet = buf['flute'] * .42 + buf['gtr'] * .20 + buf['drum'] * .10 + buf['pad'] * .15; gain = {'drum': .85, 'shake': .45, 'bass': .48, 'gtr': .74, 'flute': .62, 'pad': .26}
music = (sum(v * gain[k] for k, v in buf.items()) + np.stack([fftconvolve(wet[:, c], ir[:, c])[:len(wet)] for c in range(2)], 1) * .55)[:N]; music = flt(music.T, 'high', 34).T; music = np.tanh(music / np.percentile(np.abs(music), 99.8) * .85); rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9
if '--music' in sys.argv: (music / np.abs(music).max() * .9).astype('<f4').tofile(D + 'music.f32'); print('music', round(TOTAL, 2), 's', {k: round(float(rms(v[:N] * gain[k])), 4) for k, v in buf.items()}); sys.exit()
game = np.zeros((N + SR, 2)); LOUD = {'rain': 1.35, 'chai': 1.0, 'card': .55, 'stall': .8, 'dog': .8, 'fall': 1.1}
for (name, n), a in zip(CUT, AT): x = np.fromfile(D + name + '.f32', '<f4').reshape(-1, 2).astype(float); L = min(len(x), int((n * B + .10) * SR)); x = x[:L]; f = int(.10 * SR); e = np.ones(L); e[:f] = np.linspace(0, 1, f) ** .5; e[-f:] = np.linspace(1, 0, f) ** .5; i = int(a * B * SR); assert L > n * B * SR - 2000, name + ' is too short'; game[i:i + L] += x * e[:, None] * LOUD.get(name, .8) * min(3., .075 / rms(x))
game = game[:N]; fade = np.minimum(1, (N - np.arange(N)) / (SR * 1.6))[:, None] ** 1.3; lead = np.interp(np.arange(N) / SR / B, [0, 4.6, 6], [.52, .62, 1.])[:, None]; more = np.interp(np.arange(N) / SR / B, [0, 5, 6.2], [1.7, 1.5, 1.])[:, None]; mix = (music / rms(music) * .115 * lead + game * .62 * more) * fade; # the rain has the first word mix = np.tanh(mix * 1.3); (mix / np.abs(mix).max() * .9).astype('<f4').tofile(D + 'mix.f32')
v = ''.join(f"[{i}]trim=end_frame={round(AT[i + 1] * B * 60) - round(AT[i] * B * 60)},setpts=PTS-STARTPTS[v{i}];" for i in range(len(CUT))) + ''.join(f'[v{i}]' for i in range(len(CUT))) + f"concat=n={len(CUT)}:v=1:a=0,fade=t=out:st={TOTAL - .7:.2f}:d=0.7,format=yuv420p[v]"; run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
run(*[q for n, _ in CUT for q in ('-i', D + n + '.mp4')], '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', D + 'mix.f32', '-filter_complex', v, '-map', '[v]', '-map', f'{len(CUT)}:a', '-c:v', 'libx264', '-crf', '22', '-maxrate', '18M', '-bufsize', '36M', '-preset', 'medium', '-profile:v', 'high', '-r', '60', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '256k', '-t', f'{TOTAL:.3f}', '-movflags', '+faststart', 'long-drive.mp4'); print('long-drive.mp4', round(TOTAL, 1), 's')
