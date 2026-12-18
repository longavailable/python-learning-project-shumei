# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 16:46:01 2026

@author: 刘小龙
"""

import copy

list01 = list("龙马精神")
print(id(list01), list01)

list02 = [list01, list01, ['龙', '马', '精', '神']]
print(id(list02), list02)

#list03 = list02.copy()
list03 = copy.deepcopy(list02)
print(id(list03), list03)

list02[0][1] = "羊"
list01[2] = "大"
print(id(list01), list01)
print(id(list02), list02)
print(id(list03), list03)

list02[0] = "羊"
print(id(list01), list01)
print(id(list02), list02)
print(id(list03), list03)
