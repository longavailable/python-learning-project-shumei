# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 16:01:09 2026

@author: 刘小龙
"""

list01 = ["hello", "i", "0", "am", "Liu"]
print(list01)
list01.sort()
print(list01)

list01 = ["hello", "i", "0", "am", "Liu"]
print(list01)
list01.sort(reverse=True)
print(list01)

list01 = ["hello", "i", "0", "am", "Liu"]
print(list01)
list01.sort(key=len)
print(list01)

#%%

list01 = list("ping")

res = reversed(list01)
print(type(res))
print(list(res))

res = sorted(list01)

print(type(res))

print(list(res), list01)