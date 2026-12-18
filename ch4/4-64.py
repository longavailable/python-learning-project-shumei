# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 16:29:50 2026

@author: 刘小龙
"""

# map()

seq1 = [1, 2, 3, 5, 6]
m1 = map(str, seq1)
print(m1, list(m1))

m2 = map(lambda x: x**3-1, seq1)
print(list(m2))

seq2 = [10, 9, 8, 7, 6]
m3 = map(lambda x,y: x*y, seq1, seq2 )
#print(list(m3))
#print(list(m3))
for x in m3:
    if x > 20:
        print(x)
