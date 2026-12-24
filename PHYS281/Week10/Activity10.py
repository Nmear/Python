import numpy as np
from numpy import sin
import matplotlib.pyplot as plt
import scipy.integrate as spint

###problems

#Problem2and3
def P2():
    R = 10e3 # resistance (ohms)
    C = 1e-6 # capacitance (farads)
    A = 2.0  # Voltage (volts)
    # O = 50   # angular velocity1 (rads/s)
    O = 300  # angular velocity2 (rads/s)
    t_min = 0
    t_max = 0.09
    RCinv = 1/(R*C)
    nn = 75


    ##eulers seems to start having problems around 150 data points, but resolution seems to be worth it at the lowest 300 being safe
    ##completely destroyed once you get below 50 points roughly
    ##Rk2 gives good approximation at half the values (75 N's) where Eulers has problems

    tr = np.array(np.linspace(t_min, t_max, 1000))
    tr2 = np.array(np.linspace(t_min, t_max, nn))
    tspan = tr[0],tr[-1]
    Vout0 = [0.]

    def vint(tt):
        """Finds voltage into system"""
        return A*sin(O*tt)

    def func(t, vout):
        """Computes dV_out(t)/dt"""
        return (vint(t) - vout)*RCinv

    slushion = spint.solve_ivp(func, tspan, Vout0, t_eval=tr)
    yr = slushion.y[0]

    yeuler = np.zeros(nn)
    h = (t_max-t_min)/(nn-1)
    yeuler[0] = Vout0[0]
    for i in range(nn-1):
        yi = yeuler[i]
        ti = tr2[i]
        yeuler[i+1] = yi + h*func(ti,yi)

    yreek = np.zeros(nn)
    yreek[0] = Vout0[0]
    for j in range(nn-1):
        yj = yreek[j]
        tj = tr2[j]
        k1 = h*func(tj, yj)
        k2 = h*func(tj+h/2, yj+k1/2)
        yreek[j+1] = yj+k2

    # plt.plot(tr, vint(tr), label=r"$\ V_{in}(t) $")
    plt.plot(tr2, yeuler, label=f"Euler's method ({nn} points)")
    plt.plot(tr2, yreek, label=f"RK2 method ({nn} points)")
    plt.plot(tr, yr, label=r"$\frac{dV_{out}(t)}{dt} $")
    plt.xlabel('t')
    plt.xlim(left=0)
    plt.ylabel('y')
    plt.legend()
    plt.show()



##callers
P2()


    
