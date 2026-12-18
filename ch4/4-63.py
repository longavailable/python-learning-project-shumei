# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 16:06:07 2026

@author: 刘小龙
"""

# range()
# zip()

#zip(seq1, seq2, seq3, ...)

seq1 = [1,2,3,4]
seq2 =  [5,6,7,8,9]
seq3 = ['a', 'b', 'c', 'd', 'e', 'f']

z = zip(seq1, seq2, seq3)   # range() # iterable  zip() # iterator
print(type(z))
print(list(z))

z2 = zip(seq3, seq1)
dict2 = dict(z2)

dict3 = dict(zip(seq3, seq2))

print(dict2, dict3)
print(dict2["a"])

z = zip(seq1, seq2, seq3)
for i, j, k in z:
    print(i + j, k)
print(list(z))