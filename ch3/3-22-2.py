# -*- coding: utf-8 -*-
"""
Created on Tue Nov 10 16:28:55 2026

@author: 刘小龙
"""

for i in range(1, 10):
    for j in range(1, i+1):
        #o = i * j
        print(f"{j}×{i}={i*j:>2}", end="  ")
    print()

#%%
for i in range(1, 10):
    for j in range(i, 10):
        #o = i * j
        print(f"{i}×{j}={i*j:>2}", end="  ")
    print("\n" + " "*8*i, end="")
