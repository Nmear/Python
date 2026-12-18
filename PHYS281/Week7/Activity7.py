import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from dfit import Dfit
from numpy import e, arctan2, cos, pi, sin
from scipy import linalg


# ###Probem2
# d = pd.read_excel("decay1.xlsx")
# p = pd.read_excel("decay2.xlsx")

# d0, d1 = list(d)
# p0, p1 = list(p)

# xs_d = d[d0].to_numpy()
# ys_d = d[d1].to_numpy()
# xs_p = p[p0].to_numpy()
# ys_p = p[p1].to_numpy()

# sigma_d = [(y**0.5) for y in ys_d]
# sigma_p = [(y**0.5) for y in ys_p]

# plt.scatter(xs_d,ys_d)
# plt.show()
# plt.scatter(xs_p,ys_p)
# plt.show()

# plt.errorbar(xs_d, ys_d, sigma_d, fmt ='bo', capsize = 5)
# plt.show()

# plt.errorbar(xs_p, ys_p, sigma_p, fmt ='bo', capsize = 5)
# plt.show()


# plt.errorbar(xs_d,ys_d,sigma_d, fmt ='bo', capsize = 5)
# plt.yscale('log')
# plt.show()

# plt.errorbar(xs_p,ys_p,sigma_p, fmt ='bo', capsize = 5)
# plt.yscale('log')
# plt.show()

# # ##i
# # the error bars are longer at the end of the plot where N_j is smaller because of the nature of a logarithmic plot. The physical distance represented on the screen does not match the numerical distance. The error bars are longer in the portion of the plot where the scale is from 0 to 10^1, where the next interval is 90 to 10^2

# # ##ii
# # Because the original plots for the both the data sets were exponential decays, which which are just e^-x. putting that through a log will yield the -x as the slope for a line, a single degree linear term. Roughly speaking. 

##Problem3

# def decay(t, n_0, tau, b):
#     return (n_0*(e**(-t/tau))) + b

# def decay_f(t, n_0, tau):
#     return (n_0*(e**(-t/tau))) + 25

# guessesd = [1,2,3]
# d1fit = Dfit(decay, xs_d, ys_d, sigma_d, p0s = guessesd)

# d1fit.plotfit(xlabel = d0, ylabel = d1)
# d1fit.printfit()

# guessesdf = [1,2]
# d1fit = Dfit(decay_f, xs_d, ys_d, sigma_d, p0s = guessesdf)

# d1fit.plotfit(xlabel = d0, ylabel = d1)
# d1fit.printfit()

# guessesp = [0,3,25]
# p1fit = Dfit(decay, xs_p, ys_p, sigma_p, p0s = guessesp)

# p1fit.plotfit(xlabel = d0, ylabel = d1)
# p1fit.printfit()

# guessespf = [0,3]
# p1fit = Dfit(decay_f, xs_p, ys_p, sigma_p, p0s = guessespf)

# p1fit.plotfit(xlabel = d0, ylabel = d1)
# p1fit.printfit()

# ##Problem4
# u = np.array([2,0])
# v = np.array([1,1])

# ux = u[0]
# uy = u[1]
# vx = v[0]
# vy = v[1]

# lul = ((ux**2)+(uy**2))**0.5
# lvl = ((vx**2)+(vy**2))**0.5

# theta = arctan2(vy,vx) - arctan2(uy,ux)

# dotprod = lul*lvl*cos(theta)
# print(dotprod)

# dotprod2 = u@v
# print(dotprod2)

# ###Problem5
# aa = np.array([(1,3),(2,4),(5,6)])
# bb = np.array([(2,1,4),(3,2,1)])

# ab = aa@bb
# ba = bb@aa

# print('A x B =\n', ab) 
# print('B x A =\n', ba)

# ###Problem 6
# cc = np.array([(1,3,2), (2,4,1), (5,6,5)])

# ccinv = linalg.inv(cc)

# print(f'C inverse = \n{ccinv}')
# print(f'C inverse = \n{ccinv@cc}')

# ###Problem 7
# lhs = np.array([(1, 4, 1), (4, -1, -1), (2, 1, 3)])
# rhs = np.array([-4, 3, 7])

# ##1st way
# lhs_inv = linalg.inv(lhs)
# x = lhs_inv@rhs

# ##2nd way
# y = linalg.solve(lhs, rhs)

# print(f'1st: {x}, 2nd: {y}')

# if np.allclose(x,y):
#     print('they are the same oh yeah')
# else:
#     print(':( (what??)')

# ##Problem8
# r = np.array([1,0])

def rotation(theta, r):
    rot = np.array([(cos(theta), -sin(theta)), (sin(theta), cos(theta))])
    # rotT  = rot.T
#     i = rotT @ rot
    r_prime = rot@r
#     print(f'r_prime is {r_prime}')
#     print(f'{rot}, \n {rotT}, \n {i}')
#     print("")
    return r_prime


# rotation(pi/4, r)
# rotation(pi/2, r)
# rotation(3*pi/2, r)

##Problem9
rng = np.random.default_rng()
x = rng.normal(size=100)
y = rng.normal(size=100)
print(f'{x} \n {y}')

plt.scatter(x,y)
plt.show()

xr = np.array([])
yr = np.array([])

for i in x:
    o = rotation(pi/12, i)
    xr = np.append(xr, o)

for l in y:
    u = rotation(pi/12, l)
    yr = np.append(yr, u)

print(yr, xr)

