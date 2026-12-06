"""Physical-model piano for Keys by Ella.

Per note: 1-3 strings (detuned), inharmonic partials, two polarisations per string
(fast "prompt" + slow "after" decay), hammer spectrum from velocity + strike point,
frequency-dependent decay, hammer thump. Then a mix stage with a modal soundboard
impulse response (decorrelated L/R), sympathetic string resonance while the sustain
pedal is down, and a small warm room.
"""
import numpy as np
from scipy import signal

SR = 44100


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def inharm_B(m):
    return 1.5e-4 * np.exp(0.055 * (max(m, 48) - 48))


def n_strings(m):
    return 1 if m < 30 else (2 if m < 46 else 3)


def t60_fund(m):
    return float(np.clip(22.0 * np.exp(-0.040 * (m - 33)), 0.8, 24))


def render_free(m, vel, seed, dur=None):
    """Freely ringing note (damper up). vel 0..1. Returns float32 mono."""
    rng = np.random.default_rng(seed)
    f0 = hz(m)
    T0 = t60_fund(m)
    if dur is None:
        dur = float(np.clip(T0 * 0.55, 2.5, 9.0))
    L = int(dur * SR)
    t = np.arange(L, dtype=np.float32) / SR
    B = inharm_B(m)
    ns = n_strings(m)
    beta = 0.115 + 0.012 * rng.standard_normal()  # strike point
    fc = (900 + 5200 * vel ** 1.4) * (1 + 0.55 * (m - 60) / 48.0)  # hammer felt low-pass
    nmax = 60
    n = np.arange(1, nmax + 1)
    fn = f0 * n * np.sqrt(1 + B * n * n)
    keep = fn < 15000
    n, fn = n[keep], fn[keep]
    a = np.abs(np.sin(np.pi * n * beta)) / n ** 0.62
    a = a / np.sqrt(1 + (fn / fc) ** 4)
    # bass strings radiate weak fundamentals (small soundboard, wound string)
    if m < 45:
        a[0] *= 0.55 + 0.45 * (m - 21) / 24
    # per-partial T60 (frequency dependent), then to amplitude time constant
    T = T0 / (1 + 3.0 * (fn / 1500.0) ** 1.5)
    tau = T / 6.9
    out = np.zeros(L, np.float32)
    detune = (rng.uniform(-1, 1, ns) * np.array([0.0, 0.9, 0.7])[:ns] if ns > 1 else np.zeros(1))
    amp_vel = (0.25 + 0.75 * vel ** 1.2)
    chunk = 12
    for s in range(ns):
        fs = fn * 2 ** (detune[s] / 1200.0)
        for polar in (0, 1):
            if polar == 0:  # vertical: strong, fast decay (prompt sound)
                pa, pt, df = 0.72, 0.30, 0.0
            else:           # horizontal: weak, slow decay (aftersound)
                pa, pt, df = 0.28, 1.0, rng.uniform(0.04, 0.35)
            for i in range(0, len(n), chunk):
                sl = slice(i, i + chunk)
                ph = rng.uniform(0, 2 * np.pi, len(fn[sl]))[:, None].astype(np.float32)
                w = (2 * np.pi * (fs[sl] + df * n[sl] * 0.15))[:, None].astype(np.float32)
                env = np.exp(-t[None, :] / (tau[sl][:, None] * pt).astype(np.float32))
                out += (a[sl][:, None].astype(np.float32) * pa * env * np.sin(w * t[None, :] + ph)).sum(0) / ns
    out *= amp_vel
    # attack ramp + hammer thump / click
    r = int(0.0015 * SR)
    out[:r] *= np.linspace(0, 1, r, dtype=np.float32)
    nl = int(0.045 * SR)
    noise = rng.standard_normal(nl).astype(np.float32)
    b, aa = signal.butter(2, [120 / (SR / 2), min(1400, 3 * f0 + 300) / (SR / 2)], btype='band')
    thump = signal.lfilter(b, aa, noise) * np.exp(-np.arange(nl) / (0.010 * SR))
    out[:nl] += 0.05 * vel ** 1.5 * thump.astype(np.float32) * np.float32(np.std(out[:SR // 4]) / 0.05 + 1e-9) * 0.25
    return out


_cache = {}


def free_note(m, vel, variant):
    vb = int(round(np.clip(vel, 0, 1) * 4))  # 5 velocity layers
    key = (m, vb, variant)
    if key not in _cache:
        _cache[key] = render_free(m, vb / 4.0 if vb else 0.1, seed=m * 100 + vb * 7 + variant)
    return _cache[key]


def _modal_ir(seed, length=0.55):
    """Soundboard/body impulse response: banded decaying noise (smooth magnitude, random phase)."""
    rng = np.random.default_rng(seed)
    L = int(length * SR)
    t = np.arange(L) / SR
    n = rng.standard_normal(L)
    bands = [(110, 0.9, 0.16), (220, 1.0, 0.12), (440, 1.35, 0.09), (880, 1.0, 0.065),
             (1760, 1.0, 0.045), (3500, 1.2, 0.03), (7000, 0.6, 0.018)]
    ir = np.zeros(L)
    for fc, g, tau in bands:
        lo, hi = fc / 1.45, min(fc * 1.45, 0.45 * SR)
        b, a = signal.butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band')
        ir += g * signal.lfilter(b, a, n) * np.exp(-t / tau)
    ir[:int(0.0008 * SR)] *= np.linspace(0, 1, int(0.0008 * SR))
    H = np.abs(np.fft.rfft(ir, 1 << 16)) ** 2
    fr = np.fft.rfftfreq(1 << 16, 1 / SR)
    ir /= np.sqrt(H[(fr > 150) & (fr < 4000)].mean())
    return ir.astype(np.float32)


def _string_ir(length=2.2):
    rng = np.random.default_rng(5)
    L = int(length * SR)
    t = np.arange(L) / SR
    ir = np.zeros(L)
    for m in range(21, 100):
        f = hz(m)
        tau = t60_fund(m) * 0.08
        for k in (1, 2, 3):
            ir += (0.9 / k) * np.exp(-t / min(tau * 2.2 / k, 1.6)) * np.sin(2 * np.pi * f * k * np.sqrt(1 + inharm_B(m) * k * k) * t + rng.uniform(0, 6.28))
    ir /= np.sqrt((ir ** 2).sum())
    return ir.astype(np.float32)


def _room_ir(seed, rt60=1.15, length=1.6):
    rng = np.random.default_rng(seed)
    L = int(length * SR)
    t = np.arange(L) / SR
    n = rng.standard_normal(L)
    # frequency dependent decay: low-pass the tail progressively
    out = np.zeros(L)
    for fc, rt in [(300, rt60 * 1.1), (1200, rt60), (3500, rt60 * 0.7), (8000, rt60 * 0.4)]:
        b, a = signal.butter(2, fc / (SR / 2))
        out += signal.lfilter(b, a, n) * np.exp(-6.9 * t / rt) * (1.0 if fc > 300 else 0.8)
    pre = int(0.014 * SR)
    out = np.concatenate([np.zeros(pre), out])[:L]
    out[:int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR))
    out /= np.sqrt((out ** 2).sum())
    return out.astype(np.float32)


def render(notes, pedal=(), tail=2.0, seed=1):
    """notes: list of dict(t, dur, m, v). pedal: list of (down, up) seconds. Returns stereo float32 (2, N)."""
    rng = np.random.default_rng(seed)
    end = max(n['t'] + n['dur'] for n in notes) + tail
    N = int(end * SR)
    mix = np.zeros((2, N), np.float32)
    pedal = sorted(pedal)

    def eff_off(t_off):
        for d, u in pedal:
            if d <= t_off < u:
                return u
        return t_off

    for ev in notes:
        m, v = ev['m'], ev['v']
        free = free_note(m, v, int(rng.integers(0, 3)))
        t_on = ev['t']
        t_off = eff_off(t_on + ev['dur'])
        damp = m < 96
        n_on = int(t_on * SR)
        L = min(len(free), N - n_on, int((t_off - t_on + 1.2) * SR))
        seg = free[:L].copy()
        if damp:
            tt = np.arange(L) / SR
            rel_tau = 0.04 + 0.16 * (1 - (m - 21) / 87.0)
            idx = tt > (t_off - t_on)
            seg[idx] *= np.exp(-(tt[idx] - (t_off - t_on)) / rel_tau).astype(np.float32)
        pan = np.clip((m - 60) / 48.0, -0.8, 0.8) * 0.55  # player's view: bass left, treble right
        gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        mix[0, n_on:n_on + L] += seg * gl
        mix[1, n_on:n_on + L] += seg * gr

    # soundboard (decorrelated per channel): low band stays dry, mids/highs blend with body IR
    sos = signal.butter(4, 190 / (SR / 2), output='sos')
    lowb = signal.sosfiltfilt(sos, mix, axis=1).astype(np.float32)
    highb = mix - lowb
    irs = (_modal_ir(11), _modal_ir(23))
    dry = 0.4
    for c in (0, 1):
        sb = signal.fftconvolve(highb[c], irs[c])[:N].astype(np.float32)
        mix[c] = lowb[c] * 1.15 + dry * highb[c] + (1 - dry) * sb

    # sympathetic string resonance while pedal is down
    if pedal:
        env = np.zeros(N, np.float32)
        for d, u in pedal:
            env[int(d * SR):min(N, int(u * SR) + int(0.4 * SR))] = 1
        env = signal.lfilter([0.002], [1, -0.998], env).astype(np.float32)  # ~ 0.25 s smoothing
        sir = _string_ir()
        for c in (0, 1):
            sym = signal.fftconvolve(mix[c], sir)[:N].astype(np.float32)
            mix[c] += 0.05 * sym * env

    # room
    rl, rr = _room_ir(31), _room_ir(37)
    wl = signal.fftconvolve(mix[0], rl)[:N]
    wr = signal.fftconvolve(mix[1], rr)[:N]
    wet = 0.16
    mix[0] = (1 - wet) * mix[0] + wet * wl.astype(np.float32) * 3.0
    mix[1] = (1 - wet) * mix[1] + wet * wr.astype(np.float32) * 3.0

    # gentle high-pass (rumble) + soft limiter
    b, a = signal.butter(2, 35 / (SR / 2), 'high')
    mix = signal.lfilter(b, a, mix, axis=1).astype(np.float32)
    mix /= max(1e-6, np.percentile(np.abs(mix), 99.8)) * 1.15
    mix = np.tanh(mix * 1.1)
    return (mix * 0.89).astype(np.float32)
