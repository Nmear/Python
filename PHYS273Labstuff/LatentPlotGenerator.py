import matplotlib.pyplot as plt
import numpy as np
import scipy as sp
from numpy import cos, sqrt, sin, tan, log, arctan2, pi, linspace, arccos
import pandas as pd
import scipy.stats as stats
# from scipy import linregress

#make data frame of csv, turn mass and elapsed time into arrays
lldf = pd.read_csv('LatentLabDataPYPY.csv')

aratmt = lldf[['mass', 'timestamp']].dropna()
aratmtnp = aratmt.to_numpy()

poop = np.array_split(aratmtnp, 6)
a, b, c, d, e, f = poop

def thedamnRplot(apoop):
    rong = stats.linregress(apoop[:,1],apoop[:,0])
    return round(rong.slope, 4), round(rong.stderr, 4)

john=[]
sean=[]

j1,s1 = thedamnRplot(a)
john.append(-j1)
sean.append(s1)
j2,s2 = thedamnRplot(b)
john.append(-j2)
sean.append(s2)
j3,s3 = thedamnRplot(c)
john.append(-j3)
sean.append(s3)
j4,s4 = thedamnRplot(d)
john.append(-j4)
sean.append(s4)
j5,s5 = thedamnRplot(e)
john.append(-j5)
sean.append(s5)
j6,s6 = thedamnRplot(f)
john.append(-j6)
sean.append(s6)

powerrat = [4.02,9.10,12.30,16.46,21.10,25.20]

steez = stats.linregress(powerrat,john)
mxplusb=[]
for q in powerrat:
    mario=steez.slope*q + steez.intercept
    mxplusb.append(mario)
    
plt.plot(powerrat, mxplusb, '--', color='orange')
print(f'y = {round(steez.slope,5)}x +/- {round(steez.stderr, 5)}x + [{round(steez.intercept, 4)} +/- {round(steez.intercept_stderr, 4)}]')
plt.scatter(powerrat,john)
print(sean)
plt.errorbar(powerrat, john, yerr=sean, fmt = 'o')
plt.xlabel(r'$\ P$ (W)')
plt.ylabel(r'$\ R$ (g/s)')
plt.title('LN2 Evaporation as Electrical Power Increases')
plt.xticks(np.arange(2,27, step=4))
plt.yticks(np.arange(0.115,0.236, step=0.015))
plt.show()

# thesubplot, ax = plt.subplots(3,2, sharey = True)

# def subplotcreator(ax1, ax2, arrat, power):
#     ax[ax1,ax2].scatter(arrat[:,1], arrat[:,0])
#     ax[ax1,ax2].set_title(power, fontsize = 10)
#     ax[ax1,ax2].set_xlabel('Time (s)')
#     ax[ax1,ax2].set_ylabel('Mass (g)')
#     # ax[ax1,ax2].yticks(np.arange(175,275,step=20))
#     ram = stats.linregress(arrat[:,1],arrat[:,0])
#     print()
#     print(f'y = [{round(ram.slope, 4)} +/- {round(ram.stderr, 4)}] + [{round(ram.intercept, 4)} +/- {round(ram.intercept_stderr, 4)}]')
#     p = np.polynomial.polynomial.Polynomial.fit(arrat[:,1], arrat[:,0], 1)
#     # ax[ax1,ax2].plot(arrat[:,1], p(arrat[:,1]), "--", color='orange')
#     ax[ax1,ax2].plot(arrat[:,1], ((ram.slope*arrat[:,1])+ram.intercept), '--', color='orange')
#     # p2 = p.convert().coef
#     # print(p)

# subplotcreator(0,0,a, r'$\ P$ = 4.02 W')
# subplotcreator(0,1,b, r'$\ P$ = 9.10 W')
# subplotcreator(1,0,c,r'$\ P$ = 12.30 W')
# subplotcreator(1,1,d,r'$\ P$ = 16.46 W')
# subplotcreator(2,0,e,r'$\ P$ = 21.10 W')
# subplotcreator(2,1,f,r'$\ P$ = 25.20 W')
# plt.yticks(np.arange(170,291,step=20))
# plt.show()




