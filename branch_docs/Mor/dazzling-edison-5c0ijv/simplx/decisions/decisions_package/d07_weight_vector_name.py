"""d07 - the user's formulas c' = (w^T s + alpha c + beta) mod 7 and sum w_i s_i == k (mod m) use the letter w for a weight
vector, while w is also the weekday coordinate of D. Type check on S11: what object must the weight vector be, and what
object is the weekday?"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *
S = load_s11(); X, C, W, G = arrays(S)
print('s per state: vector of length', G.shape[1], '(s0..s6); weekday per state: one number in Z/7, values', sorted(set(W.tolist())))
print('w^T s requires a vector of the same length as s:', G.shape[1], '; the weekday is a scalar (length 1)')
wk = W[:, None]                                            # weekday read as a 'weight' on every gap
forced = (wk * G).sum(1)
print('if the weekday were used as the weight on every coordinate, w^T s = w * sum(s) = 31*w on all states:',
      bool((forced == 31 * W).all()), '-> the formula would no longer depend on s at all')
print('the weight vector ranges over (Z/m)^7 (m^7 vectors, e.g. 7^7 =', 7 ** 7, 'for m = 7); the weekday ranges over Z/7 (7 values)')
print()
print('DECISION: they are different objects (a vector in (Z/m)^7 and a scalar in Z/7); using one letter for both is a type')
print('error. The weight vector is written a = (a_0..a_6): c\' = (a^T s + alpha c + beta) mod 7 and sum a_i s_i == k (mod m).')
