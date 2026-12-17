## PROBLEM2
import numpy as np
from numpy import sqrt, arctan, pi
#
# S = 1000
#
# n = 0
# summed = 0
#
# while summed < S:
#     n += 1
#     ncubed = n**3
#     print(ncubed)
#     summed += ncubed
#     print(summed)
# print(summed)
#
## PROBLEM 3

# s = 1
# while s > 0:
#     s = int(input('enter that shit: '))
#     n = 0
#     summed = 0
#     while summed < s:
#         n += 1
#         ncubed = n**3
#         summed += ncubed
#     print(f'this is the sum: {summed} and its the next sum after {s}')

## Problem 4

# x = 1
# shmist = []
# while x > 0:
#     x = float(input('enter reading zawg: '))
#     if x > 0:
#         shmist.append(x)
#     else:
#         print('okie list done')
# print(shmist)

##Problem 5
# x = 1
# shmist = []
# while x > 0:
#     x = float(input('enter reading zawg: '))
#     if x > 0:
#         shmist.append(x)
#     else:
#         print('okie list done')
#         print()
# n = len(shmist)
# avg = sum
# print(f'shmist is:')
# print(f'number in shmist {n}')
# print(f'avg in shmist {sum(shmist)/n}')
# print(f'min in shmist {min(shmist)}')
# print(f'max in shmist {max(shmist)}')

#Problem 8
# zero_ten = list(range(0,11))
# print(zero_ten)
#
# one_ten = list(range(1,11))
# print(one_ten)
#
# three_by_three = []
# john = 0
# jihn = 0
#
# while john < 9:
#     jihn += 3
#     list.append(three_by_three, jihn)
#     john += 1
# print(three_by_three)
#
# fifty_by_ten = []
# gohn = 0
# gihn = 50
#
# while gohn < 5:
#     list.append(fifty_by_ten, gihn)
#     gihn -= 10
#     gohn += 1
# print(fifty_by_ten)
#
# ## Problem 9
# myfatstupidlist = [x for x in range(0,21)]
# print(myfatstupidlist)
#
# my2ndfatterstupiderlist = [x for x in range(0,21) if x%5]
# print(my2ndfatterstupiderlist)
#
# burgerkinglist =[]
#
# for a in [10,20,30]:
#     for b in [3,7,9]:
#         list.append(burgerkinglist, a + b)
#
# print(burgerkinglist)

#problem10
"""NameerK, 09/24/26
Takes an input N max (principle quantum number)
and gives the other quantum numbers l and m,
with # of states with each N given"""

n_max = int(input('throw that thing in there (gimme a max N!): '))
print("")


for n in range(1,n_max+1):
    e_states = n**2
    n_states = 0
    for l in range(0,n):
        for m in range(-l,l+1):
            print(f'n = {n}     l = {l}     m = {m}')
            n_states += 1
            if n_states == e_states:
                print(f'Total states with n = 1: {n_states}')
                print("")

# #Problem 11
x = 1
y = 0

# while x != 0:
#     x = int(input('x? '))
#     y = int(input('y? '))
#     r = sqrt((x ** 2) + y ** 2)
#     theta = arctan(y / x)
#     print(f'r = {round(r,6)}, theta = {round(theta,6)}')


# # Problem 12a
# x = 1
# y = 0

# while x != 0:
#     x = int(input('x? '))
#     y = int(input('y? '))
#     if x > 0:
#         theta = arctan(y / x)
#     elif x < 0 and y > 0:
#         theta = arctan(y / x) + pi
#     elif x < 0 and y < 0:
#         theta = -pi + (arctan(y/x))

#     r = sqrt((x ** 2) + y ** 2)
#     print(f'r = {round(r,6)}, theta = {round(theta,6)}')

# ##Problem 12b

# x = 1
# y = 0

# while x != 0:
#     x = int(input('x? '))
#     y = int(input('y? '))
#     r = sqrt((x ** 2) + y ** 2)
#     theta = np.arctan2(y, x)
#     print(f'r = {round(r,6)}, theta = {round(theta,6)}')


