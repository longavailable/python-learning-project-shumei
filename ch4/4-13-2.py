# -*- coding: utf-8 -*-
"""
Created on Tue Nov 24 15:45:31 2026

@author: 刘小龙
"""

str01, str02 = "业精于勤荒于嬉", "行成于思毁于随"
list01, list02 = list(str01), list(str02)
tuple01, tuple02 = tuple(str01), tuple(str02)

print(str01, id(str01))
print(list01, id(list01))
print(tuple01, id(tuple01))

# 序列加
str03 = str01 + ";" + str02
list03 = list01 + list02
tuple03 = tuple01 + tuple02

print(str03, id(str03))
print(list03, id(list03))
print(tuple03, id(tuple03))

#%%

str01= "哈"
print(str01 * 8)
print(list(str01) * 10)
print(tuple(str01) * 10)

#%%
for i in range():
    print(i)
#%%

result = "物" in str01
print(result)
result = "物喜" in str01
print(result)
result = "物体" in str01
print(result)

list01 = list(str01)
result = "物" in list01
print(result)
result = "物喜" in list01
print(result)
result = "物体" in list01
print(result)

print(str01)
print(list01)





















