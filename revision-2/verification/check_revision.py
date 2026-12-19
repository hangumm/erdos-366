"""Exact rational checks for the sharper cutoff in revision 2."""
import contextlib, io, runpy
from pathlib import Path
from fractions import Fraction as F
with contextlib.redirect_stdout(io.StringIO()):
    a = runpy.run_path(str(Path(__file__).resolve().parent/'check_constants.py'))
I, log, alpha, W2, W3 = (a[k] for k in ('I','log','alpha','W2','W3'))
Cbase = a['Cbase']
w2, w3 = F(66,175), F(1629,1400)
assert alpha == F(191933,12000000)
assert W2[0].a == W2[0].b == w2
assert W3[0].a == W3[0].b == W3[1].a == W3[1].b == w3
assert all(x.b <= w2 for x in W2)
assert all(x.b <= w3 for x in W3[:4]+[a['w3five']])
assert a['kappa'].a > F('0.01657779')
assert a['Fee'].a > F('-0.780760691') and a['Fee'].b < F('-0.780751347')
upper = Cbase + w2*log(2) + w3*log(3)
assert upper.b < F('1.247878157')
assert (F('33.88349')*alpha*log(10)).a > F('1.247878157')
assert (34*alpha*log(10)-upper).a > F('0.004291026')
assert (F('32.7')*alpha*log(10)+F('0.02720168')*log(5)-upper).a > F('0.00019338')
assert a['gs'][0].a > F('1.67896831948') and a['gs'][0].b < F('1.67896831949')
assert a['gs'][1].a > F('0.70489828220') and a['gs'][1].b < F('0.70489828221')
print('Exact zero-order losses', w2, w3)
print('Ctotal interval',upper)
print('log10 B interval upper', (upper/(alpha*log(10))).b.__float__())
print('34 margin',34*alpha*log(10)-upper)
print('Sharp cutoff and 32.7 margin: PASS (exact rational comparisons)')
