import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from dfit import Dfit
from numpy import exp

### Problem2
data2 = pd.read_excel("data2.xlsx")
print(list(data2))

c0, c1, c2 = list(data2)

xs = data2[c0].to_numpy()
ys = data2[c1].to_numpy()
yerrs = data2[c2].to_numpy()

# plt.errorbar(xs, ys, yerrs, fmt ='bo', capsize = 5)
# plt.xlabel(c0)
# plt.ylabel(c1)
# plt.show()

# def polynomial(x, p0, p1, p2, p3, p4, p5):
#     """models funct up to 5th degree (and then?!)"""
#     return(p0 + p1*x + p2*x**2 + p3*x**3 + p4*x**4 + p5*x**5)

# linfit = Dfit(polynomial, xs, ys, yerrs, varies = [True, True])
# cubfit = Dfit(polynomial, xs, ys, yerrs, varies = [True, True, True])
# quadfit = Dfit(polynomial, xs, ys, yerrs, varies = [True, True, True, True])

# ##this one is the one that best fits per the uncertainties not being larger than the paramaters and the chi sq not changing much from plot to plot
# linfit.plotfit(xlabel = c0, ylabel = c1)
# linfit.printfit()

# cubfit.plotfit(xlabel = c0, ylabel = c1)
# cubfit.printfit()

# quadfit.plotfit(xlabel = c0, ylabel = c1)
# quadfit.printfit()

# ###Problem3
# data3 = pd.read_excel("data3.ods")
# print(list(data3))

# d0, d1, d2 = list(data3)

# xs0 = data3[d0].to_numpy()
# ys0 = data3[d1].to_numpy()
# yerrs0 = data3[d2].to_numpy()

# plt.errorbar(xs, ys, yerrs, fmt ='bo', capsize = 5)
# plt.xlabel(c0)
# plt.ylabel(c1)
# plt.show()

# def polynomial(x, p0, p1, p2, p3, p4, p5):
#     """models funct up to 5th degree"""
#     return(p0 + p1*x + p2*x**2 + p3*x**3 + p4*x**4 + p5*x**5)

# linfit = Dfit(polynomial, xs0, ys0, yerrs0, varies = [True, True])
# cubfit = Dfit(polynomial, xs0, ys0, yerrs0, varies = [True, True, True])
# quadfit = Dfit(polynomial, xs0, ys0, yerrs0, varies = [True, True, True, True])
# quinfit = Dfit(polynomial, xs0, ys0, yerrs0, varies = [True, True, True, True, True])

# ##this one is the one that best fits per the uncertainties not being larger than the paramaters and the chi sq not changing much from plot to plot
# linfit.plotfit(xlabel = d0, ylabel = d1)
# linfit.printfit()

# cubfit.plotfit(xlabel = d0, ylabel = d1)
# cubfit.printfit()

# quadfit.plotfit(xlabel = d0, ylabel = d1)
# quadfit.printfit()

# ##this one fits best
# quinfit.plotfit(xlabel = d0, ylabel = d1)
# quinfit.printfit()

# ###Problem4
# """Read data from a file an fit to a model of a gaussian
# plus a linear background, using Dfit.
# """
# # Read the data into a Pandas dataframe and get the column names
# p4data = pd.read_excel('peak4.xlsx')
# print(list(p4data))

# # # Convert the dataframe columns to Numpy arrays.
# c0,c1 = list(p4data)    # get the column names
# xs = p4data[c0].to_numpy()
# ys = p4data[c1].to_numpy()

# def gauss(x,aa,x0,w,bb0,bb1,bb2):
#     """Model function: Gaussian plus linear background & quadratic background"""
#     return aa*exp(-(x-x0)**2/(2*w**2)) + bb0 + bb1*x + bb2*x**2

# def gauss2(x,aa,x0,w,bb0,bb1):
#     """Model function: Gaussian plus linear background"""
#     return aa*exp(-(x-x0)**2/(2*w**2)) + bb0 + bb1*x
# # x_0 is the average area, showing up near 5 for our data - w is the roughly half the width of the guassian, close to 1 - guess next time based on 
# # Use Dfit to fit the data.
# guesses = [3,5,1,1,0,1]   # parameter guesses
# guesses2 = [3,5,1,1,0] 
# p4fit = Dfit(gauss,xs,ys,p0s=guesses)
# p5fit = Dfit(gauss2, xs,ys, p0s = guesses2)
# p5fit.printfit()
# p4fit.plotfit(xlabel=c0,ylabel=c1)
# p5fit.plotfit(xlabel=c0,ylabel=c1)
# p4fit.printfit()

##Problem6

def gauss(x,aa,x0,w,bb0,bb1):
    """Model function: Gaussian plus linear background"""
    return aa*exp(-(x-x0)**2/(2*w**2)) + bb0 + bb1*x

def lorenz(x,aa,x0,w,bb0,bb1):
    """Model function: lorentzian plus linear background"""
    return (aa/(1+(((x-x0)/w)**2))) + bb0 + bb1*x

gl1 = pd.read_excel('gl1ODS.ods')
gl2 = pd.read_excel('gl2ODS.ods')

g10, g11 = list(gl1)
g20, g21 = list(gl2)

xs_1 = gl1[g10].to_numpy()
xs_2 = gl2[g20].to_numpy()

ys_1 = gl1[g11].to_numpy()
ys_2 = gl2[g21].to_numpy()

guesses = [1, 1, 1, 1, 1]
gl1fit = Dfit(lorenz, xs_1, ys_1, p0s = guesses)
gl2fit = Dfit(gauss, xs_2, ys_2, p0s = guesses)

gl1fit.plotfit(xlabel = g10, ylabel = g11)
gl1fit.printfit()
gl2fit.plotfit(xlabel = g20, ylabel = g21)
gl2fit.printfit()

# gl1 fits better with the lorenz, gl2 fits better with the gauss. did not check what happens when you change the guesses