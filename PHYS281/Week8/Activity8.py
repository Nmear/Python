import cmath
import numpy as np
from numpy import cos, sin, e, linspace
import matplotlib.pyplot as plt
import scipy as sp

"""I don't remember if this is the format for docstrings of functions i make """
"""Nameer Khan, Activity8 PHYS281, 12/17/2026"""

#Problem3
###3a
# a = 39/61
# b = 2/61
# #z = complex(a, b)
# z = 39/61 + 2j/61

# x_1 = 3
# x_2 = 5
# y_1 = 4 
# y_2 = 6

# ozed = complex(x_1, y_1)
# tzed = complex(x_2, y_2)

# zed = ozed/tzed
# print(zed)

###3b
# Using the formulae given
# e^2i = cos(2) + isin(2)
# cos(3i) = (e^-3 + e^3)/2

#computing those with ipad calculator
# a = cos(2) = -0.4161
# b = sin(2) = 0.9093
# abzed = -0.4161+0.9093j
# c = 10.0677+0j

# pq = cmath.exp(2j)
# kj = cmath.cos(3j)

# print(f'{pq:.4f} is computed by python, {abzed} is computed by me (calculator) {kj:.4f} is the python and {c} is mine')

###3c

# # z = complex(input('Give me a complex number'))
# z = 5+0.2j
# # is t supposed to be an algebraic variable??
# ij = 0+1j
# f_oft = np.array([])

# t = linspace(0,10,1000)
# for x in t:    
#    f_t = cmath.exp(ij*z*x)
#    f_oft = np.append(f_oft,f_t)

# plt.plot(t, f_oft.real)
# plt.plot(t, f_oft.imag)
# plt.show()

# # f_t = e^izt
# # e^izt = e^t(5i-0.2)
# #       = e^(5it) * e^(-0.2t) <--- that is going in denominator
# #       = [cos(5t) + isin(5t)] * 1/e^0.2t
# # f_t = cos(5t)/e^0.2t  + isin(5t)/e^0.2t <<-- real and imaginary parts, the larger that t gets, the periodicity of the functions still apply as cos/sin cylce through outputs when going through number line. Denominator even at t=1 is already larger than 1 though, compressing the functions as they move past the origin.

# plt.figure(figsize=(4,4))
# plt.plot(f_oft.real, f_oft.imag)
# plt.show()

## The real and imaginary coefficients outlined above are the parametric eqs for this graph, they alternate between positive and negatative but are phase shifted, giving the spiral pattern.

##Problem4
##4a manually computed integral
def funky(x):
    return x*sin(x**2)
a = 1
b = 5
intfxdx = (cos(a**2)-cos(b**2))/2
print(f'{intfxdx:.6f}')
####4b
res = sp.integrate.quad(funky, a, b)
print(f'python did this one: {res}')

##P5
####5a
N = int(input('Enter N for numerical computation plerz:'))
####5b
def Trap(f, ay, be, nn):
    xs = np.linspace(ay,be, nn+1)
    h = (be-ay)/nn
    weights = np.ones(nn+1)
    weights[0] = 0.5
    weights[-1] = 0.5
    return h*sum(weights*f(xs))
funky_trap = Trap(funky, a, b, N)

##P6
def simps(f, ay, be, nn):
    """Simpson's rule integration, finding numerical approximation with parabola slices of f(x)"""
    if nn%2 !=0:
        print('Why did you do that :(')
        nn += 1
    xs = np.linspace(ay,be, nn+1)
    h = (be-ay)/nn
    weights = np.full(nn+1,4.0)
    weights[::2] = 2
    weights[0] = 1
    weights[-1] = 1
    return (h/3)*sum(weights*f(xs))
funky_simps = simps(funky, a, b, N)

print(f'The exact result is: {intfxdx:.6f}, unrounded: {intfxdx}')
print(f'Computed by Scipy Quad: {res}')
print(f'Computed by Trapezoid rule: {funky_trap:.6f}, unrounded: {funky_trap}')
print(f'Computed by Simpsons rule: {funky_simps:.6f}, unrounded: {funky_simps}')
if intfxdx == funky_simps:
   print(f'It took {N} freaking slices')
else:
    print(' :( ')
###Trying to find out how many slices N it took to get full decimal accuracy became agonizing after I got up to shooting in the 40-100 million range. Closest was -0.22545025299765958 @ N = 49,000,000
###Getting to six decimal digits accuracy was at N = 9172
### full decimal accuracy with simpsons rule seems sort of impossible too, but it took many margins less to achieve the same level of accuracy as the others

### to get to 6 decimal places of accuracy though, N = 410 for the simpson rule

