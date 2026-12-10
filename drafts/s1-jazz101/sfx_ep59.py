"""爵士101 EP59 合成音效（函式沿用 ../s1-bubbletea/sfx_bt.py）。用法：python3 sfx_ep59.py → sfx_ep59.wav"""
import numpy as np, wave, os, sys
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 's1-bubbletea', 'sfx_bt.py')).read()
head = src.split("for t in T[1:]")[0].replace("EP=sys.argv[1]", "EP='ep59'")
head = head.replace("T,DUR={", "T,DUR={'ep59':([0.0,5.42,10.28,14.9,18.08,22.94,27.5,31.94,36.32,39.86],45.8),")
exec(head)
def wah(d=.35, f0=320):
    n = int(d * SR); t = np.arange(n) / SR; x = np.sign(np.sin(2 * np.pi * f0 * t)) * .5
    a = .04 + .3 * np.sin(np.pi * t / d) ** 2; y = np.zeros(n); v = 0
    for k in range(n): v += a[k] * (x[k] - v); y[k] = v
    return y * env(n, .01, d * .6) * 1.6
for t in T[1:]: add(t - .05, whoosh(.5), .35)
add(.1, thud(), .4); add(.15, wah(.3), .35); add(.4, wah(.35, 280), .35); add(1.45, thud(), .45); add(2.9, scribble(.7), .08); add(3.3, pop(), .3)
for k in range(12): add(T[1] + .1 + 1.0 * (k / 12) ** .6, tick(), .22)
add(T[1] + .4, whoosh(.4), .25); add(T[1] + .9, pop(), .3); add(T[1] + 2.7, whoosh(.4), .25); add(T[1] + 3.3, pop(), .3)
add(T[2] + .05, whoosh(.4), .25); add(T[2] + .9, thud(), .4); add(T[2] + 1.8, scribble(.5), .08); add(T[2] + 2.4, pop(), .3)
for k in range(5): add(T[3] + .9 + k * 1.05, wah(.3, 300 + k * 10), .3)
add(T[3] + 1.0, pop(), .25); add(T[3] + 1.3, pop(), .25)
add(T[4] + .8, shimmer(), .25)
for k, st in enumerate((2.3, 2.6, 3.9)): add(T[4] + st, pop(), .35)
add(T[5] + 1.0, whoosh(.3), .2); add(T[5] + 1.3, whoosh(.4), .25); add(T[5] + 2.5, thud(), .5)
for k in range(6): add(T[6] + .1 + k * .2, flick(), .15)
add(T[6] + .4, thud(), .35); add(T[6] + 1.6, pop(), .3); add(T[6] + 2.2, shimmer(), .2)
add(T[7] + .3, whoosh(.4), .25); add(T[7] + 1.4, scribble(.7), .08); add(T[7] + 1.9, pop(), .3)
add(T[8] + .05, whoosh(.4), .25); add(T[8] + .5, whoosh(.4), .25); add(T[8] + .9, pop(), .3); add(T[8] + 1.9, scribble(.6), .08); add(T[8] + 2.4, pop(), .3)
add(T[9] + .1, thud(), .35); add(T[9] + .6, thud(), .35)
for k in range(4): add(T[9] + .9 + k * .9, wah(.3, 300), .25)
add(T[9] + 2.4, pop(), .3); add(T[9] + 3.0, shimmer(), .2)
out = out / max(1e-9, np.abs(out).max()) * .9
with wave.open('sfx_ep59.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('ok', DUR)
