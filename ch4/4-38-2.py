# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 16:11:52 2026

@author: 刘小龙
"""

dict1 = {"图书ID": "001", "单价":45, "单价":48, "图书名称":"甘泉乡人稿"}

'''
print(dict1)

print(dict1.keys())
print(list(dict1.keys()))

print(dict1.values(), type(dict1.values()))
print(list(dict1.values()))

print(dict1.items(), type(dict1.items()))
print(list(dict1.items()))
'''
for s in "数字媒体":
    print(s)




for i in dict1:
    print(i)

for k in dict1.keys():
    print(k)

for k, v in dict1.items():
    print(k, v)

for i, (k, v) in enumerate(dict1.items()):
    print(i, k, v)

    
    
    
    
    
    
    
