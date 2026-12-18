# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 15:58:11 2026

@author: 刘小龙
"""

list01 = list("智周万物")
list02 = list01
print(id(list01), list01)
print(id(list02), list01)

list01.extend("道济天下")
print(id(list01), list01)
print(id(list02), list02)

#%%
list01 = list("智周万物")
list02 = list01.copy()
print(id(list01), list01)
print(id(list02), list01)

list01.extend("道济天下")
print(id(list01), list01)
print(id(list02), list02)



