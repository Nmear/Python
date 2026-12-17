import pandas as pd
import numpy as np
from numpy import sqrt, cos, sin, newaxis
import matplotlib.pyplot as plt

# define a function of 2 variables
def f(x,y):
    r = sqrt(x**2 + y**2)
    return cos(r)

pts = 100
xs = np.linspace(-20, 20, pts)
ys = np.linspace(-20, 20, pts)[:,newaxis]

print(xs)
print(ys)

fs = f(xs,ys)

# plt.imshow(fs)
# plt.colorbar()
# plt.show()



ax = plt.axes(projection="3d")
ax.plot_surface(xs, ys, fs, cmap="plasma")
ax.set
ax.set_zlim(-4,4)
ax.set_xlim(-5,5)
ax.set_ylim(-5,5)

plt.show()