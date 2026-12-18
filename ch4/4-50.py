# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 16:58:39 2026

@author: 刘小龙
"""

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
set3 = {4, 5}

print(set1 > set3)  # T
print(set1 >= set3) # T
print(set1 > set2)  # F
print(set3 < set2)  # T
print(set3 <= set2) # T
print(set3 == set2) # F
print(set3 == set1.intersection(set2))  # T
print(set3 != set1.union(set2)) # T