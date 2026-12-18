# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 16:26:48 2026

@author: 刘小龙
"""
# seq[index]
str01 = "绳解木断，水滴石穿"
list01 = list(str01)
tuple01 = tuple(str01)

print(str01[0], list01[0], tuple01[0])
n = len(str01)
print(n)
print(str01[n-1], list01[n-1], tuple01[n-1])
#print(str01[n], list01[n], tuple01[n])
print(str01[-1], list01[-1], tuple01[-1])
print(str01[-n], list01[-n], tuple01[-n])
#print(str01[-n-1], list01[-n-1], tuple01[-n-1])

print(str01[len(str01)-2])
print(str01[-2])

print(str01, list01, tuple01)
print(id(str01), id(list01), id(tuple01))
print(str01[2], list01[2], tuple01[2])
#修改过程
#str01[2] = "林"
list01[2] = "林"
#tuple01[2] = "林"

print(str01[2], list01[2], tuple01[2])
print(str01, list01, tuple01)
print(id(str01), id(list01), id(tuple01))