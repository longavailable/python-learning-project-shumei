# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 15:52:16 2026

@author: 刘小龙
"""

set1 = {"穆如清风", "气若幽兰", "耳目昭彰", "穆如清风"}
print(set1)
print(len(set1))

# .pop() 不需要/不允许参数，弹出的结果受系统、设备共同决定
str1 = set1.pop()
print(str1)
print(set1)

set1.add("骥子龙文")
print(set1)

# update(set object) 方法
set1.update({"骥子龙文", "公而忘私"})
print(set1)
set2 = {"公而忘私", "国而忘家"}
set1.update(set2)
print(set1)

set1.clear()
print(set1)


