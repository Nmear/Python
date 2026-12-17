import numpy as np
from numpy import cos, sin
import matplotlib.pyplot as plt


###Nameer Khan, Assignment4 PHYS281

##Problems 3&4
# rr = int(input('gimme a row numba: '))
# cc = int(input('gimme a column numba: '))
# myarrat=np.zeros((rr,cc),int)
# # print('Array:\n', myarrat)

# for r in range(rr):
#     for c in range(cc):
#         myarrat[r,c] = (r*rr)+(c+1)

# print('Array:\n', myarrat)
# print(myarrat[0,0:rr])
# print(myarrat[0:cc, 0])
# print(myarrat[0:3,0:3])
# print(myarrat[0:3,-3:])
# print(myarrat.transpose())

#P5
# rog = 8
# cod = 4
# newarrat = np.zeros((rog,cod),int)
# for r in range(rog):
#     for c in range(cod):
#         newarrat[r,c] = (r*rog) + (c+1)

# print(newarrat)

# np.savetxt('frida.txt', newarrat)

##P6,7,8,9
x = np.linspace(0, 1, 200)
x = np.linspace(0,1,20)

f1x = cos(x)
f2x = sin(x)

def plotf1x(x,f1x):
    ##plots x_n n=200/20 0<x<1, by f1x = cosx
    plt.title('f1x')
    plt.plot(x,f1x)
    plt.show()

plotf1x(x,f1x)

def plotf2x(x,f2x):
    ##plots x_n n=200/20 0<x<1, by f2x = sinx
    plt.title('f2x')
    plt.plot(x,f2x)
    plt.show()

plotf2x(x,f2x)

def plotf12x(x, f1x, f2x): 
    # plots both previous methods, but does
    # x by f1x as dotted blue diamonds, 
    # and x by f2x as dashed dot red stars
    # optional line sets ylim to 0.5
    plt.title('f1x & f2x', fontsize=25)
    plt.plot(x,f1x, 'b--d', label='$\cos x$')
    plt.plot(x,f2x, '*r-.', label='$\sin x$')
    plt.ylim(0)
    plt.xlabel('$x$', fontsize = 15)
    plt.ylabel('$f(x)$', fontsize = 15)
    plt.legend(fontsize=15)
    plt.show()

plotf12x(x,f1x,f2x)










