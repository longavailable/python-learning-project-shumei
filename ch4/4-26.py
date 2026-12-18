# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 15:35:00 2026

@author: 刘小龙
"""

list01 = list("人有喜庆，不可生嫉妒心")

print(list01)
res = list01.remove("喜")
print(res)
print(list01)

#%%
list01 = list("人有祸患，不可生喜幸心")

print(list01)
res = list01.reverse()
print(res)
print(list01)

list01 = list("少年强则国强")
res = reversed(list01)
print(list(res), list01)
