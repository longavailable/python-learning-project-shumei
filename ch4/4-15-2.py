# -*- coding: utf-8 -*-
"""
Created on Tue Nov 24 16:34:11 2026

@author: 刘小龙
"""

print(all([1,2,3]))
print(all([1,0,3]))
print(all([1,[], 3]))
print(all('abc'))
print(all('abc0'))
print(all([]), "★")

print(any([0, "", []]))
print(any([0, "", 5]))
print(any([0, "", {}]))
print(any([0, "", ()]))
print(any([0, "", (), None, False]))
print(any([]), "★")