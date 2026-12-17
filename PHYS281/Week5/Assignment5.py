import matplotlib.pyplot as plt
from numpy import cos, sqrt, sin, tan, e, log, arctan2, pi, linspace, arccos
import numpy as np
from matplotlib import cm
from math import degrees


###Problem2
# x = linspace(1,10,100)
# thesubplot, ax = plt.subplots(3,2)

# def subplotcreator(ax1, ax2, funct, title, ):
#     ax[ax1,ax2].plot(x, funct)
#     ax[ax1,ax2].set_title(title, fontsize = 20)
#     if (ax1,ax2) == (1, 1):
#         ax[ax1,ax2].set_ylim(-5,5)

# subplotcreator(0,0,cos(x),'cosx')
# subplotcreator(0,1,sin(x),'sinx')
# subplotcreator(1,0,e**x,'e^x')
# subplotcreator(1,1,tan(x),'tanx')
# subplotcreator(2,0,log(x),'logx')
# subplotcreator(2,1,sqrt(x),'sqrtx')

# plt.show()

# ###Problem3a
# xs = linspace(-10,10,1000)
# ys = linspace(-10,10,1000)[:,np.newaxis] ## this makes y into a column vector, when we do operatios on it, we get an array from doing the operation for rs

# rs = sqrt((xs**2)+(ys**2))
# theta = arctan2(ys,xs)
# s_xy = cos(rs+theta)
# # s_xy = sin(theta**rs)+cos(rs**theta)
# # s_xy = xs**2 + ys**2 + rs**2
# print(s_xy)
# plt.imshow(s_xy)
# plt.colorbar()
# plt.show()

# plt.figure(figsize=(12,8))
# plt.rc('font', size=12)
# ax = plt.axes(projection = '3d')
# ax.set
# ax.plot_surface(xs,ys,s_xy,cmap=cm.plasma)
# plt.show()

# ##problem3b
# xs = linspace(-10,10,1000)
# ys = linspace(-10,10,1000)[:,np.newaxis]

# rs = sqrt((xs**2)+(ys**2))
# theta = arctan2(ys,xs)
# s_xy = cos(rs+(theta/2))
# print(s_xy)

# plt.imshow(s_xy)
# plt.colorbar()
# plt.show()

### problem 4
# x = linspace(-20,20,100)
# y = linspace(-20,20,100)[:,np.newaxis]
# r = sqrt((x**2)+(y**2))
# psi_xy = x*(6-r)*(e**(-r/3))

# plt.figure(figsize=(12,8))
# plt.rc('font', size=12)
# ax = plt.axes(projection = '3d')
# ax.set
# ax.plot_surface(x,y,psi_xy,cmap=cm.plasma)
# plt.show()

# ### problem 5
# x = linspace(-20,20,100)
# y = linspace(-20,20,100)[:,np.newaxis]
# r = sqrt((x**2)+(y**2))
# psi_xy = x*(6-r)*(e**(-r/3))

# plt.imshow(psi_xy)
# plt.show()

# ### problem 6 
# r = 10
# N = 25
# xl =[]
# yl = []
# zl = []

# for theta in linspace(0,pi,N):
#     for phi in linspace(0,2*pi, N):
#         xl.append(r*sin(theta)*cos(phi))
#         yl.append(r*sin(theta)*sin(phi))
#         zl.append(r*cos(theta))

# ax = plt.axes(projection = '3d')
# ax.set
# ax.scatter(xl,yl,zl, c = 'r')
# ax.set_aspect('equal')
# plt.show()

#problem7a 
# N = 50
# class Particle:
#     def __init__(self, x = 0.0, y = 0.0):
#         self.x = x
#         self.y = y 

# # ring = []

# # for x in linspace (-5, 5, N):
# #     for y in linspace(-5, 5, N):
# #         r = sqrt((x**2)+(y**2))
# #         if r > 4 and r < 5:
# #             ring.append(Particle(x,y))
# def plotter(ls): 
#     for r in ls:
#         plt.plot(r.x, r.y, 'mo')
#     plt.xlabel('x')
#     plt.ylabel('y')

#     ax = plt.gca()
#     ax.axis('equal')
#     plt.show()

# # plotter(ring)

# ##Problem7b
# R = 10
# ring_ring= []

# for x in linspace(-5,5,N):
#     for y in linspace(-5,5,N):
#         for theta in linspace(0,2*pi, N):
#             x = R*cos(theta)
#             y = R*sin(theta)
#             ring_ring.append(Particle(x,y))

# plotter(ring_ring)

###problem 8 
class RightTriangle:
    def __init__(self, l1, l2):
        self.l1 = l1
        self.l2 = l2
    def hyp(self):
        hyp = sqrt((self.l1**2)+(self.l2**2))
        self.hyp = hyp
        print(f'{hyp:.3f}')
    def ang1(self):
        ang1 = arccos((self.l1)/(self.hyp))
        print(f'{degrees(ang1):.3f}')
    def ang2(self):
        ang2 = arccos((self.l2)/(self.hyp))
        print(f'{degrees(ang2):.3f}')

# t = RightTriangle(1, sqrt(3))
# t.hyp()
# t.ang1()
# t.ang2()

k = RightTriangle(1,1)
k.hyp()
k.ang2()
k.ang1()






