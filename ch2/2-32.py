# -*- coding: utf-8 -*-
"""
Created on Tue Oct 27 16:02:25 2026

@author: 刘小龙
"""

str1 = "德不优者，不能怀远；才不大者，不能博见"

n = str1.find("不")  # index 1
print(n)
n = str1.find("不", 2)   # 5
print(n)
n = str1.find("不优", 2) # -1
print(n)
if n == -1: print("子字符串不在str1中！")

n = str1.rfind("不优")    # 1
print(n)

try:
    n = str1.index("ok", 2) # -1
    print(n)
except:
    print("子字符串不在str1中！")