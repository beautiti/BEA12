"""Checks of the review of simplx/joint (S11), each computed:
R1  the first S11 observation: its interval Delta from the preceding observation in the full file (4,558 rows, date order).
R2  the observation clock with Delta loses no calendar information: every date is reconstructed from the first date and
    the intervals (exact bijection), so weeks without any observation are recoverable from Delta.
R3  the calendar constraint phi_(t+1) = phi_t + Delta_(t+1) (mod 7) links CONSECUTIVE states (a constraint on transitions);
    inside one state (phi_t, Delta_t) the phase and the interval are separate coordinates. Counted: pairs (phi_t, Delta_t)
    that occur, out of 7 x (number of interval values that occur)."""
import sys, os, csv, datetime
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'structure_Ch'))
from dlib import *
from collections import Counter
import openpyxl, warnings
warnings.filterwarnings('ignore')
ws = openpyxl.load_workbook(RAW, read_only=True).worksheets[0]
alld = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None:
        continue
    d = r[1]
    if isinstance(d, str):
        d = datetime.datetime.strptime(d.strip(), '%d/%m/%Y')
    alld.append(d.date())
alld.sort()
S = load_s11(); n = len(S)
dates = [d for d, _, _ in S]
k0 = alld.index(dates[0])
prev = alld[k0 - 1]
D = [(dates[0] - prev).days] + [(dates[t] - dates[t - 1]).days for t in range(1, n)]
print('R1. first S11 observation', dates[0], '; preceding observation in the full file', prev, '; Delta_0 =', D[0],
      '; Delta now defined for all', len(D), 'observations; min Delta =', min(D))
rec = [prev]
for x in D:
    rec.append(rec[-1] + datetime.timedelta(days=x))
print('R2. dates reconstructed from (preceding date, Delta_0..Delta_1748) equal the observed dates:', rec[1:] == dates)
tue0 = dates[0] - datetime.timedelta(days=(dates[0].weekday() - 1) % 7)
wk_obs = {(d - tue0).days // 7 for d in dates}
span = (dates[-1] - tue0).days // 7 + 1
empty_from_D = 0
for t in range(1, n):
    a = (dates[t - 1] - tue0).days // 7; b = (dates[t] - tue0).days // 7
    empty_from_D += max(0, b - a - 1)                  # whole weeks strictly between two observations, computed from Delta
print('    Tuesday-anchored weeks spanned:', span, '; weeks with an observation:', len(wk_obs), '; empty weeks counted from',
      'consecutive observations (their Delta):', empty_from_D, '; equals span - occupied:', empty_from_D == span - len(wk_obs))
phi = [(d.weekday() - 1) % 7 for d in dates]
trans_ok = all((phi[t] + D[t + 1]) % 7 == phi[t + 1] for t in range(n - 1))
pairs = Counter(zip(phi, D))
dvals = sorted(set(D))
print('R3. phi_(t+1) = phi_t + Delta_(t+1) (mod 7) on all', n - 1, 'transitions:', trans_ok)
print('    interval values that occur:', dvals, '(', len(dvals), 'values ); pairs (phi_t, Delta_t) that occur:', len(pairs),
      'of', 7 * len(dvals))
