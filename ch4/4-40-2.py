# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 16:52:01 2026

@author: 刘小龙
"""

dict1 = {"图书ID": "001", "单价":45, "单价":48, "图书名称":"甘泉乡人稿"}
print(dict1)

dict1.update({"作者":"甘泉乡人", "页数":180})
print(dict1)

dict2 = dict(单价=30, 折扣=0.6)

dict1.update(dict2)
print(dict1)


#dict1.clear()
del dict1
print(dict1)

