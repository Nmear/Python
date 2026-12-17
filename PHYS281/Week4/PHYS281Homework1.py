import numpy as np
import matplotlib.pyplot as plt
from numpy import pi, cos, sin, e, sqrt
import pandas as pd
import scipy as sp


# C_NOT = 1
# c_nums = [C_NOT]
# c_n = 1
# c_nplus = 0
# n = 0

# while c_nplus < 1000000000:
#     c_nplus = ((4*n + 2) / (n + 2))*c_n
#     n += 1
#     c_n = c_nplus
#     c_nums.append(int(c_n))

# print(c_nums)

# theta = np.linspace(0, 2*pi, 200)
# # for theta in range(0,2*pi):
# x = 2*cos(theta) + cos(2*theta)
# y = 2*sin(theta) - sin(2*theta)
# plt.plot(x,y)
# plt.show()

# theta2 = np.linspace(0, 10*pi, 200)
# r = theta2**2
# x = r*cos(theta2)
# y = r*sin(theta2)
# plt.plot(x,y)
# plt.show()

# theta3 = np.linspace(0, 24*pi, 10000)
# r = (e**(cos(theta3))) - (2*cos(4*theta3)) + ((sin(theta3/12))**5)
# x = r*cos(theta3)
# y = r*sin(theta3)
# plt.plot(x,y)
# plt.show()

df = np.loadtxt("stm.txt")
(r, c) = df.shape
df_2 = np.zeros_like(df)

for c in range(c):
    df_2[:,c] = df[:,c] + 0.75*c

plt.plot(df_2)
plt.show()

plt.imshow(df)
plt.show()


def p_x(n):
    x = np.linspace(-2*sqrt(n+1), 2*sqrt(n+1), 5000)
    h_x = sp.special.eval_hermite(n,x)
    p_x = (e**(-(x**2)))*((h_x)**2)
    return(x, p_x)

mysubplot, ax = plt.subplots(2,2)

(x0, p0) = p_x(0)
ax[0,0].plot(x0, p0)
ax[0,0].set_title('n = 0', fontsize = 20)

(x1, p1) = p_x(1)
ax[0,1].plot(x1, p1)
ax[0,1].set_title('n = 1', fontsize = 20)

(x2, p2) = p_x(2)
ax[1,0].plot(x2, p2)
ax[1,0].set_title('n = 2', fontsize = 20)
ax[1,0].set_xlabel('x', fontsize = 20)

(x50, p50) = p_x(50)
ax[1,1].plot(x50, p50)
ax[1,1].set_title('n = 50', fontsize = 20)
ax[1,1].set_xlabel('x', fontsize = 20)

plt.show()




