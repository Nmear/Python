import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as st
from numpy import sin
from math import radians

# theta1 = [15, 30, 45, 60]
# theta2 = [10,20,27.8,35.5]

# sint1 = []
# sint2 = []

# for t in theta1:
#     sint1.append(sin(radians(t)))

# for t in theta2:
#     sint2.append(sin(radians(t)))

# # print(sint1,sint2)

# bob = st.linregress(sint1,sint2)

# mxplusb = []
# for s in sint1:
#     mxplusb.append(s*bob.slope + bob.intercept)

# print(bob.slope)
# plt.plot(sint1, mxplusb, 'r--', label='m = 0.663')
# plt.scatter(sint1,sint2)
# plt.xlabel(r'$\ sin\theta_1$')
# plt.ylabel(r'$\ sin\theta_2$')
# plt.title(r'$\ Sin\theta_1$ versus$\ Sin\theta_2$')
# plt.legend()
# plt.show()


d_i = [11, 89, 11.5, 68.5, 12.5, 47.5, 17, 23]
d_o = [89, 11, 68.5, 11.5, 47.5, 12.5, 23, 17]

oned_i = []
oned_o = []

for d in d_i:
    oned_i.append(1/d)

for d in d_o:
    oned_o.append(1/d)

rob = st.linregress(oned_i, oned_o)

mxplusc = []
for d in oned_i:
    mxplusc.append(d*rob.slope + rob.intercept)

print(rob.slope)
plt.plot(oned_i, mxplusc, 'r--', label='m = -0.9999')
plt.scatter(oned_i, oned_o)
plt.xlabel(r'$\ \frac{1}{d_o}$')
plt.ylabel(r'$\ \frac{1}{d_i}$')
plt.title(r'$\ \frac{1}{d_o}$ versus$\ \frac{1}{d_i}$')
plt.legend()
plt.show()




