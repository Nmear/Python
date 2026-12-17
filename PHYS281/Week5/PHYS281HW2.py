import numpy as np
from numpy import sqrt
import matplotlib.pyplot as plt
from matplotlib import cm

## my first attempt lol, i broke it now it doesn't even work gar gagrh 
        # n_f = 1
        # n = int(input('TELL ME'))
        # def n_fact(n):
        #     for n in range(1,21):  
        #         if n == 0:
        #             n_f = 1
        #         else:
        #             for x in range(1,n):
        #                 n_f *= x
        #                 n = n_f
        #         return n
        # print(f'{n} factorial is: {n_fact(n)}')




### Problem 1
# def fact(n):
#     """function from textbook that uses recursion to find factorial"""
#     return 1 if n==0 else n*fact(n-1)

# def factn(n):
#     """function I wrote that uses iteration to find it"""
#     n_f = 1
#     for x in range (1, 1+n):
#         n_f *= x
#     return(n_f)

# f_list = [factn(i) for i in range(1,21)]
# g_list = [fact(i) for i in range(1,21)]

# print(f'(my function) factorials for 0-20 are: {f_list}')
# print(f'(text function) factorials for 0-20 are: {g_list}')


### Problem 2
## Iterate through a list xs in reverse, printing out both the (decreasing) index and each element itself. Come up with both Pythonic and unPythonic solutions
# xs = [s for s in range(0,10)]

# ##pythonic
# def pythonic(list):
#   print('My pythonic try')
#   reverse = [x for x in enumerate(list)]
#   for r in reversed(reverse):
#           print(r)

# ##unpythonic
# def unpythonic(list):
#   print('My unpythonic one')
#   for z in range(len(list)-1, -1, -1):
#           print(f'({z},{list[z]})')

# pythonic(xs)
# unpythonic(xs)

# Mandelbrot set problem baby
N = 500
X = np.linspace(-2, 1, 500)
Y = np.linspace(-1.5, 1.5, 500)
X_list = X.tolist()
Y_list = Y.tolist()

mandel0 = np.zeros((N,N),int)
n_max = 25

for x in X_list:
        for y in Y_list:
                x_n = 0
                y_n = 0
                iterations = 0
                while iterations < n_max and (x_n**2) + (y_n**2) <= 4:
                                xtemp = (x_n**2) - (y_n**2) + x
                                y_n = 2*x_n*y_n + y
                                x_n = xtemp
                                iterations += 1
                                x_i = X_list.index(x)
                                y_i = Y_list.index(y)
                                
                mandel0[x_i,y_i] = iterations

mandelreal = mandel0.transpose()
plt.imshow(mandelreal)
plt.show()

## 3d brot
# Y_vert = Y[:,np.newaxis]
# ax = plt.axes(projection = '3d')
# ax.set
# ax.plot_surface(X,Y_vert,mandelreal,cmap=cm.plasma)
# plt.show()
