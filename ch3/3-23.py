# -*- coding: utf-8 -*-
"""
Created on Tue Nov 10 16:44:34 2026

@author: 刘小龙
"""

i = 9
while i > 0:
    j = 1
    while j < i + 1:
        #print(f"{j}×{i}={i*j:>2}", end="  ")
        print(f"{j}×{i}={i*j:2}", end="  ")
        j += 1
    i -= 1
    print()
