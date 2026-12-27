#Write a program to simulate rolling a 20-sided dice.

import random as rng

n = int(input("number of dice rolls: "))

for i in range(n):
    roll = rng.randint(1,20)
    print('roll ',i,': ',roll,sep='')

