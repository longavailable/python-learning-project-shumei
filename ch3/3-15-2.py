# -*- coding: utf-8 -*-
"""
Created on Fri Nov  6 16:39:57 2026

@author: 刘小龙
"""

for c in "囊萤映雪":
    print(c, c)
    
#%%
import math

result = math.factorial(5)
print(result)
#%%
n = int(input("请输入一个整数："))

fact = 1
for i in range(1, n+1):
    fact *= i
print(f"{n}的阶乘为{fact}")
