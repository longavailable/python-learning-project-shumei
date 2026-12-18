# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 16:44:59 2026

@author: 刘小龙
"""

# filter()
# filter(func, seq)

seq1 = [1, 2, 3, 5, 6]
print(seq1)
f1 = filter(lambda p:p>5, seq1)
print(list(f1))

m1 = map(lambda p:p>5, seq1)
print(list(m1))