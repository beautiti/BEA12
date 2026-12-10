# 10: פירוק 772 המעברים המוזזים: כמה מהם הפסקות (h ארוך) וכמה הזזות יום; S3 והרשומה הכפולה
import sys; sys.path.insert(0, '/home/user/Mor99_titi2/angel33/limit/run2/computations')
from common import *
R = load(); T = transitions(R)
sh = [n for n in T if not is_nominal(R[n], R[n + 1])]
br = [n for n in sh if is_break(R[n], R[n + 1])]
print('shifted', len(sh), 'of which breaks', len(br), 'day-shifts (not breaks)', len(sh) - len(br))
for s in SEGS:
    a = [n for n in sh if R[n]['seg'] == s]; b = [n for n in a if is_break(R[n], R[n + 1])]
    print(f'  {s}: shifted {len(a)} = breaks {len(b)} + day-shifts {len(a) - len(b)}')
print('S3 shifted transitions:', [(str(R[n]['date']), R[n + 1]['t'] - R[n]['t']) for n in sh if R[n]['seg'] == 'S3'])
print('S3 duplicate record 690/691: dates', R[690]['date'], R[691]['date'], 'ids', R[690]['id'], R[691]['id'],
      'h(689->690,690->691,691->692) =', R[690]['t'] - R[689]['t'], R[691]['t'] - R[690]['t'], R[692]['t'] - R[691]['t'],
      'phi', R[690]['phi'], R[691]['phi'], R[692]['phi'])
