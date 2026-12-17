import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
## making panda data frames for data
df = pd.read_csv("Blackdiskplastic.csv")
cf = pd.read_csv("BlackdiskAcrylic.csv")

# print(df.head())
# print(cf.head())
# print(df["Time (s) Run #6"])
# print(df["Temperature (°C) Run #6"])
# print(cf["Time (s) Run #7"])
# print(cf["Temperature (°C) Run #7"])

##turning df's into arrays
araypl = df[["Time (s) Run #6", "Temperature (°C) Run #6"]]
arayacryl = cf[["Time (s) Run #7", "Temperature (°C) Run #7"]]

## now to numpy array
araypl = araypl.to_numpy()
arayacryl = arayacryl.to_numpy()

##transposing to make it two rows instead of columns
araypl = araypl.transpose()
arayacryl = arayacryl.transpose()

# print(araypl.shape)
# print(arayacryl.shape)

##plotting plastic array - whole graph first followed by cooling curve
def plotTempvsTime(time, temp, color):
    plt.plot(time, temp, color)
    plt.title('Temp vs Time')
    plt.xlabel('Time [s]')
    plt.ylabel('Temp [C]')
    plt.grid()
    plt.show()

#plotTempvsTime(araypl[0], araypl[1], 'r.')
    ##making the cooling curve by finding max and setting that as our beginning
plmax = np.argmax(araypl[1])
araypl_cool = araypl[0:2, plmax:]
print(araypl_cool)

#plotTempvsTime(araypl_cool[0], araypl_cool[1], 'b.')

##doing the same for acrylic
def plotTempvsTime(time, temp, color):
    plt.plot(time, temp, color)
    plt.title('Temp vs Time')
    plt.xlabel('Time [s]')
    plt.ylabel('Temp [C]')
    plt.grid()
    plt.show()

#plotTempvsTime(arayacryl[0], arayacryl[1], 'r.')

acrylmax = np.argmax(arayacryl[1])
arayacryl_cool = arayacryl[0:2, plmax:]
print(arayacryl_cool)

#plotTempvsTime(arayacryl_cool[0], arayacryl_cool[1], 'b.')

##splicing arrays to only have our the temp range
Tmax = 60.0
Tmin = 40.0
## plastic 
Tpl_aray = np.logical_and(araypl_cool[1] < Tmax, araypl_cool[1] > Tmin)
plindices = np.where(Tpl_aray)[0]
araypl_interval = araypl_cool[0:2, plindices]
print(plindices)

    ##plotting new interval graphs
Tbasep = 25.0
plt.plot(araypl_interval[0], np.log(araypl_interval[1]-Tbasep), 'g.')
plt.title('Plastic ln(temp) vs Time')
plt.xlabel('Time [s]')
plt.ylabel('ln(T-Tb) [V]')
plt.grid()
plt.show()

## acrylic 
Tacryl_aray = np.logical_and(arayacryl_cool[1] < Tmax, arayacryl_cool[1] > Tmin)
acrylindices = np.where(Tacryl_aray)[0]
arayacryl_interval = arayacryl_cool[0:2, acrylindices]
print(acrylindices)

    ##plotting new interval graphs
Tbasea = 27.0
plt.plot(arayacryl_interval[0], np.log(arayacryl_interval[1]-Tbasea), 'r.')
plt.title('Acrylic ln(temp) vs Time')
plt.xlabel('Time [s]')
plt.ylabel('ln(T-Tb) [V]')
plt.grid()
plt.show()


## making linear fit line with no error bars for plastic
zpl, covpl = np.polyfit(araypl_interval[0], np.log(araypl_interval[1]-Tbasep), 1, cov=True)
# print(z)
# print(cov)
delta_1pl = np.sqrt(covpl[0,0])
delta_2pl = np.sqrt(covpl[1,1])
# print(delta_1)
# print(delta_2)
print(f'the plastic slope is '+"{:.4}".format(zpl[0]) + "+/-" + "{:.2}".format(delta_1pl))
print('or rewritten as (' + "{:.4}".format(100000*zpl[0]) + " +/- " + "{:.2}".format(100000*delta_1pl) + ")e-05")

plt.xlim(500,800)
plt.ylim(2.5, 4.0)
plt.scatter(araypl_interval[0], np.log(araypl_interval[1]-Tbasep), color = 'green')
xrange = np.arange(300)+500
ycoord = (zpl[0]*xrange) + zpl[1]
plt.plot(xrange,ycoord)
plt.grid()
plt.show()

## making linear fit line with no error bars for acrylic
za, cova = np.polyfit(arayacryl_interval[0], np.log(arayacryl_interval[1]-Tbasea), 1, cov=True)
# print(z)
# print(cov)
delta_1a = np.sqrt(cova[0,0])
delta_2a = np.sqrt(cova[1,1])
# print(delta_1)
# print(delta_2)
print(f'the acrylic slope is '+"{:.4}".format(za[0]) + "+/-" + "{:.2}".format(delta_1a))
print('or rewritten as (' + "{:.4}".format(100000*za[0]) + " +/- " + "{:.2}".format(100000*delta_1a) + ")e-05")

plt.xlim(500,800)
plt.ylim(2.5, 4.0)
plt.scatter(arayacryl_interval[0], np.log(arayacryl_interval[1]-Tbasea), color = 'red')
xrange = np.arange(300)+500
ycoord = (za[0]*xrange) + za[1]
plt.plot(xrange,ycoord)
plt.grid()
plt.show()
