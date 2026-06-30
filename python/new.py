from module import *
from math import sqrt

p = float(input("Enter principle: "))
t = float(input("Enter time: "))
r = float(input("Enter rate: "))

print(f'Simple interest is {simpleInterest(p,t,r):.3f}')