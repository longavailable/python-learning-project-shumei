# -*- coding: utf-8 -*-
"""
Created on Tue Nov 24 15:38:30 2026

@author: 刘小龙
"""

str01 = "君子坦荡荡，小人长戚戚"

list01 = list(str01)

print(list01[-3:])
print(list01)

#list01[-3:] = list("天地人，你我他")
print(list01[len(list01):])
list01[len(list01):] = list("天地人，你我他")

print(list01)

list01[1] = "孔夫子"

print(list01)