# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 16:46:32 2026

@author: 刘小龙
"""

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

set3 = set1 & set2 # intersection()
print("*"*30, set1, id(set1), set2, id(set2), set3, id(set3), sep="\n")
set3 = set1 | set2 # union
print("*"*30, set1, id(set1), set2, id(set2), set3, id(set3), sep="\n")
set3 = set1 - set2  # set1.difference(set2)
print("*"*30,set1, id(set1), set2, id(set2), set3, id(set3), sep="\n")
set3 = set2 - set1 # set2.difference(set1)
print("*"*30,set1, id(set1), set2, id(set2), set3, id(set3), sep="\n")

set3 = set2 ^ set1 # symmetric difference
print("*"*30,set1, id(set1), set2, id(set2), set3, id(set3), sep="\n")

print((set1 | set2) - ( set1 & set2))