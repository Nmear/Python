import numpy as np
import matplotlib.pyplot as plt
import scipy as sp
from numpy import sin, pi
from math import radians, sqrt
import pandas as pd
import scipy.stats as st
from scipy.optimize import curve_fit

M = 0.876
X1 = 3

R1 = 0.214
R2 = 0.146
R3 = 0.082
R4 = 0.011


def x(r_i, i):
    d_i = sqrt(((R1-r_i)**2) + (2*M*(i-1))**2)
    # print(d_i)
    x_i = X1 + (R1-r_i) + d_i
    return(x_i)

X2 = x(R2, 2)
X3 = x(R3, 3)
X4 = x(R4, 4)

# print(X1, X2, X3, X4)

r1d = np.loadtxt(fname='r_3.CSV',delimiter=',',skiprows=25,usecols=(0,1,2,3))
# r2d = pd.read_csv('r_3.CSV')
# r3d = pd.read_csv('r_2.CSV')
# r4d = pd.read_csv('r_1.CSV')

t1 = r1d[0:,0];
c1 = r1d[0:,1];
s1 = r1d[0:,3];

def AvsT(t, a, color):
    plt.plot(t, a, color)
    plt.title('Amplitude vs Time')
    plt.xlabel('Time [s]')
    plt.ylabel('Amplitude [V]')
    plt.grid()
    plt.show()

ndp=100
nstrt=4950

t11 =t1[nstrt:nstrt+ndp-1]
c11 =c1[nstrt:nstrt+ndp-1]
s11 =s1[nstrt:nstrt+ndp-1]

# plt.figure(figsize=(25,8))
# AvsT(t11,c11,'b')
# plt.figure(figsize=(25,8))
# AvsT(t11,s11,'g')

def nsin(x, a, f, phase, offset):
    return a*sin(2*pi*x*f-phase) + offset

# def guesser(t,y):
#     n = len(t)
#     jj = 0
#     for i in range(1,n-1,1):
#         if (t[i]<=0.0 and t[i+1]>0.0):
#             jj=i-1

#     guess_out = np.zeros(4)
#     guess_out[1]=100.0e6
#     gmax = -9e20
#     gmin= +9e20
#     gave=0.0
#     flag=0
#     k=200
#     for i in range(jj,jj+k-1,1):
#         gave=gave+y[i]
#         if y[i] > gmax:
#             gmax = y[i]
#         if y[i] < gmin:
#             gmin = y[i]
        
#     gave = gave/k
#     if gave<1e-10:
#         gave=0.0
#     guess_out[3]=gave
#     guess_out[0]=(gmax-gmin)/2.0
#     flag = 0
#     j = 0
#     for i in range(jj,jj+k-1,1): #phase
#         if ((flag==0) and (t[i]>=0.0)):
#             if ((y[i+1]-gave>0.0) and (y[i]-gave<0.0)):
#                 flag=1
#                 j=1
#     slope = (y[j+1]-y[j])/(t[j+1]-t[j])
#     t0 = t[j] - (y[j]-gave)/slope
#     gphase = 2.0*pi*guess_out[1]*t0
#     if gphase>2.0*pi:
#         gphase=gphase-2.0*pi
#     guess_out[2] =gphase
#     return guess_out


def guesser(t,y):
    n = len(t)
    jj = 0                           # find t(jj) ~= 0
    for i in range(1,n-1,1):
        if (t[i]<=0.0 and t[i+1]>0.0):
            jj=i-1

    guess_out = np.zeros(4)
    guess_out[1]=100.0e6
    gmax = -9e20
    gmin = +9e20
    gave = 0.0
    flag = 0
    k = 200                         # number of points used to make guess
    for i in range(jj,jj+k-1,1):    # get offset and amplitude
        gave=gave+y[i]
        if y[i] > gmax:
            gmax = y[i]
        if y[i] < gmin:
            gmin = y[i]


    gave = gave/k
    if gave < 1e-10:
            gave = 0.0
    guess_out[3] = gave
    guess_out[0] = (gmax-gmin)/2.0
    flag = 0
    j = 0
    for i in range(jj,jj+k-1,1):    # get phase
        if ((flag == 0) and (t[i]>=0.0)):
            if ((y[i+1]-gave>0.0) and (y[i]-gave<0.0)):   # first zero crossing
               flag = 1
               j = i

    slope = (y[j+1]-y[j]) / (t[j+1]-t[j])
    t0 = t[j] - (y[j]-gave)/slope         # estimate of zero crossing time
    gphase = 2.0*pi*guess_out[1]*t0
    if gphase>2.0*pi:
        gphase=gphase-2.0*pi
    guess_out[2] = gphase
    return guess_out

guess = guesser(t1,c1)
print(f'the phase guess is {guess[2]:.3f}')
c1g=guess[2]

out_sine,out_cov=curve_fit(nsin,t1,c1,p0=guess)
err_ampl = sqrt(out_cov[0,0])
err_freq = sqrt(out_cov[1,1])
err_phase = sqrt(out_cov[2,2])
err_offset = sqrt(out_cov[3,3])
#print(out_sine)
#print("Uncertainties:",err_ampl,err_freq,err_phase,err_offset)
phase_clk1=out_sine[2]
err_phase_clk1 = err_phase
freq=out_sine[1]
print(f'The first clock phase is {phase_clk1:.3f} +/- {err_phase_clk1:.3f}')
print(f'The frequency is {freq:.5E} +/- {err_freq:.1E}')

fitrange=np.linspace(t11[0],t11[-1],1000)
fitfunc=nsin(fitrange,out_sine[0],out_sine[1],out_sine[2],out_sine[3])

plt.figure(figsize=(25,8))
plt.scatter(t11,c11)
AvsT(fitrange, fitfunc, 'r')

print(f'The clock phase is {phase_clk1:.3f} +/- {err_phase_clk1:.3f}, guess was {c1g:.2f}')
print(f'The signal phase is {phase_sig1:.3f} +/- {err_phase_sig1:.3f}, guess was {sig1_guess:.2f}')
print(f'The frequency is {freq:.5E} +/- {err_freq:.1E}')

## repeat for other csvs and find signal - clock phase shift for each CSV
## 




