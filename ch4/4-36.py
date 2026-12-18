# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 15:42:34 2026

@author: 刘小龙
"""

# 字典元素的访问

dict1 = {"图书ID": "001", "单价":45, "单价":48, "图书名称":"甘泉乡人稿"}

print(dict1)

print(dict1["图书ID"])
print(dict1["单价"])
print(dict1["图书名称"])
dict1["书名"] = "红楼梦" # 增加了一个元素
print(dict1["书名"])

dict1["书名"] = "三国演义" # 修改/更新一个元素的值
print(dict1["书名"])
print(dict1.get("书名2")) #, 8888))
print(dict1["书名2"])

print(dict1)




#%%
# 序列类型 元素的访问
str1 = "我亦无它..(这里面有不确定个数的字符).唯手熟耳"
print(str1)
print(str1[0], "最后一个字母是：", str1[len(str1)-1])