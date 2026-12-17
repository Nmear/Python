import numpy as np
from scipy import linalg

dd = np.array(((2,-1),(-1,2)))
print(dd)
evals, evecs = linalg.eigh(dd)

print(evecs[0],evals[0])
print(evecs[1],evals[1])
## for eigenvector v_0, it is (-1/root2)[1, 1], and our eigenvalue is 1
## for the v_1, we get (-1/root2)[1,-1], with an eigenvalue of 3

## try x = y(t)v_gamma 

