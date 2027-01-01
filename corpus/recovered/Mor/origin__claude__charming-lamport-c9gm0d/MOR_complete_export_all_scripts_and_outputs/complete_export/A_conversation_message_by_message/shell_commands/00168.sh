# Check ordering of numbers in full-file rows
# timestamp: 2026-11-14T07:30:12.792Z
python3 -c "
import sys; sys.path.insert(0,'.'); from t_lib import *
D=load('FULL'); X=D['X']
bad=(np.diff(X,axis=1)<=0).any(1); print('rows not strictly increasing', int(bad.sum()), 'repeated numbers', int(sum(len(set(r))<6 for r in X.tolist())))
print([ (str(D['dates'][i]), X[i].tolist()) for i in np.nonzero(bad)[0][:5]])"
