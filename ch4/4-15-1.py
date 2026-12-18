# -*- coding: utf-8 -*-
"""
Created on Tue Nov 24 16:06:46 2026

@author: 刘小龙
"""

str01 = "不以物喜，不以己悲"

print(f"长度为{len(str01)}")
print(max(str01), min(str01))

for i, c in enumerate(str01):
    print(i, c)

#%%

str01 = "zhang"
str02 = "ping"
str03 = "liu"

print(sorted(str01), sorted(str01, reverse=True))
print(all(str01), all(str02))
print(any(str01), any(str02))

print(sorted(str01, reverse=True))
#print(reversed(str01))  # iterator, iterable
print(list(reversed(str01)))

print(zip(str01, str02))
print(list(zip(str01, str02, str03)))


list01 = list(str01)
print(list01)
del list01[::2]
print(list01)













