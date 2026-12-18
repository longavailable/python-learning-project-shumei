# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 16:27:01 2026

@author: 刘小龙
"""
# 列表插入元素 .insert()
list01 = list('我亦无它，唯熟耳')
print(list01, len(list01))
list01.insert(-2, "手")
print(list01, len(list01))

#%%
# 计数 .count()
str01 = "激湍之下必有深潭,高丘之下必有浚谷"
print(str01.count("必"))
print(str01.count("必有"))
list01 = list(str01)
print(list01)
print(list01.count("必"))
print(list01.count("必有"))

print("-"*50)
print(list01.index("必"))
try:
    print(list01.index("必有"))
except Exception as e:
    print(e)
finally:
    print("Just pass")


