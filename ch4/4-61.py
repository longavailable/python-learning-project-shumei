# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 15:37:26 2026

@author: 刘小龙
"""

list01 = [1, 2, 3, 4, 5, 6, 8]
print(list01)
list02 = [ x ** 0.5 for x in list01 ]
print(list02)
list03 = [ y ** 3 for y in list01 ]
print(list03)
list04 = [ x **2 + 1 for x in list01 if x % 2 !=0 ]
print(list04)
list05 = [ x **3 - 1 for x in list01 if x % 2 == 0 ]
print(list05)
print(list01)

tuple01 = (1, 2, 3, 4, 5, 6, 8)
print(tuple01)
tuple02 = tuple([ x ** 0.5 for x in list01 ])
print(tuple02)