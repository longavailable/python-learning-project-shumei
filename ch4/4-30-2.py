# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 16:27:38 2026

@author: 刘小龙
"""

str01 = "数字媒体2681"
tuple01 = tuple(str01)

print(str01, type(str01), id(str01))
print(tuple01, type(tuple01), id(tuple01))

list01 = list(str01)
list01.extend("刘小龙")
print(list01)

list02 = list(tuple01)
list02.pop()

str01 = "".join(list01)
print(str01, type(str01), id(str01))

tuple01 = tuple(list02)
print(tuple01, type(tuple01), id(tuple01))
