"""NameerK, 09/19/26 - A program for the Satistics Problem Set
P1 rolls a selected amount of dice 20 times, taking a mean, sd, and error
each cycle. Presents summary stats for all trials at the end, and generates a histogram. Also creates histogram 
for 1 or 5 dice 20 roll cycles depending on preset data.

P2

P3
 """
import random as rd
import numpy as np
import matplotlib.pyplot as plt

##P1##

##rolling dice
x = int(input('how many dice '))
roll_results = []
i = 0
meanlist = []
CLTlist = []

while i < 20:
    for _ in range(x):
        roll = rd.randint(1, 6)
        roll_results.append(roll)

    n = len(roll_results)
    mean = sum(roll_results)/n
    sd = np.std(roll_results, ddof=1)

    meanlist.append(mean)

    print(f'mean is: {round(mean, 3)}, sd is {round(sd, 3)}, and error is {round(sd/np.sqrt(n), 3)}')
    roll_results = []

    i += 1
##stats display
n_mean = len(meanlist)
mean_of_means = sum(meanlist)/n_mean
sd_mean = np.std(meanlist, ddof=1)
print("")
print(meanlist)
print(f'mean of means is {round(mean_of_means,3)}')
print(f'sd of means is {round(sd_mean,3)}')
print(f'error of means is {round(sd_mean/np.sqrt(n_mean), 3)}')
print("")

##generating plot of 20x die

plt.hist(meanlist, bins=[0,0.6,1.1,1.6,2.1,2.6,3.1,3.6,4.1,4.6,5.1,5.6,6.1], color ='skyblue', edgecolor = 'black')
plt.title('20_Dice_Means Histogram')
plt.xlabel('Trial Means')
plt.ylabel('Number of Rolls')
plt.show()

## one die
unodie_list = [5,2,4,1,1,1,6,5,6,6,5,2,6,4,5,6,2,5,4,3]

uno_mean = sum(unodie_list)/len(unodie_list)
uno_sd = np.std(unodie_list, ddof =1)
uno_error = uno_sd / np.sqrt(len(unodie_list))

print(f'one die roll mean is: {round(uno_mean,3)}')
print(f'one die roll sd is: {round(uno_sd,3)}')
print(f'one die roll error is: {round(uno_error,3)}')

plt.hist(unodie_list,bins=[0,1.1,2.1,3.1,4.1,5.1,6.1], color ='skyblue', edgecolor = 'black')
plt.title('1_Dice Histogram')
plt.xlabel('Trials')
plt.ylabel('Number of Rolls')
plt.show()

##five dice

fivedie_meanlist = [3.8,3.6,4,2.8,3.2,4.4,3.8,3.8,4.2,4.8,3.4,3.8,4,3.6,3.2,2.8,1.4]

five_mean = sum(fivedie_meanlist)/len(fivedie_meanlist)
five_sd = np.std(fivedie_meanlist, ddof =1)
five_error = uno_sd / np.sqrt(len(fivedie_meanlist))

print(f'five dice roll mean is: {round(five_mean,3)}')
print(f'five dice roll sd is: {round(five_sd,3)}')
print(f'five dice roll error is: {round(five_error,3)}')

plt.hist(fivedie_meanlist, bins=[0,0.6,1.1,1.6,2.1,2.6,3.1,3.6,4.1,4.6,5.1,5.6,6.1], color ='skyblue', edgecolor = 'black')
plt.title('5_Dice_Means Histogram')
plt.xlabel('Trial Means')
plt.ylabel('Number of Rolls')
plt.show()







