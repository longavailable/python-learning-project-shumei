# -*- coding: utf-8 -*-
"""
Created on Tue Nov  3 17:03:01 2026

@author: 刘小龙
"""
import math
a, b, c = eval(input("请输入三个数："))

s = math.sqrt((a**2 * c**2 - ((a**2+c**2-b**2)/2)**2)/4)

print(s)