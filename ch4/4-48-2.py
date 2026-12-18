# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 16:10:13 2026

@author: 刘小龙
"""

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

set3 = set1.intersection(set2)
print(set1, id(set1), set2, id(set2), set3, id(set3), sep="\n")

set3 = set1.union(set2)
print(set1, id(set1), set2, id(set2), set3, id(set3), sep="\n")
'''
set1.update(set2)
print(set1, id(set1), set2, id(set2), sep="\n")
'''
set3 = set1.difference(set2)    # 在set1中不在set2中
print(set1, id(set1), set2, id(set2), set3, id(set3), sep="\n")

set3 = set2.difference(set1)
print(set1, id(set1), set2, id(set2), set3, id(set3), sep="\n")

logi1 = set1.issubset(set3) # F
print(logi1)
logi1 = set2.issubset(set3) # F
print(logi1)
logi1 = set2.issuperset(set3)   # T
print(logi1)






