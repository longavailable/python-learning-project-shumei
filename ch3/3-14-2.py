# -*- coding: utf-8 -*-
"""
Created on Fri Nov  6 16:08:24 2026

@author: 刘小龙
"""

from random import randint, seed

seed(888)

sum = 0

while sum < 1000:
    tmp = randint(1, 100)
    sum += tmp
    #print(tmp, end=" ")
    print(tmp, sum)
    
print(f"Sum is {sum}")

#%%
from random import randint, seed

#seed(888)

sum = 0

while sum < 1000:
    tmp = randint(1, 100)
    sum += tmp
    #print(tmp, end=" ")
    print(tmp, sum)
else:
    print("else后的语句块执行了")    
print(f"Sum is {sum}")
#%%
from random import randint, seed

#seed(888)

sum = 0

while sum < 1000:
    tmp = randint(1, 100)
    sum += tmp
    #print(tmp, end=" ")
    print(tmp, sum)
    if tmp%10 == 0: break
else:
    print("else后的语句块执行了")    
print(f"Sum is {sum}")












