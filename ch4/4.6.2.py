# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 16:38:00 2026

@author: 刘小龙
"""
# 嵌套
list01 = list("龙马精神")
print(id(list01), list01)

list02 = [list01, list01]
print(id(list02), list02)

list03 = [list01, set(list01)]
print(id(list03), list03)

# 字典
dict01 = {
    "姓名": ["张飞", "刘备", "关羽"],
    "性别": ["男", "男", "男"]
    }
print(dict01)