import numpy as np
import random
import matplotlib.pyplot as plt
import math
import scipy.stats as st
# import pandas as pd
#
# x = [1*1, 3*2, 4*3, 5*6, 6*9, 7*11, 8*8, 9*8, 10*6, 11*2, 12, 13]
# print(sum(x))
# (print(sum(x)/58))
#
# print(60*sum(x)/58)
#
# print(12/423)

# this is our mean
mean =5
# here, since we know the sqrt of the mean is the fuckass lowercase sigma,
# the sd, we can just make the range of our distriubtion into 4 sds
# away from the mean in either direction
upperlim = mean + 4*math.sqrt(mean)
lowerlim = mean - 4*math.sqrt(mean)

# the math.trunc function truncates the numbers for their integer
# components, making the range of our soon to be thing not some gross decimals
iupperlim = math.trunc(upperlim)
ilowerlim = math.trunc(lowerlim)
#this just stops it from being negative
if ilowerlim < 0:
    ilowerlim = 0
poissonprob = np.array([])
print(ilowerlim,iupperlim)

xrange = list(range(ilowerlim,iupperlim+1))
print(xrange)

#this makes our poisson distribution function for the range
#from our lower to upper limit, we take e to the negative mean (math.exp function)
# multiply it by our mean to the i in our range, then use the factorial
# function to do the factorial of each i in the range for the denominator
# then it appends the element to the list we need
### for i in range(ilowerlim,iupperlim+1):
###   poissonprob = np.append(poissonprob,math.exp(-1*mean)*mean**i/math.factorial(i))
### print(poissonprob)


#^this code is uh not really needed unless we want to use the following
# format to make our plot:
# plt.xticks()
# plt.bar(xrange, poissonprob)
# plt.show()

# if we do not want to use that (and use integrated scipy shit,
# here ya go: make x range, print to verify as earlier. Then use the
#bar plot command, set the arguments to be our range we made, and then use
# the scipy stats function for the poisson probability mass function,
# placing the x range and our mean in there for the args)

plt.bar(xrange, st.poisson.pmf(xrange, mean))
plt.show()

x = np.linspace(ilowerlim,iupperlim,1000)
y = st.norm.pdf(x,mean,math.sqrt(mean))
plt.plot(x,y)
plt.show()

